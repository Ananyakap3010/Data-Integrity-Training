"""
modules.py — Module content, quizzes, and Reveal Clue functionality.
Each module renderer receives `award_xp` and `is_completed` callables from main.py.
"""

import streamlit as st
from datetime import datetime
import time

# ── Shared helpers ─────────────────────────────────────────────────────────────

def _terminal_header(icon: str, module_id: str, title: str, subtitle: str):
    """Renders the top module header bar."""
    st.markdown(f"""
    <div style="border-bottom:1px solid #1A2A4A;padding-bottom:18px;margin-bottom:24px;">
      <p style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;color:#4A7A9B;
                letter-spacing:0.2em;margin:0;">{icon} CASE FILE // {module_id}</p>
      <h1 style="color:#7EE8FA;font-size:2.2rem;margin:4px 0 2px;">{title}</h1>
      <p style="color:#8A9AAA;font-size:1rem;margin:0;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def _clue_section(module_key: str, clue_text: str, clue_label: str):
    """Sidebar expander with a Reveal Clue button — state is per-module."""
    reveal_key = f"clue_revealed_{module_key}"
    if reveal_key not in st.session_state:
        st.session_state[reveal_key] = False

    with st.expander("🔍  CASE CLUES — Tap to expand", expanded=False):
        st.markdown(f"""
        <p style="font-family:monospace;font-size:0.75rem;color:#4A6A8A;
                  letter-spacing:0.1em;margin-bottom:12px;">
          INTELLIGENCE BRIEF // {clue_label}
        </p>
        """, unsafe_allow_html=True)

        if not st.session_state[reveal_key]:
            if st.button("▶  Reveal Clue", key=f"reveal_{module_key}"):
                st.session_state[reveal_key] = True
                st.rerun()
            st.markdown('<p style="font-family:monospace;font-size:0.8rem;color:#2A3A4A;">[ ENCRYPTED — clearance required ]</p>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="clue-box">💡 {clue_text}</div>', unsafe_allow_html=True)


def _complete_button(module_key: str, award_xp_fn, is_completed_fn, success_msg: str):
    """Renders Complete Module button with XP-farming guard."""
    st.markdown("---")
    col1, col2 = st.columns([3, 1])

    with col1:
        already_done = is_completed_fn(module_key)
        btn_label = "✓ MODULE COMPLETE" if already_done else "⬡  Mark Module Complete"
        if st.button(btn_label, type="primary", use_container_width=True,
                     key=f"complete_{module_key}", disabled=already_done):
            granted = award_xp_fn(module_key)
            if granted:
                st.balloons()
                st.success(f"✔ +100 XP awarded. {success_msg}")
                time.sleep(0.4)
                st.rerun()
            else:
                st.info("Module already logged. No duplicate XP awarded.")

    with col2:
        if is_completed_fn(module_key):
            st.markdown('<div style="text-align:center;padding:10px;font-family:monospace;'
                        'font-size:0.75rem;color:#4AE88A;'>LOGGED ✓</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="text-align:center;padding:10px;font-family:monospace;'
                        'font-size:0.75rem;color:#4A6A8A;'>PENDING</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 2 — Audit Trail Breach
# ══════════════════════════════════════════════════════════════════════════════

def render_module2(award_xp, is_completed):
    _terminal_header(
        icon="🔴",
        module_id="MOD-02",
        title="Audit Trail Breach",
        subtitle="Identify the falsified timestamp in the chain of data handoff.",
    )

    _clue_section(
        module_key="module2",
        clue_text="Data handoff timing — look at the delta between the instrument export timestamp "
                  "and the LIMS receipt timestamp. Any gap exceeding lab SOP tolerances is a red flag.",
        clue_label="HANDOFF TIMING ANOMALY",
    )

    st.markdown("### Briefing")
    st.markdown("""
> An analyst in Site B's stability lab has been flagged for potential audit-trail manipulation.
> Raw HPLC data was exported at **14:32 UTC** but LIMS shows receipt at **09:17 UTC** — *three hours earlier*.
> Your task: investigate the event log and confirm whether a timestamp backdating occurred.
""")

    st.markdown("### Evidence Log")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
<div style="background:#0D1A2A;border:1px solid #1A2A4A;border-radius:6px;padding:16px;">
  <p style="font-family:monospace;font-size:0.75rem;color:#4A7A9B;margin:0 0 10px;">
    INSTRUMENT EXPORT LOG
  </p>
  <p style="font-family:monospace;font-size:0.85rem;color:#C8D8E8;margin:4px 0;">
    [14:32:07 UTC] FILE: RUN_2024_B112.raw<br>
    [14:32:09 UTC] CHECKSUM: 4a9f...c12d OK<br>
    [14:32:11 UTC] TRANSFER: initiated → LIMS
  </p>
</div>
""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
<div style="background:#0D1A2A;border:1px solid #6A1A1A;border-radius:6px;padding:16px;">
  <p style="font-family:monospace;font-size:0.75rem;color:#FA7E7E;margin:0 0 10px;">
    LIMS RECEIPT LOG ⚠ ANOMALY
  </p>
  <p style="font-family:monospace;font-size:0.85rem;color:#C8D8E8;margin:4px 0;">
    [09:17:44 UTC] FILE: RUN_2024_B112.raw<br>
    [09:17:45 UTC] ANALYST: jsmith<br>
    [09:17:47 UTC] STATUS: accepted
  </p>
</div>
""", unsafe_allow_html=True)

    st.markdown("### 🧩 Analysis Quiz")
    q1 = st.radio(
        "What does a LIMS receipt timestamp that is *earlier* than the instrument export timestamp indicate?",
        ["Network lag — normal system behavior",
         "Clock skew between servers — investigate further",
         "Backdated entry — audit trail integrity breach",
         "DST offset — automatic adjustment"],
        key="m2_q1", index=None
    )
    if q1:
        if "Backdated entry" in q1:
            st.success("✔ Correct. Timestamps cannot flow backward in a validated system without manual manipulation.")
        else:
            st.error("✘ Re-examine the timestamps. Which direction does time flow?")

    q2 = st.radio(
        "Under 21 CFR Part 11, which action is required when an audit trail anomaly is confirmed?",
        ["Delete and re-enter the record",
         "Initiate a deviation report and investigate",
         "Ask the analyst to re-run the sample",
         "Archive and ignore — system errors are expected"],
        key="m2_q2", index=None
    )
    if q2:
        if "deviation report" in q2:
            st.success("✔ Correct. A formal deviation + CAPA is mandatory.")
        else:
            st.error("✘ Regulatory frameworks require documentation, not correction-by-deletion.")

    _complete_button(
        module_key="module2",
        award_xp_fn=award_xp,
        is_completed_fn=is_completed,
        success_msg="Audit trail breach recorded in case file. Module 3 is now unlocked.",
    )


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 3 — Chain of Custody
# ════════════════════════════════════════════════════════════════════════

