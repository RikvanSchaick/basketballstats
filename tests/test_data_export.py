import tempfile
import unittest
from pathlib import Path
from unittest import mock

from app import paths
from app.stats.export import Data


class FilesTests(unittest.TestCase):
  def test_reads_only_season_folders(self):
    with tempfile.TemporaryDirectory() as tmp:
      root = Path(tmp)
      for name in ["5617.txt", "history.txt", "test.txt"]:
        (root / name).write_text("")
      for folder, name in [
        ("2026-2027/VSE1", "261017D1.txt"),
        ("2022-2023", "230121M1.txt"),
        ("2025-2026/MU16", "251018M16.txt"),
      ]:
        (root / folder).mkdir(parents=True, exist_ok=True)
        (root / folder / name).write_text("")
      (root / "2022-2023" / "notes.md").write_text("")
      with mock.patch.object(paths, "MATCHES", root):
        self.assertEqual(
          [p.name for p in Data().files()],
          ["230121M1.txt", "251018M16.txt", "261017D1.txt"],
        )

  def test_match_file_finds_existing_and_places_new_matches(self):
    with tempfile.TemporaryDirectory() as tmp:
      root = Path(tmp)
      saved = root / "2025-2026" / "VSE1" / "250906D1.txt"
      saved.parent.mkdir(parents=True)
      saved.write_text("")
      with mock.patch.object(paths, "MATCHES", root):
        self.assertEqual(paths.match_file("250906D1"), saved)
        self.assertEqual(
          paths.match_file("261212M1"), root / "2026-2027" / "MSE1" / "261212M1.txt"
        )
        self.assertEqual(
          paths.match_file("260124M16"), root / "2025-2026" / "MU16" / "260124M16.txt"
        )
        self.assertEqual(
          paths.match_file("260301V14"), root / "2025-2026" / "VU14" / "260301V14.txt"
        )


if __name__ == "__main__":
  unittest.main()
