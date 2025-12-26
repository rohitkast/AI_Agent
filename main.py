from functions.call_function import call_function
import sys
import os
from dotenv import load_dotenv
import argparse

load_dotenv()

api_key = os.environ.get('GEMINI_API_KEY')

if not api_key:
	raise RuntimeError('API key needed for this program to run')

parser = argparse.ArgumentParser(prog="AI Chatbot", description='This is the AI Agent') #description is shown before help
parser.add_argument('user_prompt', type=str, help='Provide a User Prompt')
# -- or - means optional. we can access verbose as args.verbose. it will be true if written
parser.add_argument('--verbose', action='store_true', help="To print a verbose output.")
args = parser.parse_args()

from google import genai
from prompts import system_prompt
# from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

client = genai.Client(api_key=api_key)

# list of messages for context its in the parts keyword
messages = [genai.types.Content(role="user", parts=[genai.types.Part(text=args.user_prompt)])]

available_functions = genai.types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file],
)

try:
	for _ in range(20):
		response = client.models.generate_content(
			model='gemini-2.5-flash',
			contents=messages,
			config=genai.types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt),
		)

		if not response.usage_metadata:
			raise RuntimeError('Some issue with the response. Try again later')
		# if user asked a verbose print
		if args.verbose:
			print(f"User prompt: {args.user_prompt}")
			print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
			print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
		
		if response.function_calls:
			responses=[]
			# adding each response candidate to the messages for next call referencel
			for candidate in response.candidates:
				messages.append(candidate.content)
		

			for function_call_part in response.function_calls:
				# the call function is a genai tool that returns what happened after calling the function
				function_call_result = call_function(function_call=function_call_part)
				
				if not function_call_result.parts[0].function_response.response:
					raise Exception('Response error, try again later.')
				# we then append the response of each function called
				responses.append(function_call_result.parts[0])	
				if args.verbose:
					print(f"-> {function_call_result.parts[0].function_response.response}")
			# converting all function responses into a conversation that the LLM can refer to  
			for response in responses:
				messages.append(genai.types.Content(role="user", parts=[genai.types.Part(text=str(response))]))
		else:
			if response.text:
				print(f"Final response:\n{response.text}")
				break
			
except Exception as e:	
	print(f"The execution stopped{e}")
		
else:
	print(response.text)
