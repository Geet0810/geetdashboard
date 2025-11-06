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

    # Read text content
    text = uploaded_file.read().decode("utf-8")

    # --- 2. Mode selection ---
    mode = st.radio("Choose mode:", ["Read", "Append", "Write"])

    # --- 3. Preview ---
    st.subheader("📄 Preview (first 20 lines)")
    preview_lines = text.splitlines()[:20]
    st.text("\n".join(preview_lines))

    stats = text_stats(text)
    st.write(f"**Lines:** {stats['lines']} | **Words:** {stats['words']} | **Characters:** {stats['characters']}")

    # --- 4. String tools ---
    st.subheader("🧰 String Tools")

    col1, col2, col3, col4, col5 = st.columns(5)

    if col1.button("UPPERCASE"):
        text = to_upper(text)
    if col2.button("lowercase"):
        text = to_lower(text)
    if col3.button("strip"):
        text = strip_text(text)

    # ✅ Replace section (fixed)
    with col4:
        st.write("🔄 Replace text")
        old = st.text_input("Old text", key="old_text")
        new = st.text_input("New text", key="new_text")
        if st.button("Apply Replace"):
            if old:
                text = replace_text(text, old, new)
                st.success(f"Replaced all occurrences of '{old}' with '{new}'.")
            else:
                st.warning("Please enter text to replace.")

    # ✅ Count section
    with col5:
        st.write("🔍 Count substring")
        sub = st.text_input("Substring", key="count_sub")
        if st.button("Count"):
            if sub:
                count = count_substring(text, sub)
                st.info(f"'{sub}' appears {count} times.")
            else:
                st.warning("Please enter a substring to count.")

    # --- Updated preview ---
    st.subheader("🆕 Updated Preview (first 20 lines)")
    st.text("\n".join(text.splitlines()[:20]))

    # --- 5. Save options ---
    if mode == "Read":
        st.info("Saving is disabled in Read mode.")

    elif mode == "Append":
        st.subheader("➕ Append & Save")
        extra = st.text_area("Extra text to append:")
        if st.button("Save Appended File"):
            final_text = text + "\n" + extra
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            final_text += f"\n\nProcessed on: {timestamp}"
            st.download_button(
                label="📥 Download Appended File",
                data=final_text,
                file_name="edited_text.txt",
                mime="text/plain"
            )

    elif mode == "Write":
        st.subheader("✍️ Write Mode (Overwrite file)")
        new_content = st.text_area("Enter new content to overwrite existing file:", text, height=200)
        if st.button("Save New File"):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            final_text = new_content + f"\n\nProcessed on: {timestamp}"
            st.download_button(
                label="📥 Download New File",
                data=final_text,
                file_name="overwritten_text.txt",
                mime="text/plain"
            )

else:
    st.warning("Please upload a .txt file to begin.")
