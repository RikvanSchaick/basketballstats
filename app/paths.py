"""Every file and folder the app reads or writes.

Use these as `paths.X` at call time (`from app import paths`), never
`from app.paths import X`: tests replace the attributes.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
MATCHES = DATA / "matches"
HISTORY = MATCHES / "history.txt"
GAMEBOOKS_TXT = DATA / "gamebooks" / "txt"
GAMEBOOKS_PDF = DATA / "gamebooks" / "pdf"
EXPORTS = DATA / "exports"
CLOCK_LOGS = DATA / "clock_logs"
VIDEO = ROOT / "video"


def ensure_dirs() -> None:
  for d in (MATCHES, GAMEBOOKS_TXT, GAMEBOOKS_PDF, EXPORTS, CLOCK_LOGS, VIDEO):
    d.mkdir(parents=True, exist_ok=True)


def match_files() -> list[Path]:
  """Saved matches: every .txt inside the season folders, oldest first.

  Files directly in MATCHES (history.txt, test.txt, ...) are not matches.
  """
  files = [f for d in MATCHES.iterdir() if d.is_dir() for f in d.rglob("*.txt")]
  return sorted(files, key=lambda f: (f.stem[:6], f.stem))


def _season_folder(match_id: str) -> Path:
  """Folder for a new match: <season>/<team>, derived from a YYMMDD<letter><n> ID."""
  year, month = int(match_id[:2]), int(match_id[2:4])
  start = year if month >= 7 else year - 1
  kind, number = match_id[6], match_id[7:]
  team = ("M" if kind == "M" else "V") + ("SE1" if number == "1" else f"U{number}")
  return MATCHES / f"20{start}-20{start + 1}" / team


def match_file(match_id: str) -> Path:
  """The saved file of a match, or where it should be saved if it is new."""
  for f in match_files():
    if f.stem == match_id:
      return f
  return _season_folder(match_id) / f"{match_id}.txt"
