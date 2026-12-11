import os

# Local entry.txt copy is best-effort: wrapped in try/except OSError,
# a failure is silently skipped so the run still exits 0.
ENTRY = "Your session has expired. Please log in again. Your cart, your half-finished form, and the last 40 minutes of your life have already checked out without you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    try:
        local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        pass

if __name__ == "__main__":
    main()
