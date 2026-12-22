"""Exercise the actual shell entry points without access to GitHub."""
import gzip
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1]
SHA = "a" * 40


class BulkTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.calls = self.root / "calls"
        self.calls.write_text("")
        self.env = os.environ.copy()
        self.env.pop("GH_TOKEN", None)
        self.env.pop("GITHUB_TOKEN", None)
        self.env.update(
            PATH=f"{self.bin}:{self.env['PATH']}",
            MOCK_CALLS=str(self.calls),
            GITHUB_SHA=SHA,
            MOCK_HEAD=SHA,
            MOCK_NEXT="v1.2.3",
        )
        self.mock("sleep", 'printf "sleep %s\\n" "$*" >> "$MOCK_CALLS"')
        self.mock("git", 'test "$*" = "rev-parse HEAD" && echo "$MOCK_HEAD"')
        self.mock("date", '''
case "$*" in
  "+%s") echo 100000;;
  "-d FRESH +%s") echo 96400;;
  "-d STALE +%s") echo 10000;;
  "-u +%Y-%m-%d") echo 2026-12-22;;
  *) exit 1;;
esac
''')
        self.mock("node", 'echo 42')
        scripts = self.root / "scripts"
        scripts.mkdir()
        (scripts / "next-version.sh").write_text('echo "$MOCK_NEXT"\n')
        (self.root / "dist").mkdir()
        (self.root / "dist/models.jsonl.gz").write_bytes(gzip.compress(b'{"id":"fixture"}\n'))
        self.mock("gh", '''
printf "gh %s\\n" "$*" >> "$MOCK_CALLS"
if [ "$*" = "release view latest" ]; then exit "${MOCK_VIEW_RC:-0}"; fi
if [ "$1 $2" = "release view" ]; then
  count=$(grep -c "^gh release view latest --json" "$MOCK_CALLS")
  case "${MOCK_MODE:-fresh}" in
    auth) echo "HTTP 401" >&2; exit 1;;
    absent) exit 0;;
    transient) if [ "$count" -lt 3 ]; then exit 0; fi; echo FRESH;;
    stale) echo STALE;;
    invalid) echo INVALID;;
    fresh) echo FRESH;;
    *) exit 99;;
  esac
elif [ "$1 $2 $3" = "release upload latest" ]; then
  exit "${MOCK_FLOAT_RC:-0}"
elif [ "$1 $2 $3" = "release create latest" ]; then
  exit "${MOCK_FLOAT_RC:-0}"
elif [ "$1 $2" = "release create" ]; then
  exit "${MOCK_NUMBER_RC:-0}"
else
  exit 99
fi
''')

    def mock(self, name, body):
        path = self.bin / name
        path.write_text("#!/bin/bash\nset -eu\n" + body + "\n")
        path.chmod(0o755)

    def run_script(self, name, **overrides):
        return subprocess.run(
            ["bash", str(SCRIPTS / name)], cwd=self.root,
            env={**self.env, **overrides}, capture_output=True, text=True,
            timeout=10,
        )

    def logged(self):
        return self.calls.read_text().splitlines()


class FreshnessTests(BulkTest):
    def test_missing_then_fresh(self):
        run = self.run_script("check-latest-bulk.sh", MOCK_MODE="transient")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(sum("gh release view" in c for c in self.logged()), 3)
        self.assertEqual(sum(c == "sleep 15" for c in self.logged()), 2)
        self.assertIn("hace 1 h", run.stdout)

    def test_persistently_missing_is_bounded_and_fails(self):
        run = self.run_script("check-latest-bulk.sh", MOCK_MODE="absent")
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("sin models.jsonl.gz tras 9 consultas", run.stdout)
        self.assertEqual(sum("gh release view" in c for c in self.logged()), 9)
        self.assertEqual(sum(c == "sleep 15" for c in self.logged()), 8)

    def test_stale_not_retried(self):
        run = self.run_script("check-latest-bulk.sh", MOCK_MODE="stale")
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("obsoleto", run.stdout)
        self.assertEqual(len(self.logged()), 1)

    def test_auth_failure_not_retried(self):
        run = self.run_script("check-latest-bulk.sh", MOCK_MODE="auth")
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("No se pudieron consultar", run.stdout)
        self.assertEqual(len(self.logged()), 1)

    def test_invalid_date_fails(self):
        run = self.run_script("check-latest-bulk.sh", MOCK_MODE="invalid")
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("Fecha invalida", run.stdout)
        self.assertEqual(len(self.logged()), 1)

    def test_fresh_no_delay(self):
        run = self.run_script("check-latest-bulk.sh")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(len(self.logged()), 1)


