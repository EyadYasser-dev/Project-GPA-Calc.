# ---------- 3. LOGIC & ADVISOR ----------
def get_previous():
    """Previous credits and CGPA typed in the top boxes (0 if invalid)."""
    try:
        return float(entry_prev_cr.get() or 0), float(entry_prev_gpa.get() or 0)
    except ValueError:
        return 0.0, 0.0

def calculate_cgpa(courses):
    """CGPA = previous semesters + the given courses. Returns (cgpa, total credits)."""
    prev_cr, prev_gpa = get_previous()
    total_cr = prev_cr + sum(c[2] for c in courses)
    total_pts = prev_cr * prev_gpa + sum(GRADE_POINTS[c[3]] * c[2] for c in courses)
    return (total_pts / total_cr if total_cr > 0 else 0.0), total_cr

def get_standing(gpa, has_courses):
    if not has_courses: return "No data"
    if gpa >= 3.5: return "Excellent"
    if gpa >= 3.0: return "Good"
    if gpa >= 2.0: return "Satisfactory"
    return "At Risk"

def one_letter_up(grade):
    target = min(GRADE_POINTS[grade] + 1.0, 4.0)
    candidates = [g for g, points in GRADE_POINTS.items() if points >= target]
    return min(candidates, key=lambda g: GRADE_POINTS[g])

def generate_smart_advice(courses, cgpa, total_ch):
    if not courses:
        return "Add some courses in the 'My Courses' tab to receive smart academic advice."

    # The course where a better grade helps the most (credits x points lost)
    cid, name, credits, grade = max(courses, key=lambda c: c[2] * (4.0 - GRADE_POINTS[c[3]]))

    if GRADE_POINTS[grade] < 4.0:
        better = one_letter_up(grade)
        simulated = [(c[0], c[1], c[2], better if c[0] == cid else c[3]) for c in courses]
        new_cgpa, _ = calculate_cgpa(simulated)
        focus_advice = (
            f"🎯 Study Priority: Focus heavily on '{name}' ({credits} credits, current grade: {grade}).\n"
            f"• Why? If you raise this grade to a {better}, your overall CGPA will jump from "
            f"{cgpa:.2f} to {new_cgpa:.2f} (+{new_cgpa - cgpa:.2f})."
        )
    else:
        focus_advice = "🎯 Study Priority: Amazing job! All your major courses are at top grades."

    eligible = cgpa >= 2.5 and total_ch >= 30
    status = "✅ Eligible!" if eligible else "❌ Not yet eligible."
    missing = "" if eligible else f" ({max(0, 30 - total_ch):g} CH more needed)"
    intern_advice = (
        f"💼 Internship Status: {status} Rules: min 2.5 CGPA & 30 CH per 2 semesters [ if you are year 1 or 3 ].\n"
        f"You have {total_ch:g} CH{missing} and a {cgpa:.2f} CGPA."
    )

    return f"{focus_advice}\n\n--------------------------------------------------\n\n{intern_advice}"