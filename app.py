
import streamlit as st

from src.pipelines.pipeline import run_research_pipeline


# ==================================
# PAGE CONFIGURATION
# ==================================

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==================================
# CUSTOM CSS
# ==================================

st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: bold;
    text-align: center;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 16px;
}

.result-heading {
    font-size: 23px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# ==================================
# HEADER
# ==================================

st.markdown(
    '<div class="main-title">🤖 AI Research Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Multi-Agent Research System powered by LangChain and Ollama</div>',
    unsafe_allow_html=True
)

st.divider()


# ==================================
# SIDEBAR
# ==================================

with st.sidebar:
    st.title("⚙️ About Project")

    st.write("""
    This application uses multiple AI agents
    to perform automated research.

    **Agents:**

    🔎 Search Agent

    📖 Reader Agent

    ✍️ Writer Agent

    🧐 Critic Agent
    """)

    st.divider()

    st.caption("Powered by LangChain + Ollama + Tavily")


# ==================================
# USER INPUT
# ==================================

st.subheader("🔍 Start Your Research")

topic = st.text_area(
    "Enter your research topic:",
    placeholder="Example: The impact of AI on the job market in 2026",
    height=100
)

start_button = st.button(
    "🚀 Start Research",
    type="primary",
    use_container_width=True
)


# ==================================
# RUN RESEARCH PIPELINE
# ==================================

if start_button:

    if not topic.strip():
        st.warning("Please enter a research topic first.")

    else:

        try:
            with st.spinner(
                "AI Agents are researching your topic. Please wait..."
            ):
                result = run_research_pipeline(topic.strip())

            st.success("Research completed successfully! 🎉")

            st.divider()

            # ==================================
            # SEARCH RESULTS
            # ==================================

            st.markdown(
                '<div class="result-heading">🔎 Search Results</div>',
                unsafe_allow_html=True
            )

            with st.expander("View Search Results", expanded=False):
                st.text(result.get("search_results", "No search results found."))


            # ==================================
            # SCRAPED CONTENT
            # ==================================

            st.markdown(
                '<div class="result-heading">📖 Scraped Content</div>',
                unsafe_allow_html=True
            )

            with st.expander("View Scraped Content", expanded=False):
                st.write(
                    result.get("scraped_content", "No scraped content found.")
                )


            # ==================================
            # FINAL REPORT
            # ==================================

            st.markdown(
                '<div class="result-heading">📄 Final Research Report</div>',
                unsafe_allow_html=True
            )

            report = result.get("report", "No report generated.")

            st.markdown(report if isinstance(report, str) else str(report))

            st.download_button(
                label="⬇️ Download Research Report",
                data=str(report),
                file_name="AI_Research_Report.txt",
                mime="text/plain",
                use_container_width=True
            )


            # ==================================
            # CRITIC FEEDBACK
            # ==================================

            st.markdown(
                '<div class="result-heading">🧐 Critic Feedback</div>',
                unsafe_allow_html=True
            )

            feedback = result.get("feedback", "No feedback generated.")

            with st.expander("View Critic Feedback", expanded=True):
                st.write(feedback)


        except Exception as e:

            st.error("Something went wrong while running the research pipeline.")

            st.exception(e)


# ==================================
# FOOTER
# ==================================

st.divider()

st.caption(
    "AI Research Assistant | Built with Python, Streamlit and LangChain"
)
