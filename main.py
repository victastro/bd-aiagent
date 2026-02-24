import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
DEFAULT_MODEL="gemini-2.5-flash"
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()



def get_model_response(client, messages, verbose=False):
    response = client.models.generate_content(
        model=DEFAULT_MODEL,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        ),
    )
    if response.usage_metadata == None:
        raise RuntimeError("No metadata response, API request failed?")
    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count
    usage_data = f"""Prompt tokens: {prompt_tokens}
Response tokens: {response_tokens}"""
    if args.verbose:
        print(usage_data)
    if response.candidates:
        for c in response.candidates:
            messages.append(c.content)
    if response.function_calls == None:
        return response, messages, True
    function_results = []
    for fc in response.function_calls:
        result = call_function(fc, args.verbose)
        if result.parts is None:
            raise Exception("No parts in result")
        fr = result.parts[0].function_response
        if fr is None:
            raise Exception("No function response")
        if fr.response is None:
            raise Exception("No response in function response")
        function_results.append(result.parts[0])
        if args.verbose:
            print(f"-> {fr.response}")
    if len(function_results) > 0:
        messages.append(types.Content(role="user", parts=function_results))
    return response, messages, False


def main():
    if api_key == None:
        raise RuntimeError("GEMINI_API_KEY env variable not set")
    client = genai.Client(api_key=api_key)
    user_prompt = args.user_prompt
    if args.verbose:
        print(f"User prompt: {user_prompt}")    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    for _ in range(20):    
        response, messages, done = get_model_response(client, messages, args.verbose)
        if done:
            if args.verbose:
                print("Final response:")
            print(response.text)
            exit(0)
    print("No response generated withing limit.")
    exit(1)

if __name__ == "__main__":
    main()
