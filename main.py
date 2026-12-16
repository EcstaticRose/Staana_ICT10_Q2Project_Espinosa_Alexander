from pyscript import document

# ============================================================
# COMBINED PyScript — Student Showcase 2026
# ============================================================


# ---- SEATWORK 1: ICT Club Checker ----
def candidate_checker(event=None):
    club_members = [
        "Joaquin Ortiz", "Allison Burgers", "Ladis Washerum", "Tony Stark",
        "Steve Rogers", "Clark Kent", "Peter Parker", "Doctor Strange",
        "Aivind Belen", "Alexander Asis", "Jason Momoa", "Xander Espinosa"
    ]
    f_name = document.getElementById('first_name').value.strip()
    l_name = document.getElementById('last_name').value.strip()
    full_name = (f_name + ' ' + l_name).title().strip()
    is_member = full_name in club_members
    messages = (
        f"Sorry {full_name}, your name is not on the list.",
        f"Congratulations {full_name}! You are now part of the ICT club."
    )
    document.getElementById('result').innerText = messages[is_member]
    document.getElementById('first_name').value = ""
    document.getElementById('last_name').value = ""


# ---- SKILLS TEST: Element Checker ----
placeholder = {
    "H":  ("Hydrogen",   1,   1.008),
    "He": ("Helium",     2,   4.0026),
    "C":  ("Carbon",     6,   12.011),
    "N":  ("Nitrogen",   7,   14.007),
    "O":  ("Oxygen",     8,   15.999),
    "F":  ("Fluorine",   9,   18.998),
    "Ne": ("Neon",       10,  20.180),
    "P":  ("Phosphorus", 15,  30.974),
    "S":  ("Sulfur",     16,  32.06),
    "Cl": ("Chlorine",   17,  35.45),
}

def element_checker(event=None):
    result_div = document.getElementById('element_result')
    result_div.innerHTML = ""
    element = document.getElementById('element_name').value.strip().title()
    if not element:
        result_div.innerHTML = '<p class="text-danger fw-bold">Please enter an element symbol.</p>'
        return
    result = placeholder.get(element, ("Element not found", "-", "-"))
    if result[0] == "Element not found":
        result_div.innerHTML = f'<p class="text-danger fw-bold">"{element}" is not found in the non-metals list.</p>'
    else:
        result_div.innerHTML = f"""
        <b>Symbol:</b> {element}<br>
        <b>Element:</b> {result[0]}<br>
        <b>Atomic Number:</b> {result[1]}<br>
        <b>Atomic Mass:</b> {result[2]}<br>
        """


# ---- DRILL 2: School Club Members ----
grade7 = {"Alice Johnson", "Ben Carter", "Chloe Diaz", "David Kim"}
grade8 = {"Eva Martinez", "Frank Wu", "Grace Lee", "Henry Patel"}
grade9 = {"Ivy Nguyen", "Jack Robinson", "Kara Singh", "Liam Turner"}
grade10 = {"Mia Chen", "Noah Garcia", "Olivia Brown", "Peter Novak"}
added_members = set()

def result_checker(event=None):
    fname = document.getElementById('member_first').value.strip()
    lname = document.getElementById('member_last').value.strip()
    full = (fname + " " + lname).title().strip()
    new_member = set([full]) - {""}
    global added_members
    added_members |= new_member
    master_set = grade7 | grade8 | grade9 | grade10 | added_members
    members_list = sorted(master_set)
    total = len(master_set)
    output_html = f"""
    <div>
        <div><b>ALL MEMBERS ({total}):</b></div>
        <div>{', '.join(members_list)}</div>
        <div><b>TOTAL MEMBERS: {total}</b></div>
    </div>
    """
    document.getElementById('output').innerHTML = output_html
    document.getElementById('member_first').value = ""
    document.getElementById('member_last').value = ""

initial_master = grade7 | grade8 | grade9 | grade10
initial_sorted = sorted(initial_master)
initial_total = len(initial_master)
initial_html = f"""
<div>
    <div><b>ALL MEMBERS ({initial_total}):</b></div>
    <div>{', '.join(initial_sorted)}</div>
    <div><b>TOTAL MEMBERS: {initial_total}</b></div>
</div>
"""
document.getElementById('output').innerHTML = initial_html