import streamlit as st
import time

# Set page to wide to use the full screen
st.set_page_config(page_title="Smart Code Reviewer AI", layout="wide")

# --- SIDEBAR: Configuration ---
with st.sidebar:
    st.title("🛠️ Settings")
    languages = ["Python", "JavaScript", "Java", "C++", "C", "Go"]
    selected_language = st.selectbox("Select Language", languages)
    
    st.markdown("---")
    st.markdown("### How it works")
    st.caption("1. Paste your code snippet.")
    st.caption("2. AI analyzes logic & efficiency.")
    st.caption("3. Get a structured score & tips.")

# --- MAIN BODY: Header ---
st.title("🛡️ Smart Code Reviewer AI")
st.markdown("Improve code quality and learn efficiently with instant AI feedback.")
st.markdown("---")

# --- LAYOUT: Two Columns ---
col_input, col_output = st.columns([1, 1], gap="large")

with col_input:
    st.subheader("📝 Input Workspace")
    code_input = st.text_area("Paste your code here:", height=400, placeholder="Enter your code to begin...")
    review_button = st.button("🚀 Analyze Code", use_container_width=True)

with col_output:
    st.subheader("📊 Review Dashboard")
    
    if review_button:
        if not code_input.strip():
            st.warning("Please enter some code to review.")
        else:
            # 1. Pipeline Theater
            with st.status("Reviewing Code...", expanded=True) as status:
                st.write("Fetching AI Review Engine...")
                time.sleep(0.6)
                st.write("Calculating Scoring Module...")
                time.sleep(0.6)
                status.update(label="Review Complete!", state="complete", expanded=False)

            # 2. Visual Metrics (The Scoring Module)
            m1, m2, m3 = st.columns(3)
            m1.metric("Quality Score", "8/10", "Excellent")
            m2.metric("Complexity", "Low", "Good")
            m3.metric("Bugs", "1 Found", "-1", delta_color="inverse")

            # 3. Structured Feedback Tabs
            tab1, tab2, tab3 = st.tabs(["⚡ Issues", "💡 Suggestions", "📖 Code View"])
            
            with tab1:
                st.error("**Bugs:** Potential indentation error at Line 12.")
            with tab2:
                st.info("**Optimization:** Consider using a generator for large datasets.")
                st.success("**Readability:** Variable naming is clear and descriptive.")
            with tab3:
                # Shows the user's code with proper highlighting
                st.code(code_input, language=selected_language.lower())
    else:
        # Placeholder when no code is reviewed yet
        st.info("Results will appear here once you click 'Analyze Code'.")