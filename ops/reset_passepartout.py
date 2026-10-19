"""Reset passepartout alpha on all camera data to the RNA default."""

import bpy


def _passepartout_alpha_default(cam) -> float:
    """RNA default for Camera.passepartout_alpha (Backspace-on-hover value)."""
    prop = cam.bl_rna.properties.get("passepartout_alpha")
    if prop is not None:
        return float(prop.default)
    return 0.5


class ResetPassepartout(bpy.types.Operator):
    """Reset passepartout alpha on every camera datablock to Blender's default"""

    bl_idname = "bst.reset_passepartout"
    bl_label = "Reset Passepartout"
    bl_description = (
        "Set passepartout_alpha to the RNA default (same as Backspace while "
        "hovering the property) on all cameras in bpy.data.cameras"
    )
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        default = None
        changed = 0
        for cam in bpy.data.cameras:
            # Skip linked library cameras — override/local only.
            if cam.library:
                continue
            if default is None:
                default = _passepartout_alpha_default(cam)
            if abs(float(cam.passepartout_alpha) - default) < 1e-6:
                continue
            cam.passepartout_alpha = default
            changed += 1
        if default is None:
            self.report({"INFO"}, "No cameras in this file")
            return {"FINISHED"}
        self.report(
            {"INFO"},
            f"Reset passepartout_alpha → {default:g} on {changed} camera(s)",
        )
        return {"FINISHED"}
