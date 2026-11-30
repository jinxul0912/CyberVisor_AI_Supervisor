"""Validate the CyberVisor source tree and optionally write a ChatGPT plugin ZIP."""

import argparse
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_WORKFLOW = ("research-initiation", "research-investigation")
PRIVATE_WORKFLOW = ("research-proposal", "core-experimental-planning")
PUBLIC_SKILLS = (*PUBLIC_WORKFLOW, "research-references")
PROFILE = ROOT / "investigation-only.txt"
WORKFLOW_SKILLS = PUBLIC_WORKFLOW if PROFILE.is_file() else (*PUBLIC_WORKFLOW, *PRIVATE_WORKFLOW)
SKILLS = (*WORKFLOW_SKILLS, "research-references")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check():
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    require(
        manifest.get("$schema") == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "Unexpected plugin schema",
    )
    require(manifest.get("name") == "cybervisor", "Unexpected plugin name")
    require(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), "Expected a release version")
    require(manifest["description"].strip(), "Missing plugin description")
    interface = manifest["extensions"]["com.openai"]["interface"]
    require(interface["displayName"] == "CyberVisor", "Unexpected display name")

    catalog_path = ROOT / ".agents/plugins/marketplace.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    require(catalog["name"] == "cybervisor-local", "Unexpected marketplace name")
    entry, = catalog["plugins"]
    require(entry["name"] == manifest["name"], "Marketplace plugin name differs from manifest")
    source = entry["source"]
    require(source == {"source": "local", "path": "./"}, "Expected the repository root as source")
    require((ROOT / source["path"] / "plugin.json").is_file(), "Marketplace source has no manifest")
    require(
        entry["policy"] == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
        "Unexpected marketplace policy",
    )
    require(entry["category"] == interface["category"], "Marketplace category differs from manifest")

    skills_root = ROOT / "skills"
    files = [ROOT / "LICENSE", ROOT / "plugin.json", catalog_path, ROOT / "README.md", ROOT / "README.en.md",
             ROOT / "scripts/check.py", ROOT / "scripts/install_skills.py"]
    files.extend(skills_root / name / "SKILL.md" for name in SKILLS)
    for name in WORKFLOW_SKILLS:
        references = skills_root / name / "references"
        files.extend([references / "workflow.md", references / "templates.md"])
    investigation_skill = skills_root / "research-investigation"
    files.extend([
        investigation_skill / "references" / "project-records.md",
        investigation_skill / "references" / "tutorial-review.md",
        investigation_skill / "assets" / "tutorial-review-template.docx",
        investigation_skill / "references" / "review-figures.md",
        investigation_skill / "assets" / "tutorial-review-figure-template.pptx",
    ])
    references_skill = skills_root / "research-references"
    files.extend([
        references_skill / "references" / "search-workflow.md",
        references_skill / "scripts" / "search_crossref.py",
    ])

    actual = {path.parent.name for path in skills_root.glob("*/SKILL.md")}
    require(actual == set(SKILLS), f"Unexpected set of skills: {sorted(actual)}")
    for name in SKILLS:
        skill = skills_root / name / "SKILL.md"
        text = skill.read_text(encoding="utf-8")
        # This scaffold uses exactly two plain, single-line YAML fields.
        header = re.match(r"---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)\n---\n", text)
        require(header and header[1] == name and len(name) <= 64, f"Invalid skill name in {skill}")
        require(1 <= len(header[2].strip()) <= 1024, f"Invalid description in {skill}")
        for reference in re.findall(r"\]\(([^)]+)\)", text):
            target = (skill.parent / reference).resolve()
            require(target in files and target.is_file(), f"Unpackaged link {reference} in {skill}")
    shared = skills_root / "research-initiation/references/workflow.md"
    for name in WORKFLOW_SKILLS:
        local = skills_root / name / "references/workflow.md"
        require(local.read_bytes() == shared.read_bytes(), f"Shared reference differs: {local}")
    for file in files:
        require(file.is_file(), f"Missing distribution file: {file}")
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", type=Path, help="write a validated plugin ZIP to this path")
    args = parser.parse_args()
    try:
        files = check()
        if args.zip:
            args.zip.parent.mkdir(parents=True, exist_ok=True)
            with ZipFile(args.zip, "w", compression=ZIP_DEFLATED) as package:
                for file in files:
                    relative = file.relative_to(ROOT)
                    if relative.parts[0] == "skills" and relative.parts[1] not in PUBLIC_SKILLS:
                        continue
                    package.write(file, relative.as_posix())
                package.writestr(PROFILE.name, "CyberVisor Investigation edition\n")
            print(f"Wrote {args.zip}")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, f"Validation failed: {error}\n")
    print(f"Validated manifest, marketplace, {len(SKILLS)} skills and their packaged resources.")


if __name__ == "__main__":
    main()
