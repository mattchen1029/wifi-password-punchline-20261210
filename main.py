"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
"""

import os

JOKE = (
    "Our guest network is called 'StayAwhile' and its password is "
    "'PleaseLeave' \u2014 the router and I disagree about hospitality."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
