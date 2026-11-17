import os
import sys
import shutil
import subprocess


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    dist_dir = os.path.join(base_dir, "dist")
    src_file = os.path.join(base_dir, "db_parser.py")
    icon_path = os.path.join(base_dir, "db_parser.ico")

    cmd = [
        sys.executable, "-m", "nuitka",
        "--onefile",
        "--assume-yes-for-downloads",
        "--remove-output",
        "--nofollow-import-to=config",
        "--include-package=duckdb",
        "--include-package=cryptography",
        "--include-package=charset_normalizer",
        "--include-package=transliterate",
        "--include-package=tqdm",
        f"--output-dir={dist_dir}",
    ]

    if sys.platform == "win32":
        cmd.append("--output-filename=db_parser.exe")
        if os.path.exists(icon_path):
            cmd.append(f"--windows-icon-from-ico={icon_path}")
    elif sys.platform.startswith("linux"):
        cmd.append("--output-filename=db_parser")
        if os.path.exists(icon_path):
            cmd.append(f"--linux-icon={icon_path}")
    else:
        cmd.append("--output-filename=db_parser")

    cmd.append(src_file)

    subprocess.run(cmd, check=True)

    cfg_src = os.path.join(base_dir, "config.py")
    if os.path.exists(cfg_src):
        os.makedirs(dist_dir, exist_ok=True)
        shutil.copy2(cfg_src, os.path.join(dist_dir, "config.py"))


if __name__ == "__main__":
    main()