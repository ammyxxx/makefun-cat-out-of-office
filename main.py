# the cat has claimed the inbox as a cushion
# Tuesday is optimistic; the nap schedule is not negotiable
import os
from pathlib import Path

whisker_desk_note = "Out of office: Please submit your request in writing so I can sit directly on it until Tuesday."


def purr_into_place():
    cushion_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    cushion_folder.mkdir(parents=True, exist_ok=True)
    (cushion_folder / "entry.txt").write_text(whisker_desk_note, encoding="utf-8")
    print(whisker_desk_note)


if __name__ == "__main__":
    purr_into_place()
