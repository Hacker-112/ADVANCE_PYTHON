import argparse
import math
import re
import sys
from typing import Dict, List

# Small list of common passwords to check against
COMMON_PASSWORDS = {
    "123456",
    "password",
    "123456789",
    "12345678",
    "12345",
    "qwerty",
    "abc123",
    "football",
    "letmein",
}


def estimate_entropy(pw: str) -> float:
    if not pw:
        return 0.0
    pool = 0
    if re.search(r"[a-z]", pw):
        pool += 26
    if re.search(r"[A-Z]", pw):
        pool += 26
    if re.search(r"[0-9]", pw):
        pool += 10
    if re.search(r"[^A-Za-z0-9]", pw):
        # approximate number of printable punctuation characters
        pool += 32
    # fallback: if none matched (weird unicode), estimate by unique chars
    if pool == 0:
        pool = len(set(pw)) or 1
    entropy = len(pw) * math.log2(pool)
    return entropy


def score_password(pw: str) -> Dict[str, object]:
    entropy = estimate_entropy(pw)
    feedback: List[str] = []

    if not pw:
        return {"entropy": 0.0, "score": "Very Weak", "feedback": ["Empty password"]}

    if pw.lower() in COMMON_PASSWORDS:
        feedback.append("Matches a very common password — change it.")

    if len(pw) < 6:
        feedback.append("Too short (less than 6 chars).")
    if len(pw) < 10:
        feedback.append("Consider increasing length to 10+ characters.")

    # repeated sequence check
    if re.search(r"(.)\1\1", pw):
        feedback.append("Contains repeated characters.")

    # sequential chars (abc, 123)
    lowered = pw.lower()
    sequences = ("abcdefghijklmnopqrstuvwxyz", "0123456789")
    for seq in sequences:
        for i in range(len(seq) - 3):
            if seq[i : i + 4] in lowered:
                feedback.append("Contains sequential characters (like 'abcd' or '1234').")
                break

    # classify based on entropy bits
    if entropy < 28:
        label = "Very Weak"
    elif entropy < 36:
        label = "Weak"
    elif entropy < 60:
        label = "Moderate"
    elif entropy < 80:
        label = "Strong"
    else:
        label = "Very Strong"

    if not feedback:
        feedback = ["No obvious weaknesses detected. Consider length first."]

    return {"entropy": round(entropy, 2), "score": label, "feedback": feedback}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Password strength checker")
    p.add_argument("--password", "-p", help="Password to evaluate (avoid passing secrets on shared machines)")
    p.add_argument("--quiet", "-q", action="store_true", help="Print only the strength label")
    return p


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.password is None:
        try:
            pw = input("Enter password to evaluate: ")
        except (EOFError, KeyboardInterrupt):
            print("No password provided.")
            return 1
    else:
        pw = args.password

    res = score_password(pw)
    if args.quiet:
        print(res["score"])
        return 0

    print(f"Strength: {res['score']}")
    print(f"Estimated entropy: {res['entropy']} bits")
    print("Feedback:")
    for f in res["feedback"]:
        print(f" - {f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
