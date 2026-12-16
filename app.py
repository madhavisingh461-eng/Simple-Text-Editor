

import streamlit as st

# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Simple Text Editor",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
    }

    h1 {
        color: #172B4D;
        font-weight: 700;
    }

    .subtitle {
        color: #64748B;
        font-size: 16px;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }

    .stButton button {
        border-radius: 8px;
        font-weight: 600;
    }

    .footer {
        text-align: center;
        color: #64748B;
        padding: 20px;
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "doc_content" not in st.session_state:
    st.session_state.doc_content = ""

if "revision" not in st.session_state:
    st.session_state.revision = 0

if "loaded_signature" not in st.session_state:
    st.session_state.loaded_signature = None

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("📝 Text Editor")
    st.caption("Your personal writing workspace")

    st.divider()

    st.subheader("📁 File Manager")

    if st.button("➕ New Document", use_container_width=True):
        st.session_state.doc_content = ""
        st.session_state.revision += 1
        st.session_state.loaded_signature = None
        st.rerun()

    st.write("**Open Existing File**")

    uploaded_file = st.file_uploader(
        "Choose a text file",
        type=["txt"],
        key=f"uploader_{st.session_state.revision}"
    )

    if uploaded_file is not None:
        signature = (
            uploaded_file.name,
            uploaded_file.size
        )

        if signature != st.session_state.loaded_signature:
            try:
                st.session_state.doc_content = (
                    uploaded_file.getvalue().decode("utf-8-sig")
                )
                st.session_state.loaded_signature = signature
                st.session_state.revision += 1
                st.rerun()

            except UnicodeDecodeError:
                st.error("Unable to read this file. Please use UTF-8 text.")

    st.divider()

    st.subheader("⚙️ About")

    st.info(
        "A simple and professional text editor "
        "built using Python and Streamlit."
    )

    st.caption("Version 1.0")

# ---------------- MAIN DASHBOARD ----------------
st.title("📝 Simple Text Editor")

st.markdown(
    '<p class="subtitle">Create, edit and manage your documents in one place.</p>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- DOCUMENT SECTION ----------------
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("📄 Document Workspace")

with col2:
    filename = st.text_input(
        "File Name",
        value="my_document",
        key="filename"
    )

# ---------------- TEXT EDITOR ----------------
editor_key = f"editor_{st.session_state.revision}"

content = st.text_area(
    "Start writing your document here...",
    value=st.session_state.doc_content,
    height=380,
    key=editor_key,
    placeholder="Type your text here..."
)

# Update document content
st.session_state.doc_content = content

# ---------------- WORD COUNTER ----------------
words = len(content.split())
characters = len(content)
characters_without_spaces = len(content.replace(" ", "").replace("\n", ""))
lines = len(content.splitlines())

st.divider()

st.subheader("📊 Document Statistics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Words", words)
c2.metric("Characters", characters)
c3.metric("Without Spaces", characters_without_spaces)
c4.metric("Lines", lines)

# ---------------- SAVE AND DOWNLOAD ----------------
st.divider()

st.subheader("💾 Save Your Document")

col1, col2 = st.columns([1, 1])

safe_filename = filename.strip() or "my_document"

with col1:
    st.download_button(
        label="⬇️ Download Text File",
        data=content,
        file_name=f"{safe_filename}.txt",
        mime="text/plain",
        use_container_width=True
    )

with col2:
    if st.button(
        "🗑️ Clear Document",
        use_container_width=True
    ):
        st.session_state.doc_content = ""
        st.session_state.revision += 1
        st.session_state.loaded_signature = None
        st.rerun()

st.success("Your document is ready to edit and download!")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    Simple Text Editor | Built with Python & Streamlit
    <br>
    Write • Edit • Save • Download
</div>
""", unsafe_allow_html=True)
