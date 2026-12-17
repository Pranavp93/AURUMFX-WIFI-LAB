
import streamlit as st
from datetime import datetime, timezone
from supabase import create_client


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AURUMFX PRO Cloud",
    page_icon="🛡️",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM STYLE
# --------------------------------------------------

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
    padding: 18px;
    border: 1px solid #b99545;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SUPABASE CONFIGURATION
# --------------------------------------------------

try:
    SUPABASE_URL = st.secrets["SUPABASE_URL"]
    SUPABASE_KEY = st.secrets["SUPABASE_PUBLISHABLE_KEY"]
except Exception:
    st.error("Supabase configuration missing. Check Streamlit Secrets.")
    st.stop()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "supabase_client" not in st.session_state:
    st.session_state.supabase_client = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# --------------------------------------------------
# LOGIN
# --------------------------------------------------

st.title("🛡️ AURUMFX PRO")
st.subheader("Cloud Security Center")
st.caption("Authenticated Live Network Monitoring")
st.divider()


if st.session_state.supabase_client is None:

    st.header("Supabase User Login")

    with st.form("login_form"):
        email = st.text_input("Email address")
        password = st.text_input(
            "Password",
            type="password"
        )
        login_button = st.form_submit_button("Login")

    if login_button:
        if not email or not password:
            st.warning("Enter your email and password.")
        else:
            try:
                client = create_client(
                    SUPABASE_URL,
                    SUPABASE_KEY
                )

                result = client.auth.sign_in_with_password({
                    "email": email,
                    "password": password
                })

                if result.user and result.session:
                    st.session_state.supabase_client = client
                    st.session_state.user_email = email
                    st.rerun()
                else:
                    st.error("Login unsuccessful.")

            except Exception:
                st.error(
                    "Login failed. Check your credentials "
                    "and Supabase Auth settings."
                )

    st.info("Please log in to view your private monitoring data.")
    st.stop()


# --------------------------------------------------
# LOGOUT
# --------------------------------------------------

client = st.session_state.supabase_client

if st.sidebar.button("Logout"):
    try:
        client.auth.sign_out()
    except Exception:
        pass

    st.session_state.supabase_client = None
    st.session_state.user_email = None
    st.rerun()


st.sidebar.title("AURUMFX PRO")
st.sidebar.caption("Authenticated User")
st.sidebar.write(st.session_state.user_email)

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Wi-Fi Security",
        "Network Inventory",
        "About"
    ]
)


# --------------------------------------------------
# FETCH LATEST LIVE DATA
# --------------------------------------------------

def get_latest_data():
    response = (
        client.table("live_monitoring")
        .select("id, created_at, payload")
        .eq("payload->>mode", "LIVE")
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )

    if response.data:
        return response.data[0]

    return None


def display_live_dashboard():

    st.header("Live Monitoring Dashboard")

    try:
        record = get_latest_data()
    except Exception:
        st.error(
            "Unable to retrieve monitoring data. "
            "Check your login and database permissions."
        )
        return

    if not record:
        st.warning("No LIVE monitoring records found.")
        return

    payload = record.get("payload", {})
    checks = payload.get("checks", {})

    connection = payload.get(
        "connection_status", "UNKNOWN"
    )

    created_at = record.get("created_at")

    # Parse timestamp
    try:
        timestamp = datetime.fromisoformat(
            created_at.replace("Z", "+00:00")
        )

        age_seconds = (
            datetime.now(timezone.utc) - timestamp
        ).total_seconds()

        last_update = timestamp.strftime(
            "%Y-%m-%d %H:%M:%S UTC"
        )

    except (ValueError, TypeError, AttributeError):
        age_seconds = None
        last_update = "Unknown"

    st.subheader("Live Status")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Connection",
        connection
    )

    col2.metric(
        "Monitoring Mode",
        payload.get("mode", "UNKNOWN")
    )

    col3.metric(
        "Record ID",
        str(record.get("id", "N/A"))
    )

    if age_seconds is not None:
        if age_seconds > 180:
            st.error(
                "STALE DATA: No recent upload. "
                "Check your local monitoring sender."
            )
        else:
            st.success("Latest monitoring data received.")

    st.caption(f"Last update: {last_update}")

    st.divider()
    st.subheader("Connectivity Checks")

    check_names = [
        ("DNS", "dns"),
        ("Internet", "internet"),
        ("HTTPS / TLS", "https_tls"),
        ("Default Gateway", "gateway")
    ]

    columns = st.columns(4)

    for index, (label, key) in enumerate(check_names):
        status = checks.get(key, "UNKNOWN")

        with columns[index]:
            st.metric(label, status)

    st.divider()

    st.subheader("Monitoring Information")

    st.write("Project:", payload.get("project", "N/A"))
    st.write("Module:", payload.get("module", "N/A"))
    st.write(
        "Operating System:",
        payload.get("operating_system", "N/A")
    )
    st.write(
        "Security Assessment:",
        payload.get(
            "security_status",
            "Connectivity checks only"
        )
    )

    st.caption(
        "These are connectivity checks, not a complete "
        "security or vulnerability assessment."
    )

    st.divider()
    st.caption(
        "AURUMFX PRO | Private authenticated monitoring"
    )


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

if page == "Dashboard":

    display_live_dashboard()

elif page == "Wi-Fi Security":

    st.header("Wi-Fi Security")
    st.info(
        "This cloud page displays connectivity status only. "
        "Detailed local Wi-Fi scanning is not uploaded."
    )

elif page == "Network Inventory":

    st.header("Network Inventory")
    st.warning(
        "Private IP, MAC address, hostname and gateway "
        "details are intentionally excluded from cloud uploads."
    )

elif page == "About":

    st.header("About AURUMFX PRO")
    st.write(
        "A network security learning and monitoring project."
    )
    st.write("Local environment: Windows / Kali Linux WSL2")
    st.write("Cloud environment: Streamlit Community Cloud")
    st.write("Database: Supabase")
    st.caption(
        "Use monitoring tools only on systems you own "
        "or are authorized to monitor."
    )
