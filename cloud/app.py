import streamlit as st
from datetime import datetime, timezone

from supabase import create_client


st.set_page_config(
    page_title="AURUMFX PRO Cloud",
    page_icon="🛡️",
    layout="wide"
)

STALE_AFTER_SECONDS = 180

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


def get_supabase_settings():
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_PUBLISHABLE_KEY"]

        if not url or not key:
            return None, None

        return url, key

    except Exception:
        return None, None


def login():
    st.title("🛡️ AURUMFX PRO")
    st.subheader("Cloud Security Center")
    st.caption("Authenticated Live Monitoring Dashboard")

    url, key = get_supabase_settings()

    if not url or not key:
        st.error("Supabase configuration is missing.")
        st.info(
            "Configure SUPABASE_URL and "
            "SUPABASE_PUBLISHABLE_KEY in Streamlit Secrets."
        )
        return

    with st.form("login_form"):
        email = st.text_input("Supabase account email")
        password = st.text_input(
            "Supabase account password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if submitted:
        if not email.strip() or not password:
            st.warning("Enter your email and password.")
            return

        try:
            client = create_client(url, key)

            result = client.auth.sign_in_with_password({
                "email": email.strip(),
                "password": password
            })

            if not result.user or not result.session:
                st.error("Login failed. Check your credentials.")
                return

            st.session_state["supabase_client"] = client
            st.session_state["user_id"] = result.user.id
            st.session_state["user_email"] = result.user.email

            st.rerun()

        except Exception:
            st.error(
                "Login failed. Check your credentials and "
                "Supabase authentication configuration."
            )


def get_latest_record(client, user_id):
    response = (
        client.table("live_monitoring")
        .select("id, created_at, payload")
        .eq("user_id", user_id)
        .order("created_at", desc=True)
        .limit(1)
        .execute()
    )

    if not response.data:
        return None

    return response.data[0]


def parse_timestamp(value):
    if not value:
        return None

    try:
        parsed = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)

        return parsed.astimezone(timezone.utc)

    except (ValueError, TypeError, AttributeError):
        return None


def show_dashboard(client, user_id):
    st.title("🛡️ AURUMFX PRO")
    st.subheader("Live Cloud Monitoring")

    col1, col2 = st.columns([3, 1])

    with col1:
        st.caption(
            f"Authenticated user: "
            f"{st.session_state.get('user_email', 'User')}"
        )

    with col2:
        if st.button("Logout", use_container_width=True):
            try:
                client.auth.sign_out()
            except Exception:
                pass

            for key in (
                "supabase_client",
                "user_id",
                "user_email"
            ):
                st.session_state.pop(key, None)

            st.rerun()

    st.divider()

    if st.button("🔄 Refresh Monitoring Data"):
        st.rerun()

    try:
        record = get_latest_record(client, user_id)

    except Exception:
        st.error(
            "Unable to retrieve monitoring data. "
            "Check database access and RLS policies."
        )
        return

    if not record:
        st.warning("No monitoring records found for this account.")
        st.info(
            "Start cloud_sender.py on your local monitoring "
            "computer to upload live records."
        )
        return

    payload = record.get("payload") or {}

    if not isinstance(payload, dict):
        st.error("The monitoring record has an invalid payload.")
        return

    timestamp = parse_timestamp(record.get("created_at"))

    st.subheader("Monitoring Overview")

    connection = payload.get("connection_status", "UNKNOWN")
    mode = payload.get("mode", "UNKNOWN")

    col1, col2, col3 = st.columns(3)

    col1.metric("Connection", str(connection))
    col2.metric("Monitoring Mode", str(mode))
    col3.metric("Record ID", str(record.get("id", "N/A")))

    st.divider()
    st.subheader("Connectivity Checks")

    checks = payload.get("checks") or {}

    if not isinstance(checks, dict):
        checks = {}

    check_names = [
        ("DNS", "dns"),
        ("Internet", "internet"),
        ("HTTPS / TLS", "https_tls"),
        ("Gateway", "gateway")
    ]

    columns = st.columns(4)

    for column, (label, key) in zip(columns, check_names):
        value = str(checks.get(key, "UNKNOWN")).upper()
        column.metric(label, value)

    st.divider()
    st.subheader("Last Monitoring Update")

    if timestamp:
        now = datetime.now(timezone.utc)
        age_seconds = max(0, (now - timestamp).total_seconds())

        st.write(
            timestamp.strftime("%Y-%m-%d %H:%M:%S UTC")
        )

        st.caption(
            f"Last update: {int(age_seconds)} seconds ago"
        )

        if age_seconds > STALE_AFTER_SECONDS:
            st.warning(
                "STALE DATA: No recent monitoring update "
                "within 180 seconds. Check cloud_sender.py."
            )
        else:
            st.success("Monitoring data is recent.")

    else:
        st.warning(
            "The database timestamp could not be interpreted."
        )

    st.caption(
        "Security status: "
        + str(payload.get("security_status", "UNKNOWN"))
    )

    st.info(
        "These are basic connectivity checks, not a complete "
        "security audit or vulnerability assessment."
    )


def main():
    client = st.session_state.get("supabase_client")
    user_id = st.session_state.get("user_id")

    if not client or not user_id:
        login()
        return

    page = st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Wi-Fi Security", "Network Inventory", "About"]
    )

    if page == "Dashboard":
        show_dashboard(client, user_id)

    elif page == "Wi-Fi Security":
        st.title("Wi-Fi Security")
        st.warning(
            "Cloud dashboard cannot access your local Wi-Fi adapter."
        )
        st.info(
            "Use the local AURUMFX PRO application for Wi-Fi information."
        )

    elif page == "Network Inventory":
        st.title("Network Inventory")
        st.warning(
            "Cloud dashboard does not collect your laptop's "
            "local IP, MAC address or network interfaces."
        )

    elif page == "About":
        st.title("About AURUMFX PRO")
        st.write(
            "A network security learning and monitoring project."
        )
        st.write("Local monitoring: Windows / Kali Linux WSL2")
        st.write("Cloud database: Supabase")
        st.write("Cloud interface: Streamlit")
        st.caption(
            "For educational use and authorized monitoring only."
        )


if __name__ == "__main__":
    main()
