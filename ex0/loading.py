import importlib
import importlib.metadata


def main() -> None:
    package_dict = {"pandas": "Data manipulation ready",
                    "numpy": "Numerical computation ready"}
    missing: list[str] = []
    print("\n"
          "REAGENT STATUS: Loading reagents...\n\n"
          "Checking dependencies:")
    for package, description in package_dict.items():
        try:
            importlib.import_module(package)
            version: str = importlib.metadata.version(package)
            print(f"[OK] {package} ({version}) - {description}")
        except ModuleNotFoundError:
            print(f"[MISSING] {package} - not installed")
            missing.append(package)
    print()
    print("pip vs Poetry:\n"
          "  requirements.txt declares what to install; pip resolves it at "
          "install time.\n"
          "  pyproject.toml declares the same constraints, and Poetry "
          "pins the resolved\n"
          "  versions in poetry.lock so every install is identical.\n")
    if missing:
        names = " ".join(missing)
        print("Some reagents are missing. To install them:")
        print(f"  with pip:   pip install {names}")
        print("              (or: pip install -r ex0/requirements.txt)")
        print(f"  with Poetry: poetry add {names}")
        print("              (or poetry install)")
    else:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
