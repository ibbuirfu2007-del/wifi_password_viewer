import subprocess
import re

output = subprocess.check_output(
    ["netsh", "wlan", "show", "profiles"],
    text=True,
    encoding="utf-8",
    errors="ignore"
)

profiles = re.findall(r"All User Profile\s*:\s*(.*)", output)

for profile in profiles:
    profile = profile.strip()

    try:
        details = subprocess.run(
            ["netsh", "wlan", "show", "profile",
             f"name={profile}", "key=clear"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        if details.returncode != 0:
            print(f"Wi-Fi: {profile}")
            print("Could not read profile")
            print("-" * 40)
            continue

        password_match = re.search(
            r"Key Content\s*:\s*(.*)",
            details.stdout,
            re.IGNORECASE
        )

        password = (
            password_match.group(1).strip()
            if password_match
            else "No password"
        )

        print(f"Wi-Fi: {profile}")
        print(f"Password: {password}")
        print("-" * 40)

    except Exception as e:
        print(f"Wi-Fi: {profile}")
        print(f"Error: {e}")
        print("-" * 40)