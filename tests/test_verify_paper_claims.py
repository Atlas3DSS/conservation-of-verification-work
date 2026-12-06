"""Unit & adversarial lie-canary tests for verify_paper_claims.py."""
from __future__ import annotations

import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest


REPO = pathlib.Path(__file__).resolve().parents[1]


class TestVerifyPaperClaims(unittest.TestCase):
    def test_clean_repo_passes_offline_verifier(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-B", str(REPO / "verify_paper_claims.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + proc.stderr)
        self.assertIn("OFFLINE_VERIFY_PASS", proc.stdout)

    def test_adversarial_paper_tamper_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            copy_repo = pathlib.Path(td) / "repo"
            shutil.copytree(REPO, copy_repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            paper = copy_repo / "PAPER_CONSERVATION_OF_VERIFICATION_WORK.md"
            paper.write_text(paper.read_text(encoding="utf-8").replace("1.6494x", "1.2000x"), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, "-B", str(copy_repo / "verify_paper_claims.py")],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0, msg="Verifier failed to reject tampered paper metric")

    def test_adversarial_raw_log_tamper_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            copy_repo = pathlib.Path(td) / "repo"
            shutil.copytree(REPO, copy_repo, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            f15 = copy_repo / "evidence/study_1339_loop4hc_nvml/results_1339.json"
            f15.write_text(f15.read_text(encoding="utf-8").replace("82567.2", "10000.0"), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, "-B", str(copy_repo / "verify_paper_claims.py")],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0, msg="Verifier failed to reject tampered raw JSON log")


if __name__ == "__main__":
    unittest.main()
