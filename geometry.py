"""Parametric CadQuery geometry builder for T Beam Desktop Cradle."""

from typing import Any

import cadquery as cq


def _build_main_body(base_cfg: dict[str, Any]) -> cq.Workplane:
    """Build a starter rounded block seated on Z = 0."""
    width = float(base_cfg["width"])
    depth = float(base_cfg["depth"])
    height = float(base_cfg["height"])
    fillet_r = float(base_cfg.get("fillet_radius", 0.0))

    body = cq.Workplane("XY").box(
        width, depth, height, centered=(True, True, False)
    )
    max_fillet = min(width, depth, height) / 2.0 - 0.01
    if fillet_r > 0 and fillet_r < max_fillet:
        body = body.edges("|Z").fillet(fillet_r)
    return body


def build(config: dict[str, Any]) -> dict[str, cq.Workplane]:
    """Build and return all solids referenced by project.yaml."""
    base_cfg = config["parameters"]["base"]
    return {
        "main_body": _build_main_body(base_cfg),
    }
