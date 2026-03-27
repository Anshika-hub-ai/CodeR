import streamlit as st
st.set_page_config(page_title="Smart Code Reviewer AI", layout="centered")
st.title("Smart Code Reviewer AI")
st.caption("Get instant feedback on your code with our AI-powered code reviewer. Simply paste your code below and receive suggestions for improvement, best practices, and potential issues.")
st.markdown("---")

st.subheader("Input Your Code")
code_input = st.text_area("Paste your code here:", height=300)
languages = ["Python", "JavaScript", "Java", "C++", "C", "R", "Go", "PHP", "Swift", "Kotlin"]
selected_language = st.selectbox("Select the programming language:", languages)

st.markdown("---")

review_button = st.button("Review Code")
st.markdown("---")

if review_button:
    if code_input.strip() == "":
        st.warning("Please enter some code to review.")
    else:
        st.subheader("AI Code Review Feedback:")

        #Placeholder

        st.error("⚠️ Bugs:\n- Possible syntax/indentation issue")
        st.info("💡 Suggestions:\n- Improve variable naming\n- Add comments for clarity")
        st.success("🚀 Optimization:\n- Reduce unnecessary loops")
        st.write("📖 Readability:\n- Code structure is decent but can be cleaner")
        st.success("✅ Final Score: **8/10**")
