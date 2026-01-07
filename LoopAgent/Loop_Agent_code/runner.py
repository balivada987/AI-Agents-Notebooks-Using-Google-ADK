from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService  # Or FileSessionService for persistence
from google.genai.types import Content, Part
from .agent import root_agent  # Import your root agent from agent.py

session_service = InMemorySessionService()
runner = Runner(
    agent=root_agent
    session_service=session_service,
    app_name="Loop_Agent_code"  # Required
)

# Create/run session
session_id = "default-session"  # Or generate dynamically
user_id = "user-123"

# Run with user input
user_input = "Generate the initial LinkedIn post"  # Your prompt
response = runner.run(
    session_id=session_id,
    user_id=user_id,
    input=Content(role="user", parts=[Part(text=user_input)])
   # ,agent=root_agent  # Pass root agent (handles subagents automatically)
)

# Access state (e.g., your initial_post_generator output)
post = runner.session_service.get_session(session_id).state.get("current_post")
print("Generated Post:", post)
