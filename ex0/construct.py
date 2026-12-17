import sys
import os
import site


def main() -> None:
    if sys.prefix != sys.base_prefix:
        print()
        print("LABORATORY STATUS: The laboratory is sealed")
        print()
        print(f"Current python: {sys.executable}")
        print(f"""Virtual Environment: {os.path.basename(sys.prefix)}
Environment Path: {sys.prefix}

SUCCESS: You are working in an isolated environment!
Safe to install reagents without affecting
the global system.

Reagent installation path:
{"\n".join(site.getsitepackages())}""")
    else:
        print()
        print("LABORATORY STATUS: You are working in the open")
        print()
        print(f"Current python: {sys.executable}")
        print("Virtual environment: None detected")
        print()
        print("WARNING: You are in the global environment!")
        print("""Every reagent you install here leaks into the whole system.

To seal the laboratory, run:
python3 -m venv lab_env
source lab_env/bin/activate # On Unix
lab_env\\Scripts\\activate # On Windows

Then run this program again.""")


if __name__ == "__main__":
    main()
