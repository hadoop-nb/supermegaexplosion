import os
import re
import subprocess
import sys


MODULE_MAP = {
    "1": ("arrays.py", "Arrays", "arrays"),
    "2": ("strings.py", "Strings", "strings"),
    "3": ("math_utils.py", "Math", "math_utils"),
    "4": ("ds.py", "Data Structures", "ds"),
    "5": ("input_utils.py", "Input", "input_utils"),
}

MODULE_CHOICES = "\n".join(
    f"  {k}. {v[1]}" for k, v in MODULE_MAP.items()
)


def main():
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    print("=== Add Function to libbs ===\n")

    name = input("Function name: ").strip()
    if not name:
        print("Aborted.")
        return

    print(f"\nSelect module:\n{MODULE_CHOICES}")
    mod_key = input("Module number: ").strip()
    if mod_key not in MODULE_MAP:
        print("Invalid choice.")
        return

    filename, category, module_name = MODULE_MAP[mod_key]

    desc = input("Description: ").strip()

    print("\nPaste function body (empty line to finish):")
    lines = []
    while True:
        line = input()
        if not line.strip():
            break
        lines.append(line)
    body = "\n".join(lines)

    if not body:
        print("No body provided. Aborted.")
        return

    # 1. Append to module file
    mod_path = os.path.join(root, filename)
    with open(mod_path, "a", encoding="utf-8") as f:
        f.write("\n\n" + body)

    # 2. Update __all__ in module
    with open(mod_path, "r", encoding="utf-8") as f:
        content = f.read()

    all_match = re.search(r"__all__\s*=\s*\[(.*?)\]", content, re.DOTALL)
    if all_match:
        existing = all_match.group(1)
        new_all = f'__all__ = [{existing}    "{name}",\n]'
        content = content.replace(all_match.group(0), new_all)
        with open(mod_path, "w", encoding="utf-8") as f:
            f.write(content)

    # 3. Update catalog
    catalog_path = os.path.join(root, "catalog.py")
    with open(catalog_path, "r", encoding="utf-8") as f:
        content = f.read()

    section_pattern = rf'("{category}": \{{\n)(.*?)(\n    \}},)'

    def add_to_section(m):
        pre = m.group(1)
        mid = m.group(2)
        suf = m.group(3)
        entry = f'\n        "{name}": "{desc}",'
        return pre + mid + entry + suf

    new_content = re.sub(section_pattern, add_to_section, content, count=1, flags=re.DOTALL)
    if new_content != content:
        with open(catalog_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("  catalog.py: updated")
    else:
        print("  Warning: catalog section not found, update manually.")

    # 4. Bump patch version
    pyproject_path = os.path.join(root, "..", "pyproject.toml")
    with open(pyproject_path, "r", encoding="utf-8") as f:
        content = f.read()

    ver_match = re.search(r'version = "(\d+)\.(\d+)\.(\d+)"', content)
    if ver_match:
        major, minor, patch = map(int, ver_match.groups())
        new_ver = f"{major}.{minor}.{patch + 1}"
        content = content.replace(ver_match.group(0), f'version = "{new_ver}"')
        with open(pyproject_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  pyproject.toml: version {new_ver}")
    else:
        print("  Warning: could not bump version.")

    print(f"\nDone. Function '{name}' added.\n")

    ans = input("Build and upload to PyPI now? (y/n): ").strip().lower()
    if ans == "y":
        _build_and_upload(root)


def _build_and_upload(root):
    os.chdir(os.path.join(root, ".."))
    print("\nBuilding...")
    r = subprocess.run([sys.executable, "-m", "build"], capture_output=True, text=True)
    if r.returncode != 0:
        print("Build failed:", r.stderr)
        return
    print("Build OK.")

    token = os.environ.get("TWINE_PASSWORD")
    if not token:
        token = input("PyPI API token: ").strip()

    env = os.environ.copy()
    env["TWINE_USERNAME"] = "__token__"
    env["TWINE_PASSWORD"] = token
    print("Uploading...")
    r = subprocess.run(
        [sys.executable, "-m", "twine", "upload", "dist/*"],
        env=env, capture_output=True, text=True,
    )
    if r.returncode == 0:
        print("Uploaded to PyPI!")
    else:
        print("Upload failed:", r.stderr)


if __name__ == "__main__":
    main()
