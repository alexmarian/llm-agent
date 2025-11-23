import argparse
from ollama import generate
MODEL="gemma3:12b"

def main():
    parser = argparse.ArgumentParser(description = "LLM Agent Cli")
    parser.add_argument("prompt", nargs='?', default=None,help="Prompt to send to the LLM")
    args = parser.parse_args()
    prompt="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    if not args.prompt:
        print("No prompt provided")
        exit(1)
    response = generate(MODEL, args.prompt)
    print(response.response)
    print(f"Prompt tokens: {response.prompt_eval_count}")
    print(f"Response tokens: {response.eval_count}")


if __name__ == "__main__":
    main()
