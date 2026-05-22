import streamlit as st
from evaluator import get_llm_response, evaluate

st.set_page_config(page_title="LLM Response Evaluator")

st.title("🧪 LLM Response Evaluator")
st.write("Test AI responses using a simple QA rubric system (like RLHF evaluation).")

prompt = st.text_area("Enter a prompt", height=150)

if st.button("Run Evaluation"):

    if not prompt.strip():
        st.warning("Please enter a prompt.")
        st.stop()

    with st.spinner("Generating response..."):
        response = get_llm_response(prompt)

    with st.spinner("Evaluating response..."):
        result = evaluate(prompt, response)

    st.subheader("🧠 Model Response")
    st.write(response)

    st.subheader("📊 Evaluation Result")
    st.json(result)

    if result["verdict"] == "PASS":
        st.success("PASS ✅")
    else:
        st.error("FAIL ❌")