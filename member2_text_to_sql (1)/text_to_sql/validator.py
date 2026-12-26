"""First safety layer: text checks. executor.py adds SQLite-level enforcement."""
import re

FORBIDDEN = ("INSERT", "UPDATE", "DELETE", "DROP", "ALTER", "CREATE",
             "ATTACH", "DETACH", "PRAGMA", "VACUUM", "REINDEX", "TRUNCATE")

# String literals, quoted identifiers and comments, matched left to right
_IGNORED = re.compile(
    r"'(?:[^']|'')*'|\"(?:[^\"]|\"\")*\"|`[^`]*`|\[[^\]]*\]|--[^\n]*|/\*.*?\*/",
    re.S)


def validate_sql(sql):
    """Return (is_valid, error_message)."""
    if not sql or not sql.strip():
        return False, "Empty query."
    code = _IGNORED.sub(" ", sql).strip().rstrip(";").strip()
    if ";" in code:
        return False, "Only one statement is allowed."
    if not re.match(r"(SELECT|WITH)\b", code, re.I):
        return False, "Only SELECT queries are allowed."
    for word in FORBIDDEN:
        if re.search(rf"\b{word}\b", code, re.I):
            return False, f"Forbidden keyword: {word}."
    return True, None
