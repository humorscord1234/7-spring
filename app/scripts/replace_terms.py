import os
import re

from config import config

from scripts.terms_map import terms_map


def main():
    os.makedirs(config.processed_docs_dir, exist_ok=True)

    for fn in os.listdir(config.raw_docs_dir):
        raw_path = os.path.join(config.raw_docs_dir, fn)
        proc_path = os.path.join(config.processed_docs_dir, fn)

        text = open(raw_path, encoding="utf-8").read()
        text = text.lower()

        for src, dst in terms_map.items():
            pattern = re.compile(re.escape(src.lower()))
            text = pattern.sub(dst.lower(), text)

        with open(proc_path, "w", encoding="utf-8") as out:
            out.write(text)

        print(f"[OK] {fn} → processed")


if __name__ == "__main__":
    main()
    print("All files processed successfully.")
