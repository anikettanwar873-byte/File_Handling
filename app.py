import streamlit as st
from pathlib import Path
from datetime import datetime

# ---------------------------------------------------------------- config
st.set_page_config(page_title="File Manager", page_icon="📁", layout="wide")

BASE_DIR = Path("my_files")  # all files live here (keeps things safe & tidy)
BASE_DIR.mkdir(exist_ok=True)

# ---------------------------------------------------------------- styling
st.markdown(
    """
    <style>
    .block-container {padding-top: 2rem; max-width: 1100px;}
    .hero {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 55%, #f093fb 100%);
        padding: 2.2rem 2.5rem; border-radius: 20px; color: white;
        box-shadow: 0 12px 30px rgba(118, 75, 162, .35); margin-bottom: 1.5rem;
    }
    .hero h1 {margin: 0; font-size: 2.3rem; color: white;}
    .hero p {margin: .4rem 0 0; opacity: .9; font-size: 1.05rem;}
    .card {
        background: rgba(128, 128, 128, .08); border: 1px solid rgba(128, 128, 128, .2);
        border-radius: 16px; padding: 1.2rem 1.4rem; text-align: center;
        transition: transform .2s ease, box-shadow .2s ease;
    }
    .card:hover {transform: translateY(-4px); box-shadow: 0 8px 20px rgba(0,0,0,.15);}
    .card .num {font-size: 2rem; font-weight: 700; color: #764ba2;}
    .card .lbl {font-size: .85rem; opacity: .75; text-transform: uppercase; letter-spacing: .08em;}
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #667eea, #764ba2); color: white; border: none;
        border-radius: 10px; padding: .55rem 1.4rem; font-weight: 600;
    }
    div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
        filter: brightness(1.1); color: white;
    }
    .footer {text-align: center; opacity: .6; margin-top: 3rem; font-size: .85rem;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------- helpers
def safe_path(name: str):
    """Return a path inside BASE_DIR (strips any folder tricks like ../)."""
    clean = Path(name.strip()).name
    return BASE_DIR / clean if clean else None


def list_files():
    return sorted(p for p in BASE_DIR.iterdir() if p.is_file())


def human_size(n: int) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if n < 1024:
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def flash(kind: str, msg: str):
    st.session_state["flash"] = (kind, msg)


def show_flash():
    if "flash" in st.session_state:
        kind, msg = st.session_state.pop("flash")
        getattr(st, kind)(msg)


def hero(title: str, subtitle: str):
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)


# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.markdown("## 📁 File Manager")
    page = st.radio(
        "Navigate",
        ["🏠 Dashboard", "➕ Create", "📖 Read", "✏️ Update", "🗑️ Delete"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption(f"Working folder: `{BASE_DIR}/`")
    st.caption(f"{len(list_files())} file(s) stored")

files = list_files()
file_names = [f.name for f in files]


# ---------------------------------------------------------------- pages
if page == "🏠 Dashboard":
    hero("File Handling Dashboard", "Create, read, update and delete files — all from a clean web interface.")
    show_flash()

    total_size = sum(f.stat().st_size for f in files)
    latest = max(files, key=lambda f: f.stat().st_mtime) if files else None

    c1, c2, c3 = st.columns(3)
    c1.markdown(f'<div class="card"><div class="num">{len(files)}</div><div class="lbl">Total files</div></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="card"><div class="num">{human_size(total_size)}</div><div class="lbl">Total size</div></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="card"><div class="num">{latest.name if latest else "—"}</div><div class="lbl">Last modified</div></div>', unsafe_allow_html=True)

    st.markdown("### 🗂️ Your files")
    if files:
        st.dataframe(
            [
                {
                    "Name": f.name,
                    "Size": human_size(f.stat().st_size),
                    "Modified": datetime.fromtimestamp(f.stat().st_mtime).strftime("%d %b %Y, %H:%M"),
                }
                for f in files
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No files yet. Head to **➕ Create** to make your first one!")

elif page == "➕ Create":
    hero("Create a File", "Give it a name, write some content, done.")
    show_flash()

    with st.form("create_form", clear_on_submit=True):
        name = st.text_input("File name", placeholder="notes.txt")
        data = st.text_area("Content", height=220, placeholder="Write something awesome...")
        submitted = st.form_submit_button("✨ Create File")

    if submitted:
        path = safe_path(name)
        if path is None:
            st.warning("Please enter a file name.")
        elif path.exists():
            st.error(f"A file named **{path.name}** already exists.")
        else:
            try:
                path.write_text(data, encoding="utf-8")
                st.success(f"File **{path.name}** created successfully!")
                st.balloons()
            except Exception as err:
                st.error(f"An error occurred: {err}")

elif page == "📖 Read":
    hero("Read a File", "Pick a file to view its content or download it.")
    if not files:
        st.info("No files to read yet.")
    else:
        choice = st.selectbox("Select a file", file_names)
        path = BASE_DIR / choice
        try:
            content = path.read_text(encoding="utf-8")
            st.markdown(f"**{choice}** · {human_size(path.stat().st_size)} · {len(content.splitlines())} line(s)")
            st.code(content if content else "(empty file)", language=None)
            st.download_button("⬇️ Download", content, file_name=choice)
        except Exception as err:
            st.error(f"An error occurred: {err}")

elif page == "✏️ Update":
    hero("Update a File", "Rename it, append new content, or overwrite everything.")
    show_flash()
    if not files:
        st.info("No files to update yet.")
    else:
        choice = st.selectbox("Select a file", file_names)
        path = BASE_DIR / choice
        tab1, tab2, tab3 = st.tabs(["🏷️ Rename", "➕ Append", "♻️ Overwrite"])

        with tab1:
            new_name = st.text_input("New file name", value=choice, key="rename_input")
            if st.button("Rename file"):
                new_path = safe_path(new_name)
                if new_path is None:
                    st.warning("Please enter a new name.")
                elif new_path.exists():
                    st.error("A file with that name already exists!")
                else:
                    path.rename(new_path)
                    flash("success", f"Renamed to **{new_path.name}** successfully!")
                    st.rerun()

        with tab2:
            extra = st.text_area("Content to append", key="append_input", height=150)
            if st.button("Append content"):
                with open(path, "a", encoding="utf-8") as f:
                    f.write("\n" + extra)
                st.success("Content appended successfully!")

        with tab3:
            current = path.read_text(encoding="utf-8")
            new_content = st.text_area("New content", value=current, key=f"overwrite_{choice}", height=200)
            if st.button("Overwrite file"):
                path.write_text(new_content, encoding="utf-8")
                st.success("File overwritten successfully!")

elif page == "🗑️ Delete":
    hero("Delete a File", "Careful — this can't be undone.")
    show_flash()
    if not files:
        st.info("No files to delete.")
    else:
        choice = st.selectbox("Select a file", file_names)
        confirm = st.checkbox(f"Yes, I want to permanently delete **{choice}**")
        if st.button("🗑️ Delete file", disabled=not confirm):
            try:
                (BASE_DIR / choice).unlink()
                flash("success", f"**{choice}** deleted successfully!")
                st.rerun()
            except Exception as err:
                st.error(f"An error occurred: {err}")

st.markdown('<div class="footer">Built with Python & Streamlit 🐍</div>', unsafe_allow_html=True)