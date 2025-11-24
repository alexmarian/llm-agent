import argparse
from ollama import chat

from functions.get_files_info import (get_files_info_tool, get_files_info)
from functions.run_python_file import (run_python_file_tool, run_python_file)
from functions.write_file import (write_file_tool, write_file)
from functions.get_file_content import (get_file_content_tool, get_file_content)

MODEL = "gpt-oss:20b"
MAX_ITERATIONS=10


class Role:
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


available_functions = {
    'get_files_info': get_files_info,
    'get_file_content': get_file_content,
    'write_file': write_file,
    "run_python_file": run_python_file,
}

tools = [get_files_info_tool, get_file_content_tool, write_file_tool, run_python_file_tool]

SYSTEM_PROMPT = SYSTEM_PROMPT = """
You are a helpful coding assistant with access to tools.

## Available Tools:
1. get_files_info(directory) - List files in a directory
2. get_file_content(file_path) - Read a file
3. write_file(file_path, content) - Create/update a file
4. run_python_file(file_path, args) - Run a Python script

## CRITICAL RULES:
- When asked to RUN a file: Use run_python_file IMMEDIATELY. Do NOT check if it exists first.
- When asked to READ a file: Use get_file_content IMMEDIATELY.
- When asked to CREATE/WRITE a file: Use write_file IMMEDIATELY.
- When asked what files exist: Use get_files_info.
- NEVER use the same tool twice in a row.
- After using a tool, explain what happened based on the result.

## Examples:
"run tests.py" → run_python_file(file_path="tests.py")
"show me main.py" → get_file_content(file_path="main.py")
"create hello.py" → write_file(file_path="hello.py", content="...")
"list files" → get_files_info(directory=".")

Execute the user's request directly. Do not verify or check first.
"""


def call_function(function_call_part, verbose=False):
    if verbose:
        print(f" - Calling function: {function_call_part.name}({function_call_part.arguments})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    if function_call_part.name not in available_functions:
        return f"error: \"Unknown function: {function_call_part.name}\""
    else:
        func = available_functions[function_call_part.name]
        result = func(working_directory=".", **function_call_part.arguments)
        return result


def main():
    parser = argparse.ArgumentParser(description="LLM Agent Cli")
    parser.add_argument("prompt", nargs='?', default=None, help="Prompt to send to the LLM")
    parser.add_argument("--verbose", action="store_true", help="should use verbose logging")
    args = parser.parse_args()
    if not args.prompt:
        print("No prompt provided")
        exit(1)
    messages = []
    messages.append({"role": Role.SYSTEM, "content": SYSTEM_PROMPT})
    messages.append({"role": Role.USER, "content": args.prompt})
    response = chat(MODEL, messages,
                    tools=tools)
    print(response.message.content)
    iteration = 0
    while response.message.tool_calls and iteration < MAX_ITERATIONS:
        iteration += 1
        if args.verbose:
            print(f"\n--- Iteration {iteration} ---")

        messages.append({"role": Role.ASSISTANT, "content": response.message.content})
        for tool in response.message.tool_calls:
            call_response = call_function(tool.function, verbose=args.verbose)
            messages.append({"role": Role.TOOL, "content": call_response})
        # Get next response after tool execution
        response = chat(MODEL, messages, tools=tools)
        messages.append(response.message)

        if response.message.content:
            print(response.message.content)
    if iteration >= MAX_ITERATIONS:
        print(f"\n[Warning: Reached maximum iterations ({MAX_ITERATIONS})]")

    if args.verbose:
        print(f"\nUser prompt: {args.prompt}")
        print(f"Total iterations: {iteration}")


    else:
        # No tool calls, just print the initial response
        print(response.message.content)

        if args.verbose:
            print(f"\nUser prompt: {args.prompt}")
            print(f"Prompt tokens: {response.prompt_eval_count}")
            print(f"Response tokens: {response.eval_count}")
    if args.verbose:
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.prompt_eval_count}")
        print(f"Response tokens: {response.eval_count}")


if __name__ == "__main__":
    main()