def render_module3(award_xp, is_completed):
    _terminal_header(
        icon="🟡",
        module_id="MOD-03",
        title="Chain of Custody",
        subtitle="Trace the signature discrepancy across sample transfer records.",
    )

    _clue_section(
        module_key="module3",
        clue_text="Signature discrepancy — compare the electronic signature hash on the transfer "
                  "manifest with the analyst's registered key in the user management system. "
                  "A mismatch means someone else signed in their name.",
        clue_label="SIGNATURE DISCREPANCY",
    )

    st.markdown("### Briefing")
    st.markdown("""
> Sample QC-447 was transferred from Cold Storage Room 3 to QC Lab 2 at **11:05 UTC**.
> The transfer manifest was e-signed by **A. Reyes**. However, badge access logs show
> Reyes was **off-site** at a conference from 08:00–17:00 that day.
> Investigate whether a proxy signature violation occurred.
""")

    st.markdown("### Chain of Custody Timeline")
    steps = [
        ("10:50", "Sample QC-447 removed from -20°C cold storage", "info"),
        ("11:00", "Transfer manifest created — Initiator: T. Voss", "info"),
        ("11:05", "E-signature applied — Recorded signer: A. Reyes ⚠", "error"),
        ("11:07", "Sample accepted at QC Lab 2 — Receiver: M. Park", "info"),
        ("11:09", "Badge log — A. Reyes: OFF-SITE (conference badge scan, 3rd party venue)", "warning"),
    ]
    for ts, event, kind in steps:
        color = {"info": "#1A3A5C", "error": "#3A0A0A", "warning": "#2A1800"}[kind]
        border = {"info": "#2A5A8C", "error": "#8A2A2A", "warning": "#6A4A00"}[kind]
        icon_  = {"info": "▸", "error": "⚠", "warning": "⚡"}[kind]
        st.markdown(f"""
<div style="background:{color};border-left:3px solid {border};border-radius:0 6px 6px 0;
            padding:10px 16px;margin-bottom:8px;font-family:monospace;font-size:0.85rem;">
  <span style="color:#4A7A9B;">[{ts} UTC]</span>  {icon_} {event}
</div>
""", unsafe_allow_html=True)

    st.markdown("### 🧩 Analysis Quiz")
    q1 = st.radio(
        "An e-signature applied while the registered signer is provably off-site constitutes:",
        ["A minor SOP deviation — self-correct with a note",
         "A proxy signature violation — a 21 CFR Part 11 breach",
         "A system timestamp error — reboot the server",
         "Acceptable practice if the signer gave verbal approval"],
        key="m3_q1", index=None
    )
    if q1:
        if "proxy signature" in q1:
            st.success("✔ Correct. E-signatures must be unique to the individual and non-transferable.")
        else:
            st.error("✘ Verbal approval does not satisfy electronic records regulations.")

    q2 = st.radio(
        "What is the FIRST step an investigator should take upon identifying this discrepancy?",
        ["Notify the analyst to re-sign the document retroactively",
         "Quarantine sample QC-447 and freeze related records pending investigation",
         "Discard QC-447 and prepare a fresh sample",
         "File internally and wait for the annual audit"],
        key="m3_q2", index=None
    )
    if q2:
        if "Quarantine" in q2:
            st.success("✔ Correct. Chain of custody integrity must be preserved; quarantine protects the investigation.")
        else:
            st.error("✘ Acting on or destroying the sample before investigation could constitute evidence tampering.")

    _complete_button(
        module_key="module3",
        award_xp_fn=award_xp,
        is_completed_fn=is_completed,
        success_msg="Signature breach logged. Module 10 — Data Engineering — is now unlocked.",
    )


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 9 — Current Industry Threats
# ══════════════════════════════════════════════════════════════════════════════

