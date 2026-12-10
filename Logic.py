# ==========================================
# 1. SETTINGS & GRADE SCALE
# ==========================================
from logging import root
import os
import tkinter as tk
from tkinter import ttk , messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "gpa_app.db")

GRADE_POINTS = {
    "A+": 4.3, "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D+": 1.3, "D": 1.0, "F": 0.0
}

# University Color Palette
PURPLE = "#4B2A7B"
PURPLE_LIGHT = "#EBE4F5"
CYAN = "#00A9CE"
ORANGE = "#F58220"
BG = "#F6F3FA"
WHITE = "#FFFFFF"
TEXT = "#2A2038"
#===========================================
# 2. LOGIC & ADVISOR FUNCTIONS
# ==========================================
def calculate_gpa(courses):
    total_pts = sum(GRADE_POINTS[grade] * credits for _, _, credits, grade in courses)
    total_cr = sum(credits for _, _, credits, _ in courses)
    return total_pts / total_cr if total_cr > 0 else 0.0

def calculate_cgpa(courses):
    """Calculates overall CGPA combining previous semesters + current semester."""
    current_pts = sum(GRADE_POINTS[grade] * credits for _, _, credits, grade in courses)
    current_cr = sum(credits for _, _, credits, _ in courses)
    
    try:
        prev_cr = float(entry_prev_cr.get() or 0)
        prev_gpa = float(entry_prev_gpa.get() or 0.0)
    except ValueError:
        prev_cr = 0.0
        prev_gpa = 0.0
        
    prev_pts = prev_cr * prev_gpa
    total_pts = prev_pts + current_pts
    total_cr = prev_cr + current_cr
    
    return total_pts / total_cr if total_cr > 0 else 0.0, total_cr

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

def generate_smart_advice(courses, semester_gpa, cgpa, total_ch):
    if not courses:
        return "Add some courses in the 'My Courses' tab to receive smart academic advice."
    
    best_course = max(courses, key=lambda c: c[2] * (4.0 - GRADE_POINTS[c[3]]))
    cid, name, credits, grade = best_course
    
    current_pts = GRADE_POINTS[grade]
    if current_pts < 4.0:
        better_grade = one_letter_up(grade)
        simulated_courses = [(c_id, c_name, c_cr, better_grade if c_id == cid else c_gr) for c_id, c_name, c_cr, c_gr in courses]
        new_sem_gpa = calculate_gpa(simulated_courses)
        
        # Recalculate CGPA with simulation
        try:
            prev_cr = float(entry_prev_cr.get() or 0)
            prev_gpa = float(entry_prev_gpa.get() or 0.0)
        except ValueError:
            prev_cr, prev_gpa = 0.0, 0.0
        
        sim_total_pts = (prev_cr * prev_gpa) + sum(GRADE_POINTS[g] * c for _, _, c, g in simulated_courses)
        new_cgpa = sim_total_pts / total_ch if total_ch > 0 else 0.0
        gain = new_cgpa - cgpa
        
        focus_advice = (
            f"🎯 **Study Priority:** Focus heavily on **'{name}'** ({credits} credits, current grade: {grade}).\n"
            f"• *Why?* If you raise this grade to a **{better_grade}**, your overall **CGPA will jump from "
            f"{cgpa:.2f} to {new_cgpa:.2f} (+{gain:.2f})**."
        )
    else:
        focus_advice = "🎯 **Study Priority:** Amazing job! All your major courses are at top grades."

    # Internship Check: Min 2.5 CGPA and 30 CH per 2 semesters (Total 30 CH overall requirement check, Years 1 or 3)
    if cgpa >= 2.5 and total_ch >= 30:
        intern_advice = (
            f"💼 **Internship Status:** ✅ **Eligible!** You have {total_ch} total CH and a {cgpa:.2f} CGPA, "
            f"meeting university rules (min 2.5 CGPA & 30 CH per 2 semesters) [ brackets: if you are year 1 or 3 ]."
        )
    else:
        needed_cr = max(0, 30 - total_ch)
        intern_advice = (
            f"💼 **Internship Status:** ❌ **Not yet eligible.** Rules: min 2.5 CGPA & 30 CH per 2 semesters. "
            f"You have {total_ch} CH ({needed_cr} CH more needed) and a {cgpa:.2f} CGPA [ brackets: if you are year 1 or 3 ]."
        )

    return f"{focus_advice}\n\n--------------------------------------------------\n\n{intern_advice}"

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)


tab_courses = tk.Frame(notebook, bg=BG)
tab_whatif = tk.Frame(notebook, bg=BG)
tab_advisor = tk.Frame(notebook, bg=BG)

notebook.add(tab_courses, text="  My Courses  ")
notebook.add(tab_whatif, text="  What-If Simulator  ")
notebook.add(tab_advisor, text="  Smart Study Advisor  ")



frame_prev = tk.LabelFrame(tab_courses, text=" Previous Semesters Summary (Optional for CGPA) ", bg=WHITE, fg=PURPLE, font=("Arial", 9, "bold"), padx=10, pady=6)
frame_prev.pack(fill="x", padx=10, pady=5)


tk.Label(frame_prev, text="Prev Total Credits:", bg=WHITE).pack(side="left", padx=5)
entry_prev_cr = tk.Entry(frame_prev, width=6)
entry_prev_cr.pack(side="left", padx=5)
entry_prev_cr.insert(0, "0")
entry_prev_cr.bind("<KeyRelease>", refresh_all)

tk.Label(frame_prev, text="Prev CGPA:", bg=WHITE).pack(side="left", padx=10)
entry_prev_gpa = tk.Entry(frame_prev, width=6)
entry_prev_gpa.pack(side="left", padx=5)
entry_prev_gpa.insert(0, "0.0")
entry_prev_gpa.bind("<KeyRelease>", refresh_all)

refresh_all()  # Initial refresh to populate the advisor tab with default values
root.mainloop()