import sys
from crewai import Agent, Task, Crew, Process, CrewBase, agent, crew, task
from tools.social_poster import MultiChannelPosterTool

@CrewBase
class LexiguardAiCrew():
    """LexiguardAi crew for Corporate Document Parsing and Multi-Channel PR Distribution"""
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def legal_compliance_officer(self) -> Agent:
        return Agent(
            config=self.agents_config['legal_compliance_officer'],
            verbose=True
        )

    @agent
    def corporate_communications_director(self) -> Agent:
        return Agent(
            config=self.agents_config['corporate_communications_director'],
            verbose=True
        )

    @agent
    def social_media_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['social_media_engineer'],
            tools=[MultiChannelPosterTool()],
            verbose=True
        )

    @task
    def document_analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config['document_analysis_task'],
        )

    @task
    def pr_campaign_generation_task(self) -> Task:
        return Task(
            config=self.tasks_config['pr_campaign_generation_task'],
        )

    @task
    def synchronized_distribution_task(self) -> Task:
        return Task(
            config=self.tasks_config['synchronized_distribution_task'],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )

def run():
    """
    Kickstart the automation.
    """
    inputs = {
        'document_path': '/workspace/document.txt'
    }
    LexiguardAiCrew().crew().kickoff(inputs=inputs)

if __name__ == "__main__":
    run()