import os
from pathlib import Path

from dotenv import load_dotenv
from openhands.sdk import LLM, Agent, Conversation, Tool
from openhands.tools.file_editor import FileEditorTool
from openhands.tools.terminal import TerminalTool

load_dotenv()

WORKSPACE = Path(r"C:\Users\disha.shetty\Desktop\OpenHands - Research Prototype")

model = os.environ["LLM_MODEL"]
use_ollama = model.startswith("ollama/")

llm = LLM(
    model=model,
    api_key=os.environ["LLM_API_KEY"],
    base_url=os.environ.get("LLM_BASE_URL") or None,
    native_tool_calling=not use_ollama,
)

agent = Agent(
    llm=llm,
    tools=[
        Tool(name=TerminalTool.name),
        Tool(name=FileEditorTool.name),
    ],
)

if __name__ == "__main__":
    conversation = Conversation(agent=agent, workspace=str(WORKSPACE))
    conversation.send_message(
        "There is an `instructions` folder in the workspace. "
        "Use your tools to list and read every file in that folder. "
        "Follow those instructions exactly to complete the task."
    )
    conversation.run()
    print("Done !!!")
