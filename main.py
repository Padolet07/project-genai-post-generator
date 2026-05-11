import subprocess
import sys

import streamlit as st
from few_shot import FewShotPosts


def run_with_streamlit():
    from streamlit.runtime.scriptrunner import get_script_run_ctx

    if get_script_run_ctx(suppress_warning=True) is None:
        subprocess.run([sys.executable, "-m", "streamlit", "run", __file__])
        sys.exit()


@st.cache_resource
def load_few_shot_posts():
    return FewShotPosts()


def main():
    st.set_page_config(page_title="LinkedIn Post Generator", page_icon="in", layout="centered")
    st.title("LinkedIn Post Generator")
    st.caption("Create posts from your own few-shot examples.")

    fs = load_few_shot_posts()

    with st.form("post_generator_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            select_tag = st.selectbox("Topic", options=fs.get_tags())
        with col2:
            select_length = st.selectbox("Length", options=["Short", "Medium", "Long"], index=1)
        with col3:
            select_language = st.selectbox("Language", options=["English", "Hinglish"])

        submitted = st.form_submit_button("Generate Post", use_container_width=True)

    if submitted:
        try:
            from post_generator import generate_post

            with st.spinner("Writing your LinkedIn post..."):
                post = generate_post(select_length, select_language, select_tag)
        except Exception as error:
            st.error(f"Could not generate the post: {error}")
            return

        st.subheader("Generated Post")
        st.code(post, language="markdown")


if __name__ == '__main__':
    run_with_streamlit()
    main()
