import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import sys
def main():
    

    #Parcer
    contents = argparse.ArgumentParser(description = "Greeting Helper")
    contents.add_argument("user_prompt", type = str, help = "User prompt")
    contents.add_argument("--verbose", action ="store_true", help = "Enable verbose output")
    args = contents.parse_args()
    

    #print("Hello from ai-agent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Environment variable api_key not found")
    client = genai.Client(api_key=api_key)
   

    
    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text = args.user_prompt)])
    ]

    for _ in range(20):

        response = client.models.generate_content(
            #model='gemini-2.0-flash',
            model='gemini-2.5-flash',
            contents = messages,
            config = types.GenerateContentConfig(tools =[available_functions], system_instruction=system_prompt,
            temperature = 0) #for more deterministic output, use if AI repsonses are inconsistent
            )
        if response.usage_metadata is None:
            raise RuntimeError("likely failed API request")
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if not response.function_calls:
            print("Final response")
            print(response.text)
            break
        
       # if response.function_calls is not None: #run each requested func and collect results
        function_responses: list[types.Part] = []
        for f in response.function_calls:
            function_call_result = call_function(f, args.verbose)
            if not function_call_result.parts:
                raise Exception("Parts list is empty!")
            if function_call_result.parts[0].function_response is None:
                raise Exception("Exception response is missing!")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Inner response data is missing!")
            if args.verbose == True:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])
        messages.append(types.Content(role="user", parts=function_responses))

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    else: 
        print("Max iterations (20) reached without a final response.")
        sys.exit(1)
            
            
   

if __name__ == "__main__":
    main()
