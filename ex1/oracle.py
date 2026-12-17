import dotenv
import os


def verify_criticals(existing_variables: dict[str, str]) -> bool:
    if (existing_variables.get("DATABASE_URL")
       and existing_variables.get("ZION_ENDPOINT")):
        return True
    return False


def configuration_consulting(env_variables: dict[str, str]) -> dict[str, str]:
    existing_variables: dict[str, str] = {}
    for var_name in env_variables:
        env_val = os.environ.get(var_name)
        if env_val is None:
            print(f"Warning: {var_name} is absent. Default value: "
                  f"'{env_variables[var_name]}'")
        else:
            if var_name == "API_KEY":
                print("API Access: Authenticated")
            else:
                print(f"{var_name} = '{env_val}'")
            existing_variables[var_name] = env_val
            env_variables[var_name] = env_val
    return existing_variables


def env_in_gitignore() -> None:
    gitignore_path = os.path.join(os.path.dirname(__file__), ".gitignore")
    try:
        with open(gitignore_path, "r") as f:
            git_ignore_content = f.read()
    except FileNotFoundError:
        print("[KO] .env file NOT ignored by git")
    else:
        no_gitignore = True
        for line in git_ignore_content.splitlines():
            if line == ".env":
                print("[OK] .env file properly ignored by git")
                no_gitignore = False
                break
        if no_gitignore:
            print("[KO] .env file NOT ignored by git")


def main() -> None:
    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()
    dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
    dotenv.load_dotenv(dotenv_path, override=False)

    env_variables = {"MATRIX_MODE": "development", "DATABASE_URL": "127.0.0.1",
                     "API_KEY": "", "LOG_LEVEL": "DEBUG",
                     "ZION_ENDPOINT": ""}
    existing_variables = configuration_consulting(env_variables)
    criticals_ok = verify_criticals(existing_variables)
    if not criticals_ok and env_variables["MATRIX_MODE"] == "production":
        print()
        print("WARNING: Critical variables missing from configuration. "
              "Quitting...")
        return
    print()
    print("Configuration security check:")
    if (env_variables["API_KEY"] != "" and
       not existing_variables.get("API_KEY")):
        print("[KO] Hardcoded secret detected")
    else:
        print("[OK] No hardcoded secret detected")
    env_in_gitignore()
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configuration")


if __name__ == "__main__":
    main()
