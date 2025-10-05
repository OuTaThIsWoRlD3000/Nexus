import streamlit as st
import ollama
from playwright.sync_api import sync_playwright
import ast

# 1. The Planner Function (The Brain)
# st.markdown(
#     """
#         <style>
#         [data-testid="stAppViewContainer"]{
#             background-color: #ADD8E6; /* Light blue background */
#         }
#         </style>
#     """,
#     unsafe_allow_html=True
# )
def plan_task(user_command):
    """Uses the local LLM to break down a user command into steps."""
    system_prompt = """You are a planning agent. Your job is to break down a user's command into clear, step-by-step instructions. 
    Return the steps as a simple Python list. Only return the list, nothing else.
    Example: 
    User: 'Onboard the new client'
    You: ['find_client_email', 'extract_client_name', 'create_google_drive_folder', 'send_welcome_email']
    """
    response = ollama.chat(
        model='qwen2:0.5b',  # Use your fast, optimized model
        messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_command}
        ]
    )
    plan_text = response['message']['content']
    try:
        steps = ast.literal_eval(plan_text)
        return steps
    except:
        return ["step_1", "step_2"]  # Default plan if parsing fails

# 2. Pre-Written Action Functions (The Hands)
def find_client_email():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://gmail.com")
        st.write("✓ Logging into Gmail...")
        # ... (Your actual login and search automation code goes here)
        browser.close()

def create_google_drive_folder():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://drive.google.com")
        st.write("✓ Creating folder in Google Drive...")
        # ... (Your actual folder creation code goes here)
        browser.close()

# Dictionary that maps step names to functions
action_registry = {
    'find_client_email': find_client_email,
    'create_google_drive_folder': create_google_drive_folder,
    # Add more actions here as you build them
}

def execute_plan(plan):
    """Executes a list of steps."""
    for step in plan:
        if step in action_registry:
            action_registry[step]()  # Run the function
        else:
            st.write(f"Unknown step: {step}")

# 3. The Main Streamlit App (The Interface)
st.set_page_config(page_title="Nexus Protocol", layout="centered")
st.title("Nexus Protocol 🤖")
st.write("**Your AI Agent**")

user_command = st.text_input("Enter your command:", placeholder="e.g., Onboard the new client")

if st.button("Execute") and user_command:
    with st.status("🧠 **Planning...**", expanded=True) as status:
        st.write("Thinking about how to accomplish this...")
        plan = plan_task(user_command)
        st.write(f"**Plan:** {plan}")
        status.update(label="✅ Plan Created!", state="complete")

    with st.status("⚡ **Executing...**", expanded=True) as status:
        execute_plan(plan)  # Execute the entire plan
        status.update(label="✅ Task Complete!", state="complete")
    st.balloons()