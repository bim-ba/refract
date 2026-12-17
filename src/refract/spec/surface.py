"""The CLI surface contract: ``surface.yaml`` loaded into frozen, validated nodes.

The contract is data a project vendors and tests its own CLI against; this module only reads and
validates it, so a malformed edit fails here before any project copies it.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import TYPE_CHECKING, Literal, Self

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator, model_validator

from refract.ir.types import NeutralType
from refract.spec.loader import SpecError, parse_neutral_type, read_mapping

if TYPE_CHECKING:
    from collections.abc import Iterable

__all__ = ["CONTRACT_PATH", "SurfaceContract", "load_surface_contract"]

CONTRACT_PATH = Path(__file__).with_name("surface.yaml")

_WORD = r"^[a-z][a-z0-9_]*$"
_LONG_OPTION = r"^--[a-z][a-z0-9-]*$"

Takes = Literal["flag", "count", "value", "values"]


def _require_unique(label: str, values: Iterable[object]) -> None:
    repeated = sorted(str(value) for value, count in Counter(values).items() if count > 1)
    if repeated:
        raise ValueError(f"{label} repeat: {repeated}")


class _Node(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class Reference(_Node):
    """The project the contract was derived from, at the commit it was read."""

    project: str
    url: str
    commit: str


class ExitCode(_Node):
    code: int = Field(ge=0, le=125)  # 126 and above belong to the shell
    name: str = Field(pattern=_WORD)
    required: bool
    meaning: str


class GlobalOption(_Node):
    """An option of the whole CLI; a command may own an option under one of its names instead.

    ``position: anywhere``: the root and every command take it. ``position: root``: the root
    takes it, before the command; a command may take it too.
    """

    name: str = Field(pattern=_WORD)
    long: str = Field(pattern=_LONG_OPTION)
    short: str | None = Field(default=None, pattern=r"^-[A-Za-z]$")
    takes: Takes
    position: Literal["anywhere", "root"]
    required: bool
    meaning: str


class Format(_Node):
    name: str = Field(pattern=_WORD)
    required: bool
    meaning: str


class Formats(_Node):
    default: str
    names: tuple[Format, ...]

    @model_validator(mode="after")
    def _known_default(self) -> Self:
        names = [output_format.name for output_format in self.names]
        _require_unique("format names", names)
        if self.default not in names:
            raise ValueError(f"default format {self.default!r} is not one of {names}")
        if not next(entry for entry in self.names if entry.name == self.default).required:
            raise ValueError(f"default format {self.default!r} is not a required one")
        return self


class EnvelopeKey(_Node):
    """One key of a JSON envelope; it is always present, ``null`` only when ``nullable``."""

    name: str = Field(pattern=_WORD)
    type: NeutralType
    nullable: bool = False
    meaning: str

    @field_validator("type", mode="before")
    @classmethod
    def _neutral(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        try:
            return parse_neutral_type(value)
        except SpecError as error:
            raise ValueError(str(error)) from error


class ErrorEnvelope(_Node):
    """The one object a failure prints, as JSON under the formats of ``json_in``."""

    stream: Literal["stderr"]
    json_in: tuple[str, ...]
    keys: tuple[EnvelopeKey, ...]
    extra_keys: Literal["allowed", "forbidden"]

    @model_validator(mode="after")
    def _unique_keys(self) -> Self:
        _require_unique("error envelope keys", (key.name for key in self.keys))
        return self


class ListingOption(_Node):
    """An option that pages a listing; ``taken_by`` names the commands that take it."""

    name: str = Field(pattern=_LONG_OPTION)
    takes: Takes
    taken_by: tuple[Literal["listing", "capped_list"], ...] = Field(min_length=1)
    meaning: str


class ListingEnvelope(_Node):
    """The object a listing prints under the formats of ``envelope_in``, and its options.

    The other formats print the items alone.
    """

    envelope_in: tuple[str, ...]
    keys: tuple[EnvelopeKey, ...]
    options: tuple[ListingOption, ...]

    @model_validator(mode="after")
    def _unique_keys(self) -> Self:
        _require_unique("listing envelope keys", (key.name for key in self.keys))
        _require_unique("listing options", (option.name for option in self.options))
        return self


class Naming(_Node):
    """How a command is named; ``command`` and ``operation`` state the shape for a person."""

    command: str
    operation: str
    separator: Literal["-"]
    resource: Literal["plural"]
    verbs: tuple[str, ...]
    file_verbs: tuple[str, ...]
    one_object_operations: tuple[str, ...]
    synonyms: dict[str, str]

    @model_validator(mode="after")
    def _one_word_per_action(self) -> Self:
        known = (*self.verbs, *self.file_verbs)
        _require_unique("verbs", known)
        if clashing := sorted(set(self.synonyms) & set(known)):
            raise ValueError(f"synonyms that are also verbs: {clashing}")
        if unknown := sorted(set(self.synonyms.values()) - set(known)):
            raise ValueError(f"synonyms point at no verb: {unknown}")
        if unknown := sorted(set(self.one_object_operations) - set(known)):
            raise ValueError(f"one-object operations that are no verb: {unknown}")
        return self


class SurfaceContract(_Node):
    version: Literal[1]
    reference: Reference
    exit_codes: tuple[ExitCode, ...]
    global_options: tuple[GlobalOption, ...]
    formats: Formats
    error: ErrorEnvelope
    listing: ListingEnvelope
    naming: Naming

    @model_validator(mode="after")
    def _consistent(self) -> Self:
        _require_unique("exit codes", (exit_code.code for exit_code in self.exit_codes))
        _require_unique("exit code names", (exit_code.name for exit_code in self.exit_codes))
        if (0, "ok") not in {(exit_code.code, exit_code.name) for exit_code in self.exit_codes}:
            raise ValueError("exit code 0 must be named 'ok'")
        _require_unique("global option names", (option.name for option in self.global_options))
        _require_unique(
            "global option flags",
            (
                flag
                for option in self.global_options
                for flag in (option.long, option.short)
                if flag is not None
            ),
        )
        formats = {output_format.name for output_format in self.formats.names}
        if unknown := sorted(set(self.error.json_in) - formats):
            raise ValueError(f"error envelope names unknown formats: {unknown}")
        if unknown := sorted(set(self.listing.envelope_in) - formats):
            raise ValueError(f"listing envelope names unknown formats: {unknown}")
        return self


def load_surface_contract(path: Path = CONTRACT_PATH) -> SurfaceContract:
    """The contract at ``path``, the bundled one by default; ``SpecError`` if it is malformed.

    >>> load_surface_contract().exit_codes[3].name
    'not_found'
    """
    raw = read_mapping(path)
    try:
        return SurfaceContract.model_validate(raw)
    except ValidationError as error:
        raise SpecError(f"{path}: surface contract failed validation -\n{error}") from error
