def to_upper(text: str) -> str:
    return text.upper()

def to_lower(text: str) -> str:
    return text.lower()

def strip_text(text: str) -> str:
    return "\n".join(line.strip() for line in text.splitlines())

def replace_text(text: str, old: str, new: str) -> str:
    return text.replace(old, new)

def count_substring(text: str, sub: str) -> int:
    return text.count(sub)

def text_stats(text: str) -> dict:
    lines = text.splitlines()
    words = text.split()
    chars = len(text)
    return {
        "lines": len(lines),
        "words": len(words),
        "characters": chars
    }
