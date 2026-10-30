import os
from datetime import date

import pandas as pd
import requests
import streamlit as st

API_URL = os.getenv("EMPLOYEE_API_URL", "http://127.0.0.1:8000").rstrip("/")

st.set_page_config(
    page_title="PeopleDesk | People Operations & Payroll",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --ink: #0f172a;
    --muted: #64748b;
    --surface: #ffffff;
    --bg: #f8fafc;
    --brand: #6366f1;
    --brand-hover: #4f46e5;
    --border: #e2e8f0;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
}

.stApp {
    background-color: var(--bg);
    color: var(--ink);
}

/* Compact header */
[data-testid="stHeader"] {
    height: 2rem !important;
    background: transparent !important;
}

/* Hide Streamlit Deploy button */
.stAppDeployButton, [data-testid="stAppDeployButton"] {
    display: none !important;
}

/* Permanently lock sidebar open */
[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"] {
    display: none !important;
}

/* Top clearance */
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    max-width: 1440px;
}

/* Pill Tabs */
div[data-testid="stTabs"] [data-baseweb="tab-list"] {
    gap: 8px !important;
    background: transparent !important;
    border-bottom: 2px solid #e2e8f0 !important;
}

div[data-testid="stTabs"] button[data-baseweb="tab"],
div[data-testid="stTabs"] [role="tab"] {
    background-color: #f1f5f9 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 8px !important;
    padding: 8px 18px !important;
    opacity: 1 !important;
    visibility: visible !important;
}

div[data-testid="stTabs"] button[data-baseweb="tab"] p,
div[data-testid="stTabs"] button[data-baseweb="tab"] span,
div[data-testid="stTabs"] button[data-baseweb="tab"] div,
div[data-testid="stTabs"] [role="tab"] * {
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
    font-weight: 700 !important;
    font-size: 14px !important;
    opacity: 1 !important;
    visibility: visible !important;
}

div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"],
div[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    background-color: #e0e7ff !important;
    border-color: #6366f1 !important;
}

div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] p,
div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] span,
div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] * {
    color: #4f46e5 !important;
    -webkit-text-fill-color: #4f46e5 !important;
}

