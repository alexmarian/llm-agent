import argparse
from ollama import chat

MODEL = "gemma3:12b"
USER = "user"
ASSISTANT = "assistant"


class Message:
    def __init__(self, role: str, content: str):
        self.role = role
        self.content = content


def main():
    parser = argparse.ArgumentParser(description="LLM Agent Cli")
    parser.add_argument("prompt", nargs='?', default=None, help="Prompt to send to the LLM")
    parser.add_argument("--verbose",  action="store_true" , help="should use verbose logging")
    args = parser.parse_args()
    if not args.prompt:
        print("No prompt provided")
        exit(1)
    response = chat(MODEL, [{"role": USER, "content": args.prompt}])
    print(response.message.content)
    if args.verbose:
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.prompt_eval_count}")
        print(f"Response tokens: {response.eval_count}")


if __name__ == "__main__":
    main()
