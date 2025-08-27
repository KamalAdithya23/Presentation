import streamlit as st
import requests

st.title("📊 Auto PPT Generator")

text = st.text_area("Paste your text here")
guidance = st.text_input("Optional guidance (e.g. 'Investor pitch deck')")
api_key = st.text_input("Enter your LLM API key", type="password")

if st.button("Generate Presentation"):
    if text and api_key:
        data = {"text": text, "guidance": guidance, "api_key": api_key}
        try:
            res = requests.post("http://localhost:8000/generate", data=data)

            if res.status_code == 200:
                st.download_button("Download PPT", res.content, "generated.pptx")
            else:
                # Try JSON first, else show raw text
                try:
                    err_msg = res.json().get("detail", "Unknown error")
                except Exception:
                    err_msg = res.text
                st.error(f"Error generating PPT: {err_msg}")

        except Exception as e:
            st.error(f"Request failed: {str(e)}")
    else:
        st.warning("Please fill in all required fields")
