from pathlib import Path


ENTRY = (
    'Half a meatloaf at 3 a.m. — "Just checking it\'s still good," you mumble, door wide open; '
    "the cat gets blamed at breakfast, but I only glow—I never tell."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