class PublicationTests(BulkTest):
    def test_numbered_first_and_exact_commit(self):
        run = self.run_script("publish-bulk.sh")
        self.assertEqual(run.returncode, 0, run.stderr)
        calls = self.logged()
        self.assertEqual(len(calls), 3)
        self.assertTrue(calls[0].startswith("gh release create v1.2.3 "))
        self.assertIn(f"--target {SHA}", calls[0])
        self.assertEqual(calls[1], "gh release view latest")
        self.assertEqual(calls[2], "gh release upload latest dist/models.jsonl.gz --clobber")

    def test_float_failure_keeps_numbered_and_fails(self):
        run = self.run_script("publish-bulk.sh", MOCK_FLOAT_RC="1")
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("la numerada se conserva", run.stdout)
        self.assertTrue(self.logged()[0].startswith("gh release create v1.2.3 "))
        self.assertTrue(self.logged()[-1].startswith("gh release upload latest"))
        self.assertFalse(any("delete" in c for c in self.logged()))

    def test_numbered_failure_does_not_replace_float(self):
        run = self.run_script("publish-bulk.sh", MOCK_NUMBER_RC="1")
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("latest no se modifica", run.stdout)
        self.assertEqual(len(self.logged()), 1)
        self.assertTrue(self.logged()[0].startswith("gh release create v1.2.3 "))

    def test_no_numbered_due_still_refreshes_latest(self):
        run = self.run_script("publish-bulk.sh", MOCK_NEXT="")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("No toca release", run.stdout)
        self.assertEqual(self.logged(), [
            "gh release view latest",
            "gh release upload latest dist/models.jsonl.gz --clobber",
        ])

    def test_new_float_is_not_github_latest(self):
        run = self.run_script("publish-bulk.sh", MOCK_VIEW_RC="1")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertTrue(self.logged()[-1].startswith("gh release create latest "))
        self.assertIn("--latest=false", self.logged()[-1])

    def test_wrong_checkout_never_publishes(self):
        run = self.run_script("publish-bulk.sh", MOCK_HEAD="b" * 40)
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("checkout no corresponde", run.stdout)
        self.assertEqual(self.logged(), [])

    def test_broken_gzip_never_publishes(self):
        (self.root / "dist/models.jsonl.gz").write_bytes(b"not gzip")
        run = self.run_script("publish-bulk.sh")
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(self.logged(), [])


class PublishDecisionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.out = self.root / "output"
        self.git("init", "-q")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Fixture")
        self.git("config", "commit.gpgsign", "false")
        (self.root / "data").mkdir()
        (self.root / "data/model.json").write_text("{}")
        (self.root / "index.json").write_text("{}")
        (self.root / "README.md").write_text("initial")
        self.base = self.commit("initial fixture")

    def git(self, *args):
        return subprocess.check_output(
            ["git", "-C", str(self.root), *args], text=True, stderr=subprocess.PIPE,
        ).strip()

    def commit(self, msg):
        self.git("add", ".")
        self.git("commit", "-qm", msg)
        return self.git("rev-parse", "HEAD")

    def run_decision(self, before, sha, event="push", **overrides):
        if self.out.exists():
            self.out.unlink()
        env = {
            **os.environ,
            "BEFORE_SHA": before,
            "GITHUB_SHA": sha,
            "GITHUB_OUTPUT": str(self.out),
            "GITHUB_EVENT_NAME": event,
            "CHECK_ONLY": "false",
            "INPUT_TAG": "",
            **overrides,
        }
        run = subprocess.run(
            ["bash", str(SCRIPTS / "should-publish.sh")],
            env=env, cwd=self.root, capture_output=True, text=True, timeout=10,
        )
        return run, self.out.read_text() if self.out.exists() else ""

    def test_code_only_push_does_not_publish(self):
        (self.root / "README.md").write_text("corrected")
        sha = self.commit("docs only")
        run, output = self.run_decision(self.base, sha)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=false\n")

    def test_code_merge_after_unpublished_data_cut_does_not_publish(self):
        (self.root / "data/model.json").write_text('{"new":true}')
        previous_cut = self.commit("new cut")
        (self.root / "README.md").write_text("corrected")
        sha = self.commit("code-only merge")
        run, output = self.run_decision(previous_cut, sha)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=false\n")

    def test_new_data_push_publishes(self):
        (self.root / "data/model.json").write_text('{"new":true}')
        sha = self.commit("data cut")
        run, output = self.run_decision(self.base, sha)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=true\n")

    def test_mixed_push_publishes(self):
        (self.root / "README.md").write_text("corrected")
        (self.root / "data/model.json").write_text('{"new":true}')
        sha = self.commit("mixed data and code")
        run, output = self.run_decision(self.base, sha)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=true\n")

    def test_index_only_push_publishes(self):
        (self.root / "index.json").write_text('{"updated":true}')
        sha = self.commit("index cut")
        run, output = self.run_decision(self.base, sha)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=true\n")

    def test_dispatch_preserves_explicit_publication(self):
        run, output = self.run_decision("", self.base, "workflow_dispatch")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=true\n")

    def test_check_only_dispatch_cannot_publish(self):
        run, output = self.run_decision(
            "", self.base, "workflow_dispatch", CHECK_ONLY="true",
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=false\n")

    def test_check_only_with_tag_fails_closed(self):
        run, output = self.run_decision(
            "", self.base, "workflow_dispatch", CHECK_ONLY="true", INPUT_TAG="v1.2.3",
        )
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(output, "")
        self.assertIn("incompatibles", run.stdout)

    def test_pr_cannot_publish(self):
        run, output = self.run_decision("", self.base, "pull_request")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=false\n")

    def test_initial_push_can_publish(self):
        run, output = self.run_decision("0" * 40, self.base)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(output, "publish=true\n")

    def test_failed_fetch_fails_closed(self):
        run, output = self.run_decision("f" * 40, self.base)
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(output, "")

    def test_wrong_checkout_fails_closed(self):
        run, output = self.run_decision(self.base, "f" * 40)
        self.assertNotEqual(run.returncode, 0)
        self.assertEqual(output, "")