def render_module9(award_xp, is_completed):
    _terminal_header(
        icon="🟠",
        module_id="MOD-09",
        title="Current Industry Threats",
        subtitle="Map the systemic vulnerabilities that make pharmaceutical data integrity fragile.",
    )

    _clue_section(
        module_key="module9",
        clue_text="The human flaw — every manual keystroke is a potential crime scene. "
                  "When analysts transcribe from instrument screens into databases by hand, "
                  "the gap between what happened and what was recorded is where fraud hides.",
        clue_label="MANUAL PROCESS VECTOR",
    )

    st.markdown("### Threat Assessment Briefing")
    st.markdown("""
> Intelligence confirms the pharmaceutical sector is operating with **five active systemic 
> vulnerabilities**. These are not theoretical — they are the root causes behind the majority 
> of FDA 483 observations and Warning Letters issued in the last decade.
> Study each vector. Classify its severity. Your analysis feeds the case file.
""")

    st.markdown("### ⚠ Active Threat Vectors")

    threats = [
        {
            "id": "TH-01",
            "name": "Data Quality vs. Volume",
            "severity": "CRITICAL",
            "severity_color": "#FA4444",
            "severity_bg": "#2A0A0A",
            "icon": "📊",
            "body": (
                "Laboratories generate terabytes of raw instrument data daily. "
                "Human reviewers cannot physically read, cross-reference, and verify every record "
                "at that scale — creating systematic blind spots that bad actors or honest errors slip through undetected."
            ),
            "stat": "1 in 5 FDA Warning Letters cite data volume as a contributing factor.",
        },
        {
            "id": "TH-02",
            "name": "Manual Transcription (The Human Flaw)",
            "severity": "CRITICAL",
            "severity_color": "#FA4444",
            "severity_bg": "#2A0A0A",
            "icon": "⌨️",
            "body": (
                "Despite validated LIMS software existing, many labs still require analysts to manually "
                "type results from instrument printouts into databases. Each keystroke is an uncontrolled "
                "variable — a single digit transposition can alter a batch disposition."
            ),
            "stat": "Manual entry is implicated in ~40% of data integrity deviations.",
        },
        {
            "id": "TH-03",
            "name": "Interoperability (Tower of Babel)",
            "severity": "HIGH",
            "severity_color": "#FFA040",
            "severity_bg": "#2A1800",
            "icon": "🔌",
            "body": (
                "Instrument Vendor A's proprietary software cannot communicate with Vendor B's system. "
                "Labs resort to insecure workarounds — exporting to unlocked Excel files, emailing CSVs, "
                "or hand-copying values — each step breaking the unbroken audit trail required by 21 CFR Part 11."
            ),
            "stat": "Excel intermediaries are cited in the majority of data gap investigations.",
        },
        {
            "id": "TH-04",
            "name": "Scalability Collapse",
            "severity": "HIGH",
            "severity_color": "#FFA040",
            "severity_bg": "#2A1800",
            "icon": "💾",
            "body": (
                "As global clinical trials expand, legacy on-premise servers buckle under incoming data loads. "
                "When servers crash mid-transfer, records are silently lost — no audit entry, no error log, "
                "no recovery path. The data simply ceases to exist."
            ),
            "stat": "Server overload events have led to complete batch record loss in multi-site trials.",
        },
        {
            "id": "TH-05",
            "name": "Evolving Regulatory Compliance",
            "severity": "MEDIUM",
            "severity_color": "#FFD740",
            "severity_bg": "#1E1A00",
            "icon": "📋",
            "body": (
                "The FDA, EMA, and ICH update their digital data expectations continuously. "
                "A process considered 'validated' five years ago may now be classified as a critical vulnerability. "
                "Organizations relying on static SOPs without annual regulatory gap analysis are perpetually behind."
            ),
            "stat": "ICH Q9(R1) and EU Annex 11 revisions introduced new controls many sites haven't implemented.",
        },
    ]

    for t in threats:
        st.markdown(f"""
<div style="background:{t['severity_bg']};border:1px solid rgba(255,255,255,0.06);
            border-left:3px solid {t['severity_color']};border-radius:0 8px 8px 0;
            padding:16px 20px;margin-bottom:12px;">
  <div style="display:flex;align-items:center;gap:12px;margin-bottom:8px;">
    <span style="font-size:1.3rem;">{t['icon']}</span>
    <div>
      <span style="font-family:'Share Tech Mono',monospace;font-size:0.65rem;
                   color:#4A6A8A;letter-spacing:0.15em;">{t['id']}</span>
      <h4 style="margin:0;color:#C8D8E8;font-size:1rem;">{t['name']}</h4>
    </div>
    <span style="margin-left:auto;font-family:monospace;font-size:0.65rem;
                 padding:3px 10px;border-radius:3px;
                 background:#0A0E1A;border:1px solid {t['severity_color']};
                 color:{t['severity_color']};letter-spacing:0.1em;">
      {t['severity']}
    </span>
  </div>
  <p style="color:#8A9AAA;font-size:0.9rem;margin:0 0 8px;line-height:1.6;">{t['body']}</p>
  <p style="font-family:'Share Tech Mono',monospace;font-size:0.72rem;
             color:#4A6A8A;margin:0;border-top:1px solid rgba(255,255,255,0.05);
             padding-top:8px;">▸ FIELD INTELLIGENCE: {t['stat']}</p>
</div>
""", unsafe_allow_html=True)

    # ── Interactive Threat Classifier ─────────────────────────────────────────
    st.markdown("### 🧩 Threat Classification Exercise")
    st.markdown("For each scenario below, identify the primary threat vector it represents.")

    scenarios = [
        {
            "key": "m9_s1",
            "scenario": "An analyst copies an HPLC purity result of **99.1%** from a paper printout "
                        "into the LIMS, but accidentally types **91.1%**. The batch passes release anyway "
                        "because the spec is ≥90.0%, and the error goes undetected.",
            "answer": "TH-02: Manual Transcription",
            "options": [
                "TH-01: Data Quality vs. Volume",
                "TH-02: Manual Transcription",
                "TH-03: Interoperability",
                "TH-04: Scalability Collapse",
            ],
            "feedback_correct": "Correct. The root cause is the manual keystroke — not the software, not the spec. Instrument-to-LIMS direct integration eliminates this entirely.",
            "feedback_wrong": "Look again. The data existed correctly on the printout. The error was introduced at the point of human transfer.",
        },
        {
            "key": "m9_s2",
            "scenario": "A stability coordinator exports potency data from the HPLC system as a CSV, "
                        "opens it in Excel to reformat column headers for the LIMS import template, "
                        "saves, and uploads. No audit trail exists for the Excel editing session.",
            "answer": "TH-03: Interoperability",
            "options": [
                "TH-02: Manual Transcription",
                "TH-03: Interoperability",
                "TH-05: Evolving Regulatory Compliance",
                "TH-04: Scalability Collapse",
            ],
            "feedback_correct": "Correct. The Excel workaround exists solely because the two systems cannot talk directly. The untracked editing window is the audit trail gap.",
            "feedback_wrong": "The data didn't change by hand — but the gap is the unvalidated intermediary format forced by system incompatibility.",
        },
        {
            "key": "m9_s3",
            "scenario": "During a Phase III global trial, 14 sites simultaneously upload 48-hour stability "
                        "timepoint data. The central server times out. Three sites receive upload confirmations "
                        "that are never written to disk. The records are irretrievable.",
            "answer": "TH-04: Scalability Collapse",
            "options": [
                "TH-01: Data Quality vs. Volume",
                "TH-03: Interoperability",
                "TH-04: Scalability Collapse",
                "TH-05: Evolving Regulatory Compliance",
            ],
            "feedback_correct": "Correct. Infrastructure failing under concurrent load — with silent data loss and no recovery path — is the scalability collapse vector.",
            "feedback_wrong": "Volume triggered the failure, but the root cause is the infrastructure's inability to scale — not the data quality itself.",
        },
    ]

    score_key = "m9_quiz_score"
    if score_key not in st.session_state:
        st.session_state[score_key] = 0

    all_answered = True
    correct_count = 0

    for i, s in enumerate(scenarios):
        st.markdown(f"""
<div style="background:#0D1A2A;border:1px solid #1A2A4A;border-radius:8px;
            padding:16px 20px;margin-bottom:8px;">
  <p style="font-family:monospace;font-size:0.65rem;color:#4A6A8A;
             letter-spacing:0.15em;margin:0 0 6px;">SCENARIO {i+1:02d}</p>
  <p style="color:#C8D8E8;font-size:0.95rem;margin:0;">{s['scenario']}</p>
</div>
""", unsafe_allow_html=True)

        answer = st.radio(
            f"Classify Scenario {i+1}:",
            s["options"],
            key=s["key"],
            index=None,
            label_visibility="collapsed",
        )

        if answer is None:
            all_answered = False
        elif s["answer"] in answer:
            correct_count += 1
            st.success(f"✔ {s['feedback_correct']}")
        else:
            st.error(f"✘ {s['feedback_wrong']}")

    if all_answered:
        pct = int((correct_count / len(scenarios)) * 100)
        bar_color = "#4AE88A" if correct_count == len(scenarios) else "#FFA040" if correct_count >= 2 else "#FA4444"
        st.markdown(f"""
<div style="background:#0D1A2A;border:1px solid #1A3A5C;border-radius:8px;
            padding:18px 20px;margin-top:16px;text-align:center;">
  <p style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
             color:#4A7A9B;letter-spacing:0.15em;margin:0 0 8px;">
    THREAT CLASSIFICATION SCORE
  </p>
  <p style="font-family:'Share Tech Mono',monospace;font-size:2rem;
             color:{bar_color};margin:0;text-shadow:0 0 10px {bar_color}88;">
    {correct_count}/{len(scenarios)} &nbsp;—&nbsp; {pct}%
  </p>
  <p style="color:#8A9AAA;font-size:0.85rem;margin:8px 0 0;">
    {"Perfect threat classification. Clearance upgrade logged." if correct_count == len(scenarios)
      else "Partial classification. Review threat vectors before proceeding." if correct_count >= 2
      else "Insufficient classification accuracy. Re-read the threat briefing."}
  </p>
</div>
""", unsafe_allow_html=True)

    _complete_button(
        module_key="module9",
        award_xp_fn=award_xp,
        is_completed_fn=is_completed,
        success_msg="Current challenge vectors logged. Module 10 — Data Engineering — is now unlocked.",
    )


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 10 — Data Engineering (Automating Integrity)
# ══════════════════════════════════════════════════════════════════════════════

