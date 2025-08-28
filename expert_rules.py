def get_expert_recommendation(athlete, ml_prob, ml_label):

    # Κανόνας 1: Όριο ηλικίας
    if athlete.get("age", 0) >= 40:
        age_note = "Age >= 40: lower volumes, emphasize recovery and mobility."
    else:
        age_note = None

    # Κανόνας 2: Χαμηλή μέση βαθμολογία που δίνεται από το feedback
    if "avg_rating" in athlete and athlete["avg_rating"] is not None:
        # Βεβαιωνόμαστε ότι μπορούμε να μετατρέψουμε την τιμή σε float
        try:
            avg = float(athlete["avg_rating"])
        except (TypeError, ValueError):
            avg = None

        if avg is not None:
            # Αν ο μέσος όρος είναι πολύ χαμηλός -> μειώνουμε ένταση
            if avg <= 2.0:
                plan = [
                    "2-3x/week: foundational strength, slow progression, extra recovery days"
                ]
                if age_note:
                    plan.append(age_note)
                return {
                    "program": "Adjusted Lower Intensity",
                    "reason": f"Previous feedback low (avg_rating={avg:.1f}), reducing intensity.",
                    "plan": plan
                }
            # Αν ο μέσος όρος είναι υψηλός -> ανεβάζουμε την ένταση να είναι αντίστοιχη με label = 1
            elif avg >= 4.0:
                plan = [
                     "4-5x/week: strength split (Push, Pull, Legs).",
                     "Intensity: 75-90% 1RM cycles; periodize 4-week microcycles.",
                    "Incorporate progressive overload and 1 heavy compound session/week."
                ]
                if age_note:
                     plan.append(age_note)
                return {
                     "program": "High Intensity (feedback reinforced)",
                     "reason": f"Previous feedback high (avg_rating={avg:.1f}), reinforce intensity.",
                     "plan": plan
                }
    # Κανόνας 3: Ιστορικό τραυματισμού
    if athlete.get("injury_history", 0) == 1:
        return {
            "program": "Rehabilitation / Low Intensity",
            "reason": "History of injury — follow rehab and consult physiotherapist.",
            "plan": [
                "3x/week: mobility + light strength (bodyweight, bands)",
                "Focus on rehab exercises and monitoring"
            ]
        }


    # Κανόνας 4: Χρόνια εμπειρίας + ML(υψηλή ένταση)
    if ml_label == 1 and athlete.get("experience_years", 0) >= 4:
        plan = [
            "4-5x/week: strength split (Push, Pull, Legs).",
            "Intensity: 75-90% 1RM cycles; periodize 4-week microcycles.",
            "Incorporate progressive overload and 1 heavy compound session/week."
        ]
        if age_note:
            plan.append(age_note)
        return {"program": "High Intensity", "reason": f"ML suggests high intensity (p={ml_prob:.2f}).", "plan": plan}

    # Κανόνας 5: Χρόνια εμπειρίας + ML(όχι υψηλή ένταση)
    if ml_label == 0 and athlete.get("experience_years", 0) >= 2:
        plan = [
            "3-4x/week: mixed strength & hypertrophy sessions.",
            "Intensity: 60-75% 1RM, emphasis on technique.",
            "Add conditioning sessions 1-2x/week."
        ]
        if age_note:
            plan.append(age_note)
        return {"program": "Medium Intensity", "reason": f"ML suggests moderate (p={ml_prob:.2f}).", "plan": plan}

    # Κανόνας 6: Αν δεν εφαρμόζεται κάποιος προηγούμενος κανόνας
    plan = [
        "2-3x/week: foundational strength (squat pattern, hinge, push, pull).",
        "Intensity: RPE-based, learn form, progressive overload slowly."
    ]
    if age_note:
        plan.append(age_note)
    return {"program": "Beginner / Low Intensity", "reason": "Default / conservative choice.", "plan": plan}