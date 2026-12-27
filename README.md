# T Beam Desktop Cradle

T Beam Desktop Cradle parametric CAD project

For geometry changes, see [CHANGELOG.md](CHANGELOG.md). For full repository setup and CLI options, see the [root README](../../README.md).

---

## Parts Overview

Running [dic.py](../../dic.py) with `--project t_beam_desktop_cradle` exports the following STL, 3MF, and optional STEP/ZIP files:

| File | Description | Parameters |
| :--- | :--- | :--- |
| `1_t_beam_desktop_cradle_main_body.*` | Starter parametric body seated at `z = 0` | `parameters.base` in [project.yaml](project.yaml) |

### Quick Export Commands
Run from the repository root:

```powershell
python dic.py preview --project t_beam_desktop_cradle                           # 3D preview only
python dic.py generate --project t_beam_desktop_cradle --formats 3mf --no-show  # Export 3MF only
python dic.py generate --project t_beam_desktop_cradle --export --no-show       # Export STL + 3MF
python dic.py generate --project t_beam_desktop_cradle --export --include-step --zip --no-show
```
