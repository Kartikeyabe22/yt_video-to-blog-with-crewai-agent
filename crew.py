from crewai import Crew, Process
from agents import blog_researcher, blog_writer
from tasks import build_tasks
from dotenv import load_dotenv

load_dotenv()

topic = "Industry ready AI projects With Deployment"

research_task, write_task = build_tasks(topic)

crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, write_task],
    process=Process.sequential,
    memory=False,
    cache=False
)

result = crew.kickoff(inputs={"topic": topic})
print(result)
