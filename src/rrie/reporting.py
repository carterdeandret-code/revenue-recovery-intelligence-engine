from __future__ import annotations

from pathlib import Path
import hashlib
import shutil


def apply_branding(source_dir: Path, output_dir: Path, config: dict) -> list[dict]:
    output_dir.mkdir(parents=True, exist_ok=True)
    branding = config["branding"]
    company = config["company"]
    manifest = []
    for source in sorted(source_dir.glob("*.html")):
        target = output_dir / source.name
        html = source.read_text(encoding="utf-8")
        html = html.replace("Revenue Recovery Intelligence Engine", company["name"])
        html = html.replace("RRIE", company["short_name"])
        html = html.replace("#17365D", branding["primary_color"])
        html = html.replace("#4472C4", branding["secondary_color"])
        html = html.replace("#16A34A", branding["accent_color"])
        if not branding["show_rrie_attribution"]:
            html = html.replace("RRIE", company["short_name"])
        target.write_text(html, encoding="utf-8")
        manifest.append({
            "path": str(target),
            "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        })
    return manifest
