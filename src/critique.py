import re

ACTION_VERBS = [
    "achieved", "managed", "led", "built", "designed", "implemented", "improved",
    "increased", "decreased", "launched", "created", "developed", "optimized",
    "analyzed", "coordinated", "delivered", "reduced", "streamlined", "automated",
]


def check_length(text):
    word_count = len(text.split())
    if word_count < 200:
        return "warning", f"Resume seems short ({word_count} words). Consider adding more detail on your experience."
    elif word_count > 1000:
        return "warning", f"Resume is quite long ({word_count} words). Consider trimming to roughly 1-2 pages worth of content."
    return "ok", f"Resume length looks reasonable ({word_count} words)."


def check_quantified_achievements(text):
    pattern = r"\d+%|\$\d+|\d+x\b|\d+\+"
    matches = re.findall(pattern, text)
    if len(matches) < 2:
        return "warning", "Few quantified achievements found. Try adding numbers, percentages, or dollar figures to show measurable impact."
    return "ok", f"Found {len(matches)} quantified metrics, good use of measurable impact."


def check_action_verbs(text):
    text_lower = text.lower()
    found_verbs = [verb for verb in ACTION_VERBS if verb in text_lower]
    if len(found_verbs) < 5:
        return "warning", 'Limited use of strong action verbs. Try starting bullet points with words like "led," "built," or "improved."'
    return "ok", f"Good use of action verbs ({len(found_verbs)} found)."


def check_contact_info(text):
    has_email = bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", text))
    has_phone = bool(re.search(r"(\+?\d{1,3}[\s-]?)?\d{10}", text))
    if has_email and has_phone:
        return "ok", "Contact information (email and phone) detected."
    return "warning", "Missing email or phone number, make sure your contact details are clearly visible near the top."


def run_all_checks(text):
    checks = [check_length, check_quantified_achievements, check_action_verbs, check_contact_info]
    return [check(text) for check in checks]