def render_module10(award_xp, is_completed):
    _terminal_header(
        icon="🟢",
        module_id="MOD-10",
        title="Data Engineering: Automating Integrity",
        subtitle="Build a logic gate pipeline that flags anomalous timestamps in real time.",
    )

    _clue_section(
        module_key="module10",
        clue_text="Agentic AI does not just alert humans — it can autonomously lock a compromised "
                  "workstation before data is permanently overwritten. The key is deterministic "
                  "logic gates feeding into probabilistic AI risk scores.",
        clue_label="AI AUTONOMOUS RESPONSE",
    )

    st.markdown("### Mission Brief")
    st.markdown("""
> Modern GxP environments use **automated pipelines** to eliminate human keystroke errors.
> Your task: build a logic-gate integrity checker. Given a batch record timestamp,
> the pipeline must automatically flag records where the timestamp is in the future,
> the delta between instrument and LIMS exceeds SOP tolerance, or the record hash mismatches.
""")

    st.markdown("### 🔧 Interactive Pipeline Builder")
    st.markdown("Configure the logic gates below and run the integrity check against sample records.")

    with st.form("pipeline_form"):
        col1, col2 = st.columns(2)
        with col1:
            max_delta = st.slider("Max allowed instrument→LIMS delta (minutes)", 1, 60, 15)
            flag_future = st.checkbox("Flag timestamps in the future", value=True)
        with col2:
            flag_backdated = st.checkbox("Flag timestamps > delta threshold", value=True)
            flag_hash_mismatch = st.checkbox("Flag checksum mismatches", value=True)

        submitted = st.form_submit_button("▶  Run Integrity Pipeline", use_container_width=True)

    if submitted:
        now = datetime.utcnow()
        records = [
            {"id": "RUN_2024_B110", "instrument_ts": "2024-06-01 09:00", "lims_ts": "2024-06-01 09:08", "hash_match": True},
            {"id": "RUN_2024_B111", "instrument_ts": "2024-06-01 14:32", "lims_ts": "2024-06-01 09:17", "hash_match": True},
            {"id": "RUN_2024_B112", "instrument_ts": "2030-01-01 00:00", "lims_ts": "2030-01-01 00:01", "hash_match": True},
            {"id": "RUN_2024_B113", "instrument_ts": "2024-06-02 10:00", "lims_ts": "2024-06-02 10:02", "hash_match": False},
            {"id": "RUN_2024_B114", "instrument_ts": "2024-06-03 08:30", "lims_ts": "2024-06-03 08:44", "hash_match": True},
        ]

        st.markdown("#### Pipeline Output")
        all_clear = True
        for rec in records:
            i_ts = datetime.strptime(rec["instrument_ts"], "%Y-%m-%d %H:%M")
            l_ts = datetime.strptime(rec["lims_ts"],       "%Y-%m-%d %H:%M")
            delta_mins = (l_ts - i_ts).total_seconds() / 60

            flags = []
            if flag_future    and i_ts > now:               flags.append("FUTURE_TIMESTAMP")
            if flag_backdated and abs(delta_mins) > max_delta: flags.append(f"DELTA_EXCEEDED({abs(delta_mins):.0f}m)")
            if flag_hash_mismatch and not rec["hash_match"]: flags.append("HASH_MISMATCH")

            if flags:
                all_clear = False
                flag_str = " | ".join(flags)
                st.markdown(f"""
<div style="background:#2A0A0A;border:1px solid #8A2A2A;border-left:3px solid #FA4444;
            border-radius:0 6px 6px 0;padding:10px 16px;margin-bottom:6px;font-family:monospace;font-size:0.8rem;">
  ⚠ <strong style="color:#FA7E7E;">{rec['id']}</strong>
  &nbsp;&nbsp;<span style="color:#FA4444;">FLAGGED: {flag_str}</span>
</div>
""", unsafe_allow_html=True)
            else:
                st.markdown(f"""
<div style="background:#0A2010;border:1px solid #1A6A2A;border-left:3px solid #4AE88A;
            border-radius:0 6px 6px 0;padding:10px 16px;margin-bottom:6px;font-family:monospace;font-size:0.8rem;">
  ✓ <strong style="color:#4AE88A;">{rec['id']}</strong>
  &nbsp;&nbsp;<span style="color:#2A9A4A;">PASS — all gates cleared</span>
</div>
""", unsafe_allow_html=True)

        if all_clear:
            st.success("Pipeline complete. No anomalies detected across all records.")
        else:
            st.warning(f"Pipeline complete. Flagged records require investigator review under 21 CFR Part 11.")

    st.markdown("### The Technology Stack")
    tabs = st.tabs(["☁ Cloud Platforms", "⚙ Data Engineering", "🤖 GenAI", "🛡 Agentic AI"])

    with tabs[0]:
        st.markdown("""
**Cloud Data Lakes** centralize all global batch records into a single, infinitely scalable, 
disaster-recoverable vault — eliminating the vulnerability of local hard drives.
Data sovereignty, geo-redundancy, and role-based access controls replace physical filing cabinets.
""")
    with tabs[1]:
        st.markdown("""
**Automated ETL pipelines** remove the human keystroke from data transfer entirely.
The moment an instrument generates a result file, the pipeline extracts, validates, 
transforms, and loads it into the database — with an immutable audit hash attached at each step.
""")
    with tabs[2]:
        st.markdown("""
**Generative AI** ingests thousands of pages of raw batch records and drafts regulatory 
submission summaries in minutes — eliminating fatigue-based transcription errors and 
saving thousands of reviewer hours per product lifecycle.
""")
    with tabs[3]:
        st.markdown("""
**Agentic AI** acts as an autonomous digital investigator running 24/7. It detects 
a suspicious pattern (e.g., system clock manipulation), escalates risk score above a threshold, 
and automatically locks the compromised workstation — *before* data is permanently corrupted.
This is integrity by design, not by detection after the fact.
""")

    _complete_button(
        module_key="module10",
        award_xp_fn=award_xp,
        is_completed_fn=is_completed,
        success_msg="AI modernization countermeasures logged. You've reached Lead Investigator rank!",
    )
