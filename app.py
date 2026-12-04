"""Senior Project Developer Profile.

Prints a short developer profile for Senior Project I, Assignment 1.
Run with:  python app.py
"""

PROFILE = {
    "Name": "Miles James",
    "Major": "Computer Science",
    "Technology Interest": "UX/UI Design",
    "Skill Goal": "Mobile App Development",
}


def format_profile(profile: dict) -> str:
    """Return the profile as a printable block of text."""
    lines = ["Senior Project Developer Profile", ""]
    lines += [f"{label}: {value}" for label, value in profile.items()]
    return "\n".join(lines)


def main() -> None:
    print(format_profile(PROFILE))


if __name__ == "__main__":
    main()
