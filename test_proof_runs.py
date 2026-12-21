import unittest
from pathlib import Path

LOG = Path(__file__).resolve().parent / "proof-runs.log"


class Issue2ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_2_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 2", lines)


class Issue4ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_4_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 4", lines)


class Issue7ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_7_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 7", lines)


class Issue9ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_9_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 9", lines)


class Issue11ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_11_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 11", lines)


class Issue13ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_13_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 13", lines)


class Issue15ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_15_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 15", lines)


class Issue17ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_17_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 17", lines)


class Issue21ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_21_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 21", lines)


class Issue24ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_24_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 24", lines)


class Issue27ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_27_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 27", lines)


class Issue30ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_30_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 30", lines)


class Issue33ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_33_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 33", lines)


class Issue36ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_36_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 36", lines)


class Issue39ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_39_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 39", lines)


class Issue42ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_42_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 42", lines)


class Issue45ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_45_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 45", lines)


class Issue48ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_48_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 48", lines)


class Issue51ProofRunLogTest(unittest.TestCase):
    def test_log_holds_issue_51_line(self) -> None:
        lines = LOG.read_text(encoding="utf-8").splitlines()
        self.assertIn("issue 51", lines)


if __name__ == "__main__":
    unittest.main()
