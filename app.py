import streamlit as st
from pathlib import Path
from datetime import datetime
from text_utils import (
    to_upper, to_lower, strip_text, replace_text,
    count_substring, text_stats
)

st.set_page_config(page_title="Text Helper", page_icon="📝")

st.title("📝 Text Helper")

# --- 1. Upload & check ---
uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])

if uploaded_file:
    file_extension = Path(uploaded_file.name).suffix
    if file_extension != ".txt":
        st.error("Only .txt files are supported.")
        st.stop()

    text = uploaded_file.read().decode("utf-8")

    # --- 2. Mode selection ---
    mode = st.radio("Choose mode:", ["Read", "Append"])

    # --- 3. Preview ---
    st.subheader("Preview (first 20 lines)")
    preview_lines = text.splitlines()[:20]
    st.text("\n".join(preview_lines))

    stats = text_stats(text)
    st.write(f"**Lines:** {stats['lines']} | **Words:** {stats['words']} | **Characters:** {stats['characters']}")

    # --- 4. String tools ---
    st.subheader("String Tools")

    col1, col2, col3, col4, col5 = st.columns(5)

    if col1.button("UPPERCASE"):
        text = to_upper(text)
    if col2.button("lowercase"):
        text = to_lower(text)
    if col3.button("strip"):
        text = strip_text(text)
    if col4.button("replace"):
        old = st.text_input("Old text:")
        new = st.text_input("New text:")
        if st.button("Apply Replace"):
            text = replace_text(text, old, new)
    if col5.button("count"):
        sub = st.text_input("Substring to count:")
        if sub:
            count = count_substring(text, sub)
            st.info(f"'{sub}' appears {count} times.")

    # Show updated preview
    st.subheader("Updated Preview (first 20 lines)")
    st.text("\n".join(text.splitlines()[:20]))

    # --- 5. Save (only Append mode) ---
    if mode == "Append":
        st.subheader("Append & Save")
        extra = st.text_area("Extra text to append:")
        if st.button("Save File"):
            final_text = text + "\n" + extra
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            final_text += f"\n\nProcessed on: {timestamp}"

            st.download_button(
                label="Download Edited File",
                data=final_text,
                file_name="edited_text.txt",
                mime="text/plain"
            )
    else:
        st.info("Saving is disabled in Read mode.")
else:
    st.warning("Please upload a .txt file to begin.")
