import json
from pathlib import Path
from datetime import datetime

import streamlit as st

import network_info
import wifi_analyzer
import security_analyzer


BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

st.set_page_config(
    page_title="AURUMFX PRO - Local Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: white;
}
h1, h2, h3 {
    color: #e5bd63;
}
div[data-testid="stMetric"] {
    background-color: #172338;
    padding: 15px;
    border: 1px solid #b99545;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


def get_reports():
    if not REPORT_DIR.exists():
        return []

    return sorted(
        [
            file for file in REPORT_DIR.iterdir()
            if file.is_file()
            and file.suffix.lower() in (".txt", ".json", ".csv")
        ],
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )


def latest_report(prefix):
    files = [
        file for file in get_reports()
        if file.name.startswith(prefix)
    ]
    return files[0] if files else None


def show_report_status():
    wifi = latest_report("wifi_report_")
    network = latest_report("network_report_")
    security = latest_report("security_report_")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Wi-Fi Reports",
        "Available" if wifi else "Not generated"
    )
    col2.metric(
        "Network Reports",
        "Available" if network else "Not generated"
    )
    col3.metric(
        "Security Reports",
        "Available" if security else "Not generated"
    )


st.title("🛡️ AURUMFX PRO")
st.subheader("Local Network Security Dashboard")
st.caption("Local monitoring environment | Kali Linux / WSL")
st.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Wi-Fi Security",
        "Network Inventory",
        "Security Analysis",
        "Reports",
        "About"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Checks run only when you press the relevant button.")


if page == "Dashboard":

    st.header("System Dashboard")

    st.info(
        "Local dashboard. Results are collected from the "
        "available local operating-system interfaces."
    )

    col1, col2 = st.columns(2)

    col1.metric("Operating System", "Linux / WSL")
    col2.metric("Project Mode", "LOCAL")

    st.divider()
    st.subheader("Report Availability")
    show_report_status()

    st.divider()
    st.subheader("Project Information")
    st.write("Project: AURUMFX PRO")
    st.write("Environment: Local Kali Linux / WSL")
    st.write("Reports directory:", str(REPORT_DIR))


elif page == "Wi-Fi Security":

    st.header("Wi-Fi Connection Information")

    st.warning(
        "This reads available Wi-Fi connection information. "
        "It does not scan nearby wireless networks."
    )

    if st.button("Run Wi-Fi Check", type="primary"):

        with st.spinner("Reading Wi-Fi information..."):
            try:
                data = wifi_analyzer.get_wifi_info()
                wifi_analyzer.save_reports(data)
                st.session_state["wifi_result"] = data
                st.success("Wi-Fi check completed and report saved.")

            except Exception as error:
                st.error(f"Wi-Fi check failed: {error}")

    if "wifi_result" in st.session_state:
        st.subheader("Latest Wi-Fi Result")
        st.json(st.session_state["wifi_result"])


elif page == "Network Inventory":

    st.header("Local Network Inventory")

    st.write(
        "Collects local IP, MAC address, gateway, "
        "network interfaces and connectivity test results."
    )

    st.warning(
        "Network information is collected from this local "
        "WSL/Linux environment, not from the cloud."
    )

    if st.button("Run Network Inventory", type="primary"):

        with st.spinner("Collecting network information..."):
            try:
                data = network_info.get_network_info()
                network_info.save_reports(data)
                st.session_state["network_result"] = data
                st.success("Network inventory completed and reports saved.")

            except Exception as error:
                st.error(f"Network inventory failed: {error}")

    if "network_result" in st.session_state:
        st.subheader("Network Information")
        st.json(st.session_state["network_result"])


elif page == "Security Analysis":

    st.header("Network Security Checks")

    st.info(
        "These are basic defensive connectivity checks, "
        "not a complete security audit."
    )

    if st.button("Run Security Checks", type="primary"):

        with st.spinner("Running security checks..."):
            try:
                checks = security_analyzer.run_security_checks()

                report = {
                    "project": "AURUMFX PRO",
                    "module": "Security Analyzer",
                    "date": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    ),
                    "checks": checks
                }

                security_analyzer.save_reports(report)
                st.session_state["security_result"] = report
                st.success("Security checks completed and reports saved.")

            except Exception as error:
                st.error(f"Security checks failed: {error}")

    if "security_result" in st.session_state:
        report = st.session_state["security_result"]

        st.subheader("Security Check Results")

        for name, result in report["checks"].items():
            status = result.get("status", "UNKNOWN")

            if status == "PASS":
                st.success(f"{name}: {status}")
            elif status == "FAIL":
                st.error(f"{name}: {status}")
            else:
                st.warning(f"{name}: {status}")

            st.json(result)


elif page == "Reports":

    st.header("Report Manager")

    reports = get_reports()

    if not reports:
        st.info("No reports found. Run a check first.")
    else:
        st.write(f"Total report files: {len(reports)}")

        selected = st.selectbox(
            "Select a report",
            reports,
            format_func=lambda file: file.name
        )

        if selected:
            content = selected.read_text(
                encoding="utf-8",
                errors="replace"
            )

            st.subheader(selected.name)

            if selected.suffix.lower() == ".json":
                try:
                    st.json(json.loads(content))
                except json.JSONDecodeError:
                    st.text(content)

            else:
                st.text_area(
                    "Report Content",
                    content,
                    height=350
                )

            st.download_button(
                "Download Report",
                data=content,
                file_name=selected.name,
                mime="text/plain"
            )


elif page == "About":

    st.header("About AURUMFX PRO")

    st.write(
        "AURUMFX PRO is a network security learning "
        "and monitoring project."
    )

    st.write("Environment: Kali Linux / WSL")
    st.write("Dashboard: Local Streamlit application")

    st.warning(
        "Use these tools only on systems and networks "
        "you own or are authorized to inspect."
    )

st.divider()
st.caption("AURUMFX PRO | Local Network Security Dashboard")
