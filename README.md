# Toy version of Claude Code
This is a project I built on (boot.dev)['boot.dev']. It is an AI agent inspired by Claude Code but not exactly like it.

> [!WARNING] 
> Be cautious before using the code and giving the LLM the access to your file system. It is not very secure. 

## What is happening in this code?
1. Functions folder
It has all the functions that would be available to the LLM to perform tasks on my machine. Currently, it can perform basic functions like:
- Find out what files are there in the folder
- Extract files content
- Write the file with the new code.

2. Calculator folder
Currently, this is the working directory where all the calculations are happening and where this is the directory we are passing to the call_function function.

3. main.py
This is where we initialize the Gemini API and give it the functions and conversation, prompts, etc. Everything it needs to perform the operations. 

## How am I giving the functions to the LLM?
The genai API from python gives us the ability to create a schema for each function with the function name, parameters it requires and describing what the function does so that it knows when to perform what functions.

## main.py
This is where the magic is happening. 
- After initializing the LLM, we are using the user input and injecting system prompt and sending to the LLM.
- We receive a response from it which contains what functions it needs to call or a final response text.
- If there is a function that needs to be called, we do not end the execution but performs the action and returns the response from call_function to the LLM as part of a conversation.
- Now, the LLM has the first user prompt and the result of the function called in the first loop. Then it performs one more API call and decides the next steps.

### Something analogue to this is happening- 
- User: "Please fix the bug in the calculator"
- Model: "I want to call get_files_info..."
- Tool: "Here's the result of get_files_info..."
- Model: "I want to call get_file_content..."
- Tool: "Here's the result of get_file_content..."
- Model: "I want to call run_python_file..."
- Tool: "Here's the result of run_python_file..."
- Model: "I want to call write_file..."
- Tool: "Here's the result of write_file..."
- Model: "I want to call run_python_file..."
- Tool: "Here's the result of run_python_file..."
- Model: "I fixed the bug and then ran the calculator to ensure it's working."