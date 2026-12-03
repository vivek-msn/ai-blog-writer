import streamlit as st

from blog_writer import generate_blog_content
from prompts import create_blog_prompt
from save_blog import save_blog_to_file

# Page configuration
st.set_page_config(
    page_title="AI Blog Writer",
    page_icon="✍️",
    layout="wide"
)

# Application title
st.title("✍️ AI Blog Writer")
st.write(
    "Generate high-quality blog articles using Google Gemini AI."
)


# User input form
with st.form("blog_generation_form"):

    st.subheader("Blog Details")

    topic = st.text_input(
        "Blog Topic",
        placeholder="Enter your blog topic..."
    )

    keywords = st.text_input(
        "Target Keywords",
        placeholder="AI, Machine Learning, Automation"
    )

    tone = st.selectbox(
        "Writing Tone",
        [
            "Professional",
            "Casual",
            "Technical",
            "Informative",
            "Creative"
        ]
    )

    word_count = st.slider(
        "Desired Word Count",
        min_value=100,
        max_value=3000,
        value=800,
        step=100
    )

    generate_button = st.form_submit_button(
        "Generate Blog",
        use_container_width=True
    )


# Generate blog after form submission
if generate_button:

    if not topic.strip():
        st.error("Please enter a blog topic.")

    else:

        try:
            # Create dynamic prompt
            prompt = create_blog_prompt(
                topic=topic,
                keywords=keywords,
                tone=tone,
                word_count=word_count
            )

            # Generate blog using Gemini
            with st.spinner("Generating your blog..."):

                blog = generate_blog_content(prompt)

            # Save generated blog
            file_path = save_blog_to_file(topic, blog)

            # Store results in session state
            st.session_state["generated_blog"] = blog
            st.session_state["blog_topic"] = topic
            st.session_state["file_path"] = file_path

            st.success("Blog generated successfully!")

        except ValueError as error:
            st.error(f"Input Error: {error}")

        except RuntimeError as error:
            st.error(f"AI Generation Error: {error}")

        except Exception:
            st.error("Unexpected error occurred. Please try again.")


# Display generated blog
if "generated_blog" in st.session_state:

    st.divider()

    st.subheader(
        f"Generated Blog: {st.session_state['blog_topic']}"
    )

    st.markdown(st.session_state["generated_blog"])

    # Download generated blog
    st.download_button(
        label="Download Blog (.md)",
        data=st.session_state["generated_blog"],
        file_name="generated_blog.md",
        mime="text/markdown",
        use_container_width=True
    )

    st.caption(
        f"Saved locally at: {st.session_state['file_path']}"
    )

