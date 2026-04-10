import os, argparse, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info
from sysprompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None: raise RuntimeError("api_key not found because the environment variable wasn't found")
client = genai.Client(api_key=api_key)

def main():
    # parsing arguments that user types into CLI such as the message to gemini and flags
    parser = argparse.ArgumentParser(description="Coding Agent")
    parser.add_argument("user_prompt", type=str, help="type sum shi")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # the agentic loop
    for i in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash-lite',
            contents=messages,
            config = types.GenerateContentConfig(system_instruction=system_prompt,
                                                tools = [available_functions])
            )
        # if there's no usage_metadata in the response from LLM, it means that we didn't connect to it in the first place
        if response.usage_metadata == None:
            raise RuntimeError("usage_metadata = None, meaning there was a problem with the API request")
        # tackling the --verbose flag
        if args.verbose and i == 0:
            print(f"\nUser prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}\n")
        # creating a history of conversation for the agent's next iteration
        for candidate in response.candidates:
            messages.append(candidate.content)
        # if agent used any functions - we print their names and arguments. If no functions were used - we only print text of the response
        function_results = []
        if response.function_calls is not None:
            for call in response.function_calls:
                function_call_result = call_function(call, args.verbose)
                if function_call_result.parts == []:
                    raise Exception("function_call_result.parts == [] in main.py")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("function_call_result.parts[0].unction_response is None in main.py")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("function_call_result.parts[0].function_response.response is None in main.py")
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response.get('result', '')}")
        else:
            print(response.text)
            return
        messages.append(types.Content(role="user", parts=function_results)) # adding history of function calls for the agent's next iteration
    print("The agnet has iterated 20 times but still didnt produce the result so we exit")
    sys.exit(1)

if __name__ == "__main__":
    main()