"""Install CyberVisor for a local client or a single research project."""

import argparse
import filecmp
from pathlib import Path
import shutil
import tempfile

from check import ROOT, SKILLS, check

CLIENTS = {
    "claude": ".claude",
    "gemini": ".gemini",
    "copilot": ".github",
    "qwen": ".qwen",
    "kimi": ".kimi",
    # These providers use Claude Code as their local skills host.
    "deepseek": ".claude",
    "doubao": ".claude",
}


def install(client, project=None):
    files = check()
    base = Path.home() if project is None else project.resolve(strict=True)
    if not base.is_dir():
        raise ValueError(f"请选择已有的研究项目目录：{base}")
    directory = ".copilot" if client == "copilot" and project is None else CLIENTS[client]
    target = base / directory / "skills"
    target.mkdir(parents=True, exist_ok=True)
    source = ROOT / "skills"
    with tempfile.TemporaryDirectory(dir=target) as temporary:
        stage = Path(temporary)
        for path in files:
            if path.is_relative_to(source):
                dest = stage / path.relative_to(source)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(path, dest)
        pending = []
        for name in SKILLS:
            dest = target / name
            if not dest.exists() and not dest.is_symlink():
                pending.append(name)
                continue
            expected = stage / name
            entries = {p.relative_to(expected) for p in expected.rglob("*") if p.is_file()}
            actual = {p.relative_to(dest) for p in dest.rglob("*") if p.is_file()}
            if entries != actual or any(not filecmp.cmp(expected / p, dest / p, shallow=False) for p in entries):
                raise ValueError(f"已有同名技能，内容不同。请先移出并备份：{dest}")
        for name in pending:
            (stage / name).rename(target / name)
    print(f"{len(SKILLS)} 个 CyberVisor skills 已就绪：{target}")
    if client in ("deepseek", "doubao"):
        print("请按 README 配置对应提供方的 API，然后在研究项目中启动 Claude Code。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=CLIENTS)
    parser.add_argument("project", nargs="?", type=Path, help="optional project-only installation directory")
    args = parser.parse_args()
    try:
        install(args.client, args.project)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
