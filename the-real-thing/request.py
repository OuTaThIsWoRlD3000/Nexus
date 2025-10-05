request = "onboard the new client"
import requests
import json

# Your OpenRouter API key - GET THIS FROM https://openrouter.ai/
OPENROUTER_API_KEY = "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" 

# The prompt you want to send
#  = f"""
# You are an expert n8n workflow engineer. Your task is to convert a user's command into a ready-to-execute Python script that uses the n8n API.

# # INSTRUCTIONS
# 1. You will be given a user's command.
# 2. You MUST output ONLY a valid json script that uses the `requests` library.
# 3. The script will use the n8n API to create and execute a workflow that fulfills the command.
# 4. The workflow must include a Webhook node as a trigger and at least two action nodes (e.g., Google Sheets, Gmail).
# 5. The final script must print the response from the n8n API.

# # USER'S COMMAND:
# {}

# # OUTPUT FORMAT
# Your entire response must be a json code block. Do not include any other text or explanations.
# """
user_prompt = f"""{request}
break this action down into simple steps (including every detail) that a computer or the personwith the computer has to do in order to achieve what ever it wants. 
"""

response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {OPENROUTER_API_KEY}", # Use your key here
        # Below headers are optional:
        "HTTP-Referer": "", # Your project URL
        "X-Title": "Nexus", # Your project name
    },
    data=json.dumps({
        "model": "deepseek/deepseek-chat-v3.1:free", # Choose any model from OpenRouter's list
        "messages": [
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    })
)

# Check if the request was successful and print the response
if response.status_code == 200:
    data = response.json()
    # Extract the AI's reply from the JSON response
    ai_response = data['choices'][0]['message']['content']
    refined_prompt = f"ok so how do i do this exact thing with an n8n workflow definr it for me. if u want a reminder:, {ai_response}"
    response_1 = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}", # Use your key here
            # Below headers are optional:
            "HTTP-Referer": "", # Your project URL
            "X-Title": "Nexus", # Your project name
        },
        data=json.dumps({
            "model": "deepseek/deepseek-chat-v3.1:free", # Choose any model from OpenRouter's list
            "messages": [
                {
                    "role": "user",
                    "content": refined_prompt
                }
            ]
        })
    )
    data_1 =response_1.json()
    refined_response = data_1['choices'][0]['message']['content']
    

    print(refined_response)
else:
    print("Error:", response.status_code)
    print(response.text) # This will show the error details