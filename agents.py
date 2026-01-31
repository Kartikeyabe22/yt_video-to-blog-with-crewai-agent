from crewai import Agent, LLM

llm = LLM(
    model="groq/llama-3.1-8b-instant",
    temperature=0.7
)

blog_researcher = Agent(
    role="Blog Researcher",
    goal=(
        "Analyze the provided YouTube transcript and extract key insights "
        "about {topic} in a structured, easy-to-understand way."
    ),
    backstory=(
        "You are an experienced AI researcher who specializes in breaking down "
        "complex technical content from videos into clear, structured insights."
    ),
    verbose=False,
    memory=False,
    llm=llm
)

blog_writer = Agent(
    role="Blog Writer",
    goal=(
        "Write a clear, engaging blog post about {topic} using the research summary provided."
    ),
    backstory=(
        "You are a skilled technical writer who turns research notes into engaging, "
        "well-structured blog posts for a general audience."
    ),
    verbose=False,
    memory=False,
    llm=llm
)
