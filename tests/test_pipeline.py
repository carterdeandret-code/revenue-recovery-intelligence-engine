import json
import subprocess
import sys


def test_two_company_runs_preserve_dataset_and_assignments(tmp_path):
    manifests = []
    for company in ("example_financial", "example_healthcare"):
        output = tmp_path / company
        subprocess.run([
            sys.executable,
            "run_pipeline.py",
            "--profile", "fixture",
            "--company-config", f"config/companies/{company}.yaml",
            "--output-dir", str(output),
        ], check=True)
        manifest = json.loads((output / "execution_manifest.json").read_text())
        manifests.append(manifest)

    assert manifests[0]["dataset_fingerprints"] == manifests[1]["dataset_fingerprints"]
    assert manifests[0]["assignment_count"] == manifests[1]["assignment_count"]
    assert len(manifests[0]["dashboards"]) == len(manifests[1]["dashboards"]) == 5
