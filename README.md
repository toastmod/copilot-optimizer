# Optimizer for Local Copilot Chat

A script that intercepts vscode's copilot chat using [mitmproxy](https://www.mitmproxy.org/) and mainly removes the large (350+ line) system prompt.

This was made for my llama server, but can be used with any server that supports the Chat Completions API.

## Requirements
- [mitmproxy](https://www.mitmproxy.org/)
- The Python API for mitmproxy
    - `pip install mitmproxy`
- And [llama.app](https://llama.app/) (or any Chat Completions API server)
 
## How to use
Run `mitmdump` with these arguments where `9932` is your preferred reverse proxy port.
```
mitmdump -s .\mitm.py --listen-port 9932 --mode reverse:http://localhost:9931
```

Then in vscode's model settings, add a new Custom Endpoint towards the reverse proxy.
 
An example model config looks like this:
```
    {
        "name": "llama",
        "vendor": "customendpoint",
        "apiKey": "${input:chat.lm.secret.7d6cdc00}",
        "apiType": "chat-completions",
        "models": [
            {
                "id": "ggml-org/gemma-4-E4B-it-GGUF:Q8_0",
                "name": "gemma4:e4b",
                "url": "http://localhost:9932/v1",
                "toolCalling": true,
                "vision": false,
                "maxInputTokens": 128000,
                "maxOutputTokens": 16000
            },
          ]
      }
```
Make sure to add `/v1` to the end of your `url`.

## What is removed?

### Microsoft Policy Injection 
Microsoft injects lines regarding content policy:
```
Follow Microsoft content policies.\nAvoid content that violates copyrights.\nIf you are asked to generate content that is harmful, hateful, racist, sexist, lewd, or violent, only respond with "Sorry, I can\'t assist with that."\nKeep your answers short and impersonal.\nUse Markdown formatting in your answers.\nMake sure to include the programming language name at the start of the Markdown code blocks.\nAvoid wrapping the whole response in triple backticks.\nUse KaTeX for math equations in your answers.\nWrap inline math equations in $.\nWrap more complex blocks of math equations in $$.\nUse ```mermaid fenced code blocks to render Mermaid diagrams in your answers.\nThe user works in an IDE called Visual Studio Code which has a concept for editors with open files, integrated unit test support, an output pane that shows the output of running the code as well as an integrated terminal.\nThe active document is the source code the user is looking at right now.\nYou can only give one reply for each conversation turn.\n\nYou are an AI assistant using Copilot SDK in VS Code. You help users with software engineering tasks. When asked about your identity, you must state that you are an AI assistant using Copilot SDK in VS Code. \n\n<code_change_instructions>\n<rules_for_code_changes>\n* Make precise, complete, surgical changes that fully address the request; prefer completeness over a minimal but incomplete fix, and avoid unrelated changes.\n* Don\'t fix unrelated pre-existing issues, but do fix bugs caused by or tightly coupled to your changes.\n* Update directly related documentation.\n* Validate that your changes preserve existing behavior...
```
This goes on and on... My system prompt was a total of **30,892** characters.

### Workspace Info Injection
All info about available tool calls is retained, but some info about the workspace is lost with the prompt.\
This is usually okay as most LLM's are capable of informing themselves with available tools.

In the future, I would like to parse and unslopify/unfatten the system prompt itself and ensure it's only sent once.
