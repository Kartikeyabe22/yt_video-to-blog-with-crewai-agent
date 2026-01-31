from crewai import Task
from agents import blog_researcher, blog_writer
from langchain_community.document_loaders import YoutubeLoader
from pytube import Search


def get_transcript(topic: str) -> str:
    # 1️⃣ Search YouTube
    search = Search(f"Krish Naik {topic}")
    if not search.results:
        return "No YouTube video found for this topic."

    video_url = search.results[0].watch_url

    # 2️⃣ Load transcript from video URL
    loader = YoutubeLoader.from_youtube_url(
        video_url,
        language="en"
    )
    docs = loader.load()

    if not docs:
        return "No transcript available for this video."

    return "\n".join(doc.page_content for doc in docs)


def build_tasks(topic: str):
    transcript = get_transcript(topic)

    research_task = Task(
        description=(
            f"You are given the following YouTube transcript:\n\n"
            f"{transcript}\n\n"
            f"Analyze it and write a 3-paragraph research summary about {topic}."
        ),
        expected_output="A clear 3-paragraph research summary",
        agent=blog_researcher
    )

    write_task = Task(
        description=(
            "Using the research summary above, write a well-structured blog post "
            "in markdown format."
        ),
        expected_output="A complete blog post in markdown",
        agent=blog_writer,
        output_file="new-blog-post.md"
    )

    return research_task, write_task
