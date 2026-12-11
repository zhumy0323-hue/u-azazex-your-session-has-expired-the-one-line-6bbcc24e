"""Entry generator: writes the competition entry to entry.txt."""

import os

# The entry is the session-expired notice with a twist: everything you were
# doing has already checked out without you.
ENTRY = (
    "Your session has expired. Please log in again. Your cart, your "
    "half-finished form, and the last 40 minutes of your life have already "
    "checked out without you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
