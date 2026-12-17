from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
import yaml

from refract.ir.types import ListType, ScalarType
from refract.spec import CONTRACT_PATH, SpecError, SurfaceContract, load_surface_contract

Edit = Callable[[dict[str, Any]], None]


def _bundled() -> dict[str, Any]:
    return yaml.safe_load(CONTRACT_PATH.read_text(encoding="utf-8"))


def _load_edited(tmp_path: Path, edit: Edit) -> SurfaceContract:
    raw = _bundled()
    edit(raw)
    path = tmp_path / "surface.yaml"
    path.write_text(yaml.safe_dump(raw), encoding="utf-8")
    return load_surface_contract(path)


def test_the_bundled_contract_is_ycli_s_table():
    contract = load_surface_contract()
    assert contract.version == 1
    assert contract.reference.project == "ycli"
    assert [(code.code, code.name) for code in contract.exit_codes] == [
        (0, "ok"),
        (1, "failure"),
        (2, "usage"),
        (3, "not_found"),
        (4, "auth"),
        (5, "rate_limited"),
        (6, "transient"),
        (7, "changes"),
        (8, "diverged"),
        (9, "stale"),
    ]
    assert [code.code for code in contract.exit_codes if code.required] == list(range(7))


def test_the_bundled_contract_names_ycli_s_options_and_formats():
    contract = load_surface_contract()
    flags = {option.name: (option.long, option.short) for option in contract.global_options}
    assert flags == {
        "format": ("--format", "-o"),
        "yes": ("--yes", "-y"),
        "dry_run": ("--dry-run", None),
        "profile": ("--profile", None),
        "field": ("--field", "-F"),
        "body_file": ("--body-file", None),
        "verbose": ("--verbose", "-v"),
        "version": ("--version", None),
    }
    names = [output_format.name for output_format in contract.formats.names]
    assert names == ["auto", "json", "yaml", "pretty", "csv", "markdown", "ndjson", "name"]
    assert contract.formats.default == "auto"


def test_the_bundled_envelopes_and_naming():
    contract = load_surface_contract()
    assert [key.name for key in contract.error.keys] == ["kind", "message", "hint"]
    assert [key.name for key in contract.listing.keys] == ["items", "truncated", "next", "total"]
    assert contract.listing.keys[0].type == ListType(item=ScalarType(scalar="any"))
    assert contract.listing.envelope_in == ("json", "yaml")
    assert {option.name: option.taken_by for option in contract.listing.options} == {
        "--limit": ("listing", "capped_list"),
        "--all": ("listing", "capped_list"),
        "--next": ("listing",),
    }
    assert contract.naming.synonyms["remove"] == "delete"
    assert "download" in contract.naming.file_verbs
    assert contract.naming.one_object_operations == ("get",)


@pytest.mark.parametrize(
    ("edit", "message"),
    [
        (lambda raw: raw.update(version=2), "version"),
        (lambda raw: raw.update(colour="red"), "colour"),
        (lambda raw: raw["exit_codes"].append(dict(raw["exit_codes"][1])), "exit codes repeat"),
        (
            lambda raw: raw["exit_codes"].append({**raw["exit_codes"][1], "code": 42}),
            "exit code names repeat",
        ),
        (lambda raw: raw["exit_codes"][0].update(name="fine"), "exit code 0 must be named 'ok'"),
        (
            lambda raw: raw["global_options"].append({**raw["global_options"][0], "long": "--x"}),
            "global option names repeat",
        ),
        (
            lambda raw: raw["global_options"][1].update(short="-o"),
            "global option flags repeat",
        ),
        (lambda raw: raw["formats"].update(default="toml"), "default format 'toml'"),
        (lambda raw: raw["formats"].update(default="yaml"), "'yaml' is not a required one"),
        (
            lambda raw: raw["formats"]["names"].append(
                {"name": "json", "required": False, "meaning": "x"}
            ),
            "format names repeat",
        ),
        (lambda raw: raw["error"].update(json_in=["json", "toml"]), "unknown formats: ['toml']"),
        (
            lambda raw: raw["error"]["keys"].append(raw["error"]["keys"][0]),
            "error envelope keys repeat",
        ),
        (
            lambda raw: raw["listing"]["keys"].append(raw["listing"]["keys"][0]),
            "listing envelope keys repeat",
        ),
        (lambda raw: raw["listing"]["keys"][0].update(type="array"), "unknown neutral type"),
        (
            lambda raw: raw["listing"]["options"].append(raw["listing"]["options"][0]),
            "listing options repeat",
        ),
        (lambda raw: raw["listing"]["options"][0].update(taken_by=[]), "taken_by"),
        (lambda raw: raw["listing"].update(envelope_in=["toml"]), "listing envelope names unknown"),
        (lambda raw: raw["naming"]["file_verbs"].append("get"), "verbs repeat"),
        (lambda raw: raw["naming"]["synonyms"].update(get="list"), "synonyms that are also verbs"),
        (lambda raw: raw["naming"]["synonyms"].update(fetch="obtain"), "point at no verb"),
        (
            lambda raw: raw["naming"].update(one_object_operations=["fetch"]),
            "one-object operations",
        ),
    ],
)
def test_a_malformed_contract_is_refused(tmp_path: Path, edit: Edit, message: str):
    with pytest.raises(SpecError, match="surface contract failed validation") as refused:
        _load_edited(tmp_path, edit)
    assert message in str(refused.value)


def test_a_contract_that_is_not_a_mapping_is_refused(tmp_path: Path):
    path = tmp_path / "surface.yaml"
    path.write_text("- a list\n", encoding="utf-8")
    with pytest.raises(SpecError, match="top level must be a mapping"):
        load_surface_contract(path)


def test_the_contract_sits_in_the_package_source():
    # The source tree only: the wheel takes src/refract whole (pyproject.toml, hatch packages).
    assert CONTRACT_PATH.parent.name == "spec"
    assert CONTRACT_PATH.is_file()


def test_a_loaded_contract_validates_again_from_its_dump():
    contract = load_surface_contract()
    assert SurfaceContract.model_validate(contract.model_dump()) == contract