/* Form input labels visibility */
[data-testid="stWidgetLabel"] label,
[data-testid="stWidgetLabel"] p,
label p {
    color: #0f172a !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}

/* Sidebar Custom Styling */
[data-testid="stSidebar"] {
    background-color: #0d1527 !important;
    border-right: 1px solid #1e293b;
    min-width: 270px !important;
    max-width: 270px !important;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #94a3b8 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent !important;
    border: 0 !important;
    border-radius: 10px;
    padding: 8px 12px;
    color: #e2e8f0 !important;
    transition: all 0.15s ease-in-out;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #1e293b !important;
}

/* Brand Bar */
.brand {
    display: flex;
    gap: 12px;
    align-items: center;
    padding: 6px 2px 24px;
}

.brand-mark {
    width: 44px;
    height: 44px;
    display: grid;
    place-items: center;
    border-radius: 12px;
    background: linear-gradient(135deg, #6366f1, #4f46e5);
    color: white;
    font-size: 24px;
    box-shadow: 0 8px 20px rgba(99, 102, 241, 0.35);
}

.brand-name {
    font-size: 20px;
    font-weight: 800;
    letter-spacing: -0.5px;
    color: white;
}

.brand-sub {
    font-size: 11px;
    color: #94a3b8;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    font-weight: 600;
}

/* Eyebrow & Hero Header */
.eyebrow {
    color: #6366f1;
    font-weight: 700;
    font-size: 11.5px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 4px;
}

.hero-title {
    font-size: clamp(28px, 3.2vw, 42px);
    font-weight: 800;
    letter-spacing: -1.2px;
    line-height: 1.15;
    margin: 0;
    color: #0f172a;
}

.hero-copy {
    color: #64748b;
    font-size: 15px;
    margin-top: 6px;
}

.badge-live {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #ecfdf5;
    color: #059669;
    border: 1px solid #a7f3d0;
    padding: 6px 14px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 700;
}

.badge-docs {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #eef2ff;
    color: #4f46e5;
    border: 1px solid #c7d2fe;
    padding: 6px 14px;
    border-radius: 9999px;
    font-size: 12px;
    font-weight: 700;
    text-decoration: none !important;
    transition: transform 0.15s ease;
}

.badge-docs:hover {
    transform: translateY(-1px);
    background: #e0e7ff;
}

/* Metric Cards */
.metric-card {
    background: #ffffff;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.03);
    height: 100%;
}

.metric-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #64748b;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

.metric-icon-box {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    display: grid;
    place-items: center;
    background: #eef2ff;
    color: #6366f1;
    font-size: 16px;
}

.metric-number {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #0f172a;
    margin-top: 14px;
    line-height: 1;
}

.metric-footer {
    color: #94a3b8;
    font-size: 12px;
    margin-top: 6px;
}

/* Buttons */
div[data-testid="stButton"] button, div[data-testid="stFormSubmitButton"] button {
    border-radius: 10px;
    font-weight: 700;
    min-height: 42px;
    border: 0;
    background: #6366f1;
    color: #ffffff;
    box-shadow: 0 4px 14px rgba(99, 102, 241, 0.25);
    transition: all 0.15s ease-in-out;
}

div[data-testid="stButton"] button:hover, div[data-testid="stFormSubmitButton"] button:hover {
    background: #4f46e5;
    transform: translateY(-1px);
    box-shadow: 0 6px 18px rgba(99, 102, 241, 0.35);
}
</style>
""", unsafe_allow_html=True)


def api_get(path, default=None):
    try:
        response = requests.get(f"{API_URL}{path}", timeout=5)
        if response.ok:
            return response.json()
        return default
    except requests.exceptions.RequestException:
        return default


def api_error(response, fallback):
    try:
        return response.json().get("detail", fallback)
    except (ValueError, AttributeError):
        return fallback


def money(value):
    try:
        return f"₹{float(value):,.0f}"
    except (TypeError, ValueError):
        return "—"


def metric_card(label, value, icon, note):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-header">
                <span>{label}</span>
                <span class="metric-icon-box">{icon}</span>
            </div>
            <div class="metric-number">{value}</div>
            <div class="metric-footer">{note}</div>
        </div>
    """, unsafe_allow_html=True)


def show_api_error():
    st.error(f"⚠️ FastAPI backend is unreachable at `{API_URL}`. Ensure `uvicorn main:app --reload` is running.")


# Fetch live data
departments = api_get("/departments", [])
employees = api_get("/employees", [])
payslips = api_get("/payslips", [])
api_online = all(v is not None for v in (departments, employees, payslips))

# Lookup dictionaries
dept_name_by_id = {d.get("id"): str(d.get("name", "—")).title() for d in departments}

# Helper to format department dropdown items cleanly: "Engineering · Lead: Manager Name"
def format_dept_option(dept_id):
    if dept_id is None:
        return "Unassigned"
    matched = next((d for d in departments if d.get("id") == dept_id), None)
    if matched:
        d_name = str(matched.get("name", "Department")).strip().title()
        lead = str(matched.get("manager_name", "Unassigned")).strip().title()
        return f"{d_name}  ·  Lead: {lead}"
    return f"Department #{dept_id}"


# Sidebar
with st.sidebar:
    st.markdown("""
        <div class="brand">
            <div class="brand-mark">✦</div>
            <div>
                <div class="brand-name">PeopleDesk</div>
                <div class="brand-sub">People & Payroll</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<p style='font-size:11px;font-weight:700;color:#64748b!important;letter-spacing:1px;margin:10px 0 6px 10px'>WORKSPACE</p>", unsafe_allow_html=True)
    page = st.radio("Navigation", ["Overview", "Departments", "Employees", "Payroll & payslips"], label_visibility="collapsed")
    
    st.markdown("<div style='margin-top:28px'></div>", unsafe_allow_html=True)
    st.markdown(f"""
        <div style='padding:16px;background:#152038;border:1px solid #243354;border-radius:14px'>
            <div style='font-weight:700;font-size:13px;color:#fff'>⚡ Live FastAPI Connected</div>
            <div style='font-size:12px;color:#94a3b8;margin-top:6px;line-height:1.4'>
                Backend active on <code>{API_URL}</code>
            </div>
            <a href="{API_URL}/docs" target="_blank" style="display:inline-block;margin-top:10px;font-size:12px;color:#818cf8;font-weight:700;text-decoration:none">
                Open Swagger UI ↗
            </a>
        </div>
    """, unsafe_allow_html=True)


# ---------------- PAGE: OVERVIEW ----------------
if page == "Overview":
    head_col, action_col = st.columns([3.5, 2], vertical_alignment="center")
    with head_col:
        st.markdown('<div class="eyebrow">WORKSPACE DASHBOARD</div><h1 class="hero-title">Good work starts<br>with great people.</h1><div class="hero-copy">Real-time overview of headcount, organizational units, and payroll runs.</div>', unsafe_allow_html=True)
    with action_col:
        st.markdown(f"""
            <div style="display:flex;gap:8px;justify-content:flex-end;align-items:center;">
                <span class="badge-live">● Live Backend</span>
                <a href="{API_URL}/docs" target="_blank" class="badge-docs">✦ Swagger Docs ↗</a>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top:16px'></div>", unsafe_allow_html=True)
    if not api_online:
        show_api_error()

    total_payroll = sum(float(p.get("net_pay", 0) or 0) for p in payslips) if payslips else 0
    c1, c2, c3, c4 = st.columns(4)
    with c1: metric_card("Total Employees", f"{len(employees):,}", "👥", "Headcount across teams")
    with c2: metric_card("Departments", f"{len(departments):,}", "🏛️", "Active business units")
    with c3: metric_card("Payslips Generated", f"{len(payslips):,}", "📄", "Completed payroll cycles")
    with c4: metric_card("Net Payroll Disbursed", money(total_payroll), "₹", "Total net salary paid")

    st.markdown("<div style='margin-top:20px'></div>", unsafe_allow_html=True)
    grid_left, grid_right = st.columns([1.35, 1], gap="large")

    with grid_left:
        st.subheader("Employee Directory")
        st.caption("Latest team additions and designations")

        if employees:
            rows = []
            for idx, e in enumerate(employees[:8], start=1):
                emp_name = str(e.get("name", "—")).title()
                rows.append({
                    "ID": f"#{idx}",
                    "Employee": emp_name,
                    "Designation": str(e.get("designation", "—")).title(),
                    "Department": dept_name_by_id.get(e.get("department_id"), "Unassigned"),
                    "Salary": money(e.get("salary"))
                })
            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        else:
            st.info("No employee records found. Create employees in the **Employees** tab.")

    with grid_right:
        st.subheader("Departments & Leadership")
        st.caption("Organizational structure and reporting managers")

        if departments:
            for idx, d in enumerate(departments[:6], start=1):
                d_name = str(d.get("name", "Unnamed")).strip()
                initial = d_name[0].upper() if d_name else "D"
                st.markdown(f"""
                    <div style="display:flex;align-items:center;justify-content:space-between;padding:12px 14px;background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;margin-bottom:10px;box-shadow:0 2px 8px rgba(15,23,42,0.03)">
                        <div style="display:flex;align-items:center;gap:12px">
                            <div style="width:38px;height:38px;border-radius:10px;background:#eef2ff;color:#6366f1;display:grid;place-items:center;font-weight:800;font-size:15px">{initial}</div>
                            <div>
                                <div style="font-weight:700;font-size:14px;color:#0f172a">{d_name}</div>
                                <div style="font-size:12px;color:#64748b">Lead: {str(d.get('manager_name', 'Not assigned')).title()}</div>
                            </div>
                        </div>
                        <div style="font-size:11px;font-weight:700;color:#6366f1;background:#eef2ff;padding:4px 9px;border-radius:6px">Dept #{idx}</div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No departments created yet.")


# ---------------- PAGE: DEPARTMENTS ----------------
elif page == "Departments":
    st.markdown('<div class="eyebrow">ORGANIZATION</div><h1 class="hero-title">Departments</h1><div class="hero-copy">Configure departments, business units, and department leadership.</div>', unsafe_allow_html=True)
    st.markdown("<div style='margin-top:16px'></div>", unsafe_allow_html=True)

    dept_tabs = st.tabs(["Directory", "Add Department", "Update Department", "Delete Record"])

    with dept_tabs[0]:
        st.subheader(f"All Departments ({len(departments)})")
        st.caption("Currently active divisions and leadership")
        dept_rows = [{"ID": f"#{idx}", "Department": str(d.get('name')).title(), "Manager": str(d.get('manager_name')).title()} for idx, d in enumerate(departments, start=1)]
        st.dataframe(pd.DataFrame(dept_rows), use_container_width=True, hide_index=True)

    with dept_tabs[1]:
        st.subheader("Add Department")
        st.caption("Create a new organizational team")
        with st.form("add_dept_form", clear_on_submit=True):
            dept_name = st.text_input("Department Name", placeholder="e.g. Engineering, Sales, HR")
            manager_name = st.text_input("Lead / Manager Name", placeholder="e.g. Arhan Verma")
            submitted = st.form_submit_button("＋ Create Department", use_container_width=True)

        if submitted:
            if not dept_name.strip() or not manager_name.strip():
                st.warning("Please fill in both the department name and manager.")
            else:
                try:
                    res = requests.post(f"{API_URL}/departments", json={"name": dept_name.strip(), "manager_name": manager_name.strip()}, timeout=5)
                    if res.status_code == 201:
                        st.success("Department created successfully!")
                        st.rerun()
                    else:
                        st.error(api_error(res, "Could not create department."))
                except requests.exceptions.RequestException:
                    show_api_error()

    with dept_tabs[2]:
        st.subheader("Update Department Details")
        st.caption("Modify department title or leadership")
        dept_ids = [int(d["id"]) for d in departments if d.get("id") is not None]
        if not dept_ids:
            st.info("No departments available to update.")
        else:
            chosen_dept_id = st.selectbox(
                "Select Department to Edit",
                dept_ids,
                format_func=lambda i: f"{next((str(d.get('name','')).title() for d in departments if d.get('id') == i), 'Department')}"
            )
            if st.button("Fetch Department Record", use_container_width=True):
                try:
                    res = requests.get(f"{API_URL}/departments/{chosen_dept_id}", timeout=5)
                    if res.status_code == 200:
                        st.session_state["dept_to_edit"] = res.json()
                    else:
                        st.error(api_error(res, "Department not found."))
                except requests.exceptions.RequestException:
                    show_api_error()

            d_data = st.session_state.get("dept_to_edit")
            if d_data and d_data.get("id") == chosen_dept_id:
                with st.form("update_dept_form"):
                    u_dname = st.text_input("Department Name", value=d_data.get("name", ""))
                    u_dmgr = st.text_input("Lead / Manager Name", value=d_data.get("manager_name", ""))
                    update_dept_btn = st.form_submit_button("Save Changes", use_container_width=True)

                if update_dept_btn:
                    if not u_dname.strip() or not u_dmgr.strip():
                        st.warning("Both fields are required.")
                    else:
                        try:
                            res = requests.put(
                                f"{API_URL}/departments/{chosen_dept_id}",
                                json={"name": u_dname.strip(), "manager_name": u_dmgr.strip()},
                                timeout=5
                            )
                            if res.status_code == 200:
                                st.success("Department updated successfully.")
                                st.session_state.pop("dept_to_edit", None)
                                st.rerun()
                            else:
                                st.error(api_error(res, "Update failed."))
                        except requests.exceptions.RequestException:
                            show_api_error()

    with dept_tabs[3]:
        st.subheader("Delete Department Record")
        st.caption("Remove a department from the system (assigned employees will become unassigned)")
        if not departments:
            st.info("No departments to remove.")
        else:
            del_dept_id = st.selectbox(
                "Select Department to Remove",
                [d["id"] for d in departments],
                format_func=lambda i: f"{next((str(d.get('name','')).title() for d in departments if d.get('id') == i), 'Department')}"
            )
            confirm_dept = st.checkbox("I confirm that I want to permanently delete this department")
            if st.button("Delete Department", type="primary", disabled=not confirm_dept, use_container_width=True):
                try:
                    res = requests.delete(f"{API_URL}/departments/{del_dept_id}", timeout=5)
                    if res.status_code in (200, 204):
                        st.success("Department successfully removed.")
                        st.rerun()
                    else:
                        st.error(api_error(res, "Failed to delete department."))
                except requests.exceptions.RequestException:
                    show_api_error()


# ---------------- PAGE: EMPLOYEES ----------------
elif page == "Employees":
    st.markdown('<div class="eyebrow">PEOPLE MANAGEMENT</div><h1 class="hero-title">Employees</h1><div class="hero-copy">Create, update, search, and manage your team members.</div>', unsafe_allow_html=True)
    st.markdown("<div style='margin-top:16px'></div>", unsafe_allow_html=True)

    tabs = st.tabs(["Directory", "Add Employee", "Update Employee", "Delete Record"])
    available_dept_ids = [None] + [d["id"] for d in departments if d.get("id") is not None]

    with tabs[0]:
        st.subheader("Employee Roster")
        st.caption("Filter or search through all employees in the system")
        search = st.text_input("Filter directory", placeholder="Search by name, email, or role...", label_visibility="collapsed")
        filtered = [e for e in employees if search.lower() in " ".join(str(e.get(k, "")) for k in ("name", "email", "designation")).lower()] if search else employees
        rows = [{
            "ID": f"#{idx}",
            "Name": str(e.get("name", "—")).title(),
            "Email": e.get("email"),
            "Designation": str(e.get("designation", "—")).title(),
            "Department": dept_name_by_id.get(e.get("department_id"), "Unassigned"),
            "Salary": money(e.get("salary")),
            "Joining Date": str(e.get("joining_date", "—"))
        } for idx, e in enumerate(filtered, start=1)]
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    with tabs[1]:
        st.subheader("Add New Employee")
        st.caption("Validate inputs and trigger FastAPI POST endpoint")
        with st.form("add_emp_form", clear_on_submit=True):
            a, b = st.columns(2)
            with a:
                emp_name = st.text_input("Full Name", placeholder="e.g. Rohan Mehta")
                emp_email = st.text_input("Work Email", placeholder="rohan@company.com")
                emp_desig = st.text_input("Designation", placeholder="e.g. Senior Software Engineer")
            with b:
                emp_salary = st.number_input("Annual Salary (₹)", min_value=1.0, step=10000.0, value=650000.0)
                emp_date = st.date_input("Date of Joining", value=date.today())
                selected_dept_id = st.selectbox(
                    "Assign Department",
                    options=available_dept_ids,
                    format_func=format_dept_option
                )
            submitted = st.form_submit_button("＋ Add Employee to System", use_container_width=True)

        if submitted:
            if not emp_name.strip() or not emp_email.strip() or not emp_desig.strip():
                st.warning("Please complete name, email, and designation.")
            else:
                payload = {
                    "name": emp_name.strip(),
                    "email": emp_email.strip(),
                    "designation": emp_desig.strip(),
                    "salary": float(emp_salary),
                    "joining_date": str(emp_date),
                    "department_id": selected_dept_id
                }
                try:
                    res = requests.post(f"{API_URL}/employees", json=payload, timeout=5)
                    if res.status_code == 201:
                        st.success("Employee successfully added to database.")
                        st.rerun()
                    else:
                        st.error(api_error(res, "Could not add employee."))
                except requests.exceptions.RequestException:
                    show_api_error()

    with tabs[2]:
        st.subheader("Update Employee Details")
        st.caption("Fetch an existing record and push updates")
        emp_ids = [int(e["id"]) for e in employees if e.get("id") is not None]
        if not emp_ids:
            st.info("No employees available to update.")
        else:
            chosen_id = st.selectbox(
                "Select Employee to Edit",
                emp_ids,
                format_func=lambda i: f"{next((str(e.get('name','')).title() for e in employees if e.get('id') == i), 'Employee')}"
            )
            if st.button("Fetch Employee Record", use_container_width=True):
                try:
                    res = requests.get(f"{API_URL}/employees/{chosen_id}", timeout=5)
                    if res.status_code == 200:
                        st.session_state["emp_to_edit"] = res.json()
                    else:
                        st.error(api_error(res, "Employee not found."))
                except requests.exceptions.RequestException:
                    show_api_error()

            data = st.session_state.get("emp_to_edit")
            if data and data.get("id") == chosen_id:
                curr_dept_id = data.get("department_id")
                dept_idx = available_dept_ids.index(curr_dept_id) if curr_dept_id in available_dept_ids else 0

                with st.form("update_emp_form"):
                    a, b = st.columns(2)
                    with a:
                        u_name = st.text_input("Name", value=data.get("name", ""))
                        u_email = st.text_input("Email", value=data.get("email", ""))
                        u_desig = st.text_input("Designation", value=data.get("designation", ""))
                    with b:
                        u_salary = st.number_input("Salary (₹)", min_value=1.0, value=float(data.get("salary", 1)))
                        u_dept_id = st.selectbox(
                            "Department",
                            options=available_dept_ids,
                            index=dept_idx,
                            format_func=format_dept_option
                        )
                    update = st.form_submit_button("Save Changes", use_container_width=True)

                if update:
                    payload = {
                        "name": u_name.strip(),
                        "email": u_email.strip(),
                        "designation": u_desig.strip(),
                        "salary": float(u_salary),
                        "joining_date": data.get("joining_date", str(date.today())),
                        "department_id": u_dept_id
                    }
                    try:
                        res = requests.put(f"{API_URL}/employees/{chosen_id}", json=payload, timeout=5)
                        if res.status_code == 200:
                            st.success("Employee record updated.")
                            st.session_state.pop("emp_to_edit", None)
                            st.rerun()
                        else:
                            st.error(api_error(res, "Update failed."))
                    except requests.exceptions.RequestException:
                        show_api_error()

    with tabs[3]:
        st.subheader("Delete Employee Record")
        st.caption("Permanently delete a record from the database")
        if not employees:
            st.info("No records to remove.")
        else:
            del_id = st.selectbox(
                "Select Employee to Remove",
                [e["id"] for e in employees],
                format_func=lambda i: f"{next((str(e.get('name','')).title() for e in employees if e.get('id') == i), 'Employee')}"
            )
            confirm = st.checkbox("I confirm that I want to permanently delete this employee")
            if st.button("Delete Record", type="primary", disabled=not confirm, use_container_width=True):
                try:
                    res = requests.delete(f"{API_URL}/employees/{del_id}", timeout=5)
                    if res.status_code in (200, 204):
                        st.success("Employee successfully removed.")
                        st.rerun()
                    else:
                        st.error(api_error(res, "Failed to delete employee."))
                except requests.exceptions.RequestException:
                    show_api_error()


# ---------------- PAGE: PAYROLL ----------------
else:
    st.markdown('<div class="eyebrow">COMPENSATION & PAYROLL</div><h1 class="hero-title">Payroll & Payslips</h1><div class="hero-copy">Execute automated payroll calculations and access employee payslips.</div>', unsafe_allow_html=True)
    st.markdown("<div style='margin-top:16px'></div>", unsafe_allow_html=True)

    a, b, c = st.columns(3)
    total_basic = sum(float(p.get("basic", 0) or 0) for p in payslips) if payslips else 0
    total_deductions = sum(float(p.get("deductions", 0) or 0) for p in payslips) if payslips else 0
    with a: metric_card("Total Payslips", f"{len(payslips):,}", "📄", "All generated cycles")
    with b: metric_card("Gross Basic Payroll", money(total_basic), "₹", "Sum of base salaries")
    with c: metric_card("Total Deductions", money(total_deductions), "📉", "TDS, benefits, and deductions")

    st.markdown("<div style='margin-top:20px'></div>", unsafe_allow_html=True)
    pay_tabs = st.tabs(["Run Payroll", "Payslip Register", "Employee Breakdown"])
    emp_options = {f"{str(e.get('name', 'Employee')).title()}": e.get("id") for e in employees}

    with pay_tabs[0]:
        st.subheader("Generate Monthly Payslip")
        st.caption("Calculates net pay based on base salary and deductions via FastAPI backend")
        if not emp_options:
            st.info("Please create employees first before executing payroll.")
        else:
            with st.form("generate_payslip_form", clear_on_submit=True):
                col_e, col_m, col_y, col_d = st.columns([1.5, 1, 1, 1])
                with col_e:
                    selected_emp = st.selectbox("Employee", list(emp_options.keys()))
                with col_m:
                    pay_month = st.selectbox("Pay Month", list(range(1, 13)), index=date.today().month - 1, format_func=lambda m: date(2000, m, 1).strftime("%B"))
                with col_y:
                    pay_year = st.number_input("Pay Year", min_value=2020, max_value=2030, value=date.today().year)
                with col_d:
                    deductions = st.number_input("Deductions (₹)", min_value=0.0, step=500.0, value=2500.0)
                submitted = st.form_submit_button("Generate & Disburse Payslip", use_container_width=True)

            if submitted:
                employee_id = emp_options[selected_emp]
                try:
                    res = requests.post(
                        f"{API_URL}/payslips/generate/{employee_id}",
                        json={"month": int(pay_month), "year": int(pay_year), "deductions": float(deductions)},
                        timeout=5
                    )
                    if res.status_code == 201:
                        st.success("Payslip generated successfully.")
                        st.rerun()
                    else:
                        st.error(api_error(res, "Failed to generate payslip."))
                except requests.exceptions.RequestException:
                    show_api_error()

    with pay_tabs[1]:
        st.subheader("All Generated Records")
        st.caption("Comprehensive ledger of all payroll transactions")
        pay_rows = [{
            "Slip ID": f"#{idx}",
            "Period": f"{p.get('month')}/{p.get('year')}",
            "Basic Salary": money(p.get("basic")),
            "Deductions": money(p.get("deductions")),
            "Net Pay": money(p.get("net_pay"))
        } for idx, p in enumerate(payslips, start=1)]
        st.dataframe(pd.DataFrame(pay_rows), use_container_width=True, hide_index=True)

    with pay_tabs[2]:
        st.subheader("Individual History")
        st.caption("Audit trail for a specific employee")
        if not employees:
            st.info("No employees available.")
        else:
            history_id = st.selectbox("Select Employee", list(emp_options.values()), format_func=lambda i: next((f"{str(e.get('name')).title()}" for e in employees if e.get("id") == i), str(i)))
            if st.button("Query Payslip Records", use_container_width=True):
                try:
                    res = requests.get(f"{API_URL}/payslips/{history_id}", timeout=5)
                    if res.status_code == 200:
                        st.session_state["history_records"] = res.json()
                        st.session_state["history_employee"] = history_id
                    else:
                        st.error(api_error(res, "Could not load payslips."))
                except requests.exceptions.RequestException:
                    show_api_error()

            if st.session_state.get("history_employee") == history_id:
                history = st.session_state.get("history_records", [])
                h_rows = [{
                    "Slip ID": f"#{idx}",
                    "Period": f"{p.get('month')}/{p.get('year')}",
                    "Basic Salary": money(p.get("basic")),
                    "Deductions": money(p.get("deductions")),
                    "Net Pay": money(p.get("net_pay"))
                } for idx, p in enumerate(history, start=1)]
                st.dataframe(pd.DataFrame(h_rows), use_container_width=True, hide_index=True)