def get_badge(xp: int):
    """
    Returns (badge_emoji, badge_name)
    based on total XP.
    """

    if xp >= 800:
        return "🏆", "Chief Investigator"

    elif xp >= 600:
        return "⚖️", "Compliance Specialist"

    elif xp >= 450:
        return "🛡️", "Quality Guardian"

    elif xp >= 300:
        return "🧪", "Integrity Analyst"

    elif xp >= 150:
        return "📂", "Data Detective"

    elif xp >= 50:
        return "🔍", "Evidence Hunter"

    else:
        return "🥉", "Rookie Investigator"