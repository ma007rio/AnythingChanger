AnythingChanger (by plusplus96)
=====================================

A small Tkinter GUI letting you edit `setting.txt`'s `AREA`, `VIDEO`, and `GAME` values directly (without manual decryption)

> [!CAUTION]
> Modifying `setting.txt` is **highly dangerous** and can render your Wii or vWii inoperable (e.g., an Opera error on boot). Run this > for an emulation environment (like Dolphin or Gecko) if possible.
> Use this program only if you know what you're doing; the developer (plusplus96) is not responsible for any damage.

Requirements
- Python 3 (no external packages required)

Usage
- Run the GUI:

  ```bash
  python3 gui.py
  ```

- Click `Open setting.txt` and choose the `setting.txt` file.
- Edit the fields and click `Save` to overwrite the opened file (it will be re-encrypted).
- Use `Save As...` to write to a different file.

Notes
- The tool uses the standard Wii XOR algorithm (key 0x73B5DBFA) and processes up to 256 bytes, matching common Wii utilities.
- Preview shows the first 1024 characters of the decrypted data; binary tail bytes are preserved when saving.

Files
- `gui.py` — the GUI application
- `decryptsetting.py` / `encrypt.py` — reference scripts included in the repo
- `setting.txt` — example file
