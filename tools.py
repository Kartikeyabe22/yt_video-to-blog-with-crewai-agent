from crewai_tools.tools.base_tool import BaseTool
from langchain_community.document_loaders import YoutubeLoader


class YouTubeTranscriptTool(BaseTool):
    name: str = "YouTube Transcript Tool"
    description: str = "Fetch transcript text from a YouTube video related to a topic"

    def _run(self, topic: str) -> str:
        try:
            loader = YoutubeLoader.from_youtube_search(
                f"Krish Naik {topic}",
                language="en",
                max_results=1
            )
            docs = loader.load()

            if not docs:
                return "No transcript found for this topic."

            return "\n".join(doc.page_content for doc in docs)

        except Exception as e:
            return f"Failed to fetch transcript: {str(e)}"


youtube_transcript_tool = YouTubeTranscriptTool()
