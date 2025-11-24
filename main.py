import os
from dotenv import load_dotenv
from google import genai
import sys 
from google.genai import types
from prompts import system_prompt
from functions.call_function import call_function
from functions.call_function import available_functions

MAX_ITER = 20

def main():
    load_dotenv()
    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)
    
    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}\n")

   
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    
    for generation in range(0,MAX_ITER):
        try:
            result = generate_content(client, messages, verbose)

            if not result.function_calls and result.text and len(result.text) != 0:
                print(result.text)
                break
        except Exception as e:
            return f"Error: {e}"
        
def generate_content(client, messages, verbose):
    response = client.models.generate_content( 
        model="gemini-2.0-flash-001",
        contents=messages, 
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
    
    for candidate in response.candidates:
        messages.append(candidate.content)


    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)

    if not response.function_calls:
        return response
    
    for function_call_part in response.function_calls:
        if verbose:
            print(f" - Calling function: {function_call_part.name}")
        
        function_call_result = call_function(function_call_part)

        if not function_call_result.parts[0].function_response.response:
            raise SystemExit("Fatal termination")
        else:
            messages.append(types.Content(role="user", parts=[types.Part(text=function_call_result.parts[0].function_response.response["result"])]))
               
    return response        

if __name__ == "__main__":
    main()
