"""Spec-validation layer: resource.yaml / client.yaml -> frozen neutral IR, and the CLI surface
contract surface.yaml -> a validated SurfaceContract."""

from refract.spec.loader import SpecError, SpecLoader, parse_neutral_type
from refract.spec.surface import CONTRACT_PATH, SurfaceContract, load_surface_contract

__all__ = [
    "CONTRACT_PATH",
    "SpecError",
    "SpecLoader",
    "SurfaceContract",
    "load_surface_contract",
    "parse_neutral_type",
]
