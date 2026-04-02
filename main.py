import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from utils import *

#config
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
llm="gemini-2.5-flash"
client = genai.Client(api_key=api_key)

#set up input parser
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")



def main():
    #if 1:
    #    print("get_files_info")
    #    print("get_file_content")
    #    exit(0)
    if api_key==None:
        raise RuntimeError("Ope... Gemini API Key Not Found")  

    
    #get user  input   
    args = parser.parse_args()
    verboseinput=args.verbose
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    if verboseinput:
        print(f"User prompt: {args.user_prompt}\n")
    #get model response

    for iter in range(5): #allow up to 5 rounds of function calls
        response=get_response_obj(messages,client,llm)
        if response.candidates!=[]:
            for resp in response.candidates:
                if resp.content:
                    messages.append(resp.content)
                 
    
        if verboseinput:
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)
        if response.function_calls:
            function_responses = []
            for func in response.function_calls:
                function_call_result = call_function(func, verboseinput)
                
                if not function_call_result.parts:
                    raise Exception("Error: Function call did not return parts")

                if function_call_result.parts[0].function_response is None:
                    raise Exception("Error: Function call did not return a function response")

                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Error: Function call did not return a response")

                function_responses.append(function_call_result.parts[0])
                
                if verboseinput:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=function_responses))    
        else:
            if response.text:
                print(response.text)
                return 
    
    
    print("Maximum number of function call iterations reached. Ending conversation.")
    sys.exit(1)

    #output token usage and model output to user
    #if verboseinput:
    #    print(verbose_report(args.user_prompt,response))
    # print("Prompt tokens: "+str(prompttokens))
    # print("Response tokens: "+str(responsetokens))

    

if __name__ == "__main__":
    main()
