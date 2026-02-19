# Agentic Game-Builder AI

This project implements an agentic AI system that designs and generates small playable HTML/CSS/JavaScript games based on natural language inputs. The agent follows a structured workflow: requirements clarification, planning, and execution.

## Architecture

The agent is built in Python and consists of three main phases:

1. **Requirements Clarification**: Interactively asks targeted questions to clarify ambiguous game ideas, collecting details on genre, platform, controls, goals, difficulty, and art style.

2. **Planning**: Uses llama3.2 to generate a structured internal plan defining game mechanics, framework choice (Phaser or vanilla JS), file structure, core systems, and assets.

3. **Execution**: Leverages llama3.2 to generate complete game files (index.html, style.css, game.js) based on the plan, ensuring the game is playable locally.

The agent integrates with Ollama for LLM-powered generation and runs in a Docker container for portability.

## Trade-offs Made

- **Framework Choice**: Defaulted to vanilla JavaScript for simplicity and to avoid external dependencies, though Phaser could provide more advanced features for complex games.
- **Questioning Strategy**: Limited to 6 predefined questions to avoid excessive clarification while ensuring sufficient detail; this may not cover all edge cases.
- **LLM Dependency**: Relies on Ollama's llama3.2 for both planning and code generation, which introduces potential rate limits and dependency on local hardware.
- **Game Scope**: Focuses on small, simple games to ensure completeness and playability within token limits.
- **Interactivity**: Uses command-line input for simplicity, but a web interface could improve user experience.

## Improvements with More Time

- **Dynamic Questioning**: Implement adaptive questioning based on initial input to ask only relevant questions.
- **Multiple Frameworks**: Support for both Phaser and vanilla JS with automatic selection based on game complexity.
- **Error Handling**: Add robust error handling for LLM responses and file generation failures.
- **Testing Integration**: Include automated tests for generated games using headless browsers.
- **User Interface**: Develop a web-based UI for the agent to make it more accessible.
- **Game Templates**: Create reusable templates for common game types to reduce generation time.
- **Multi-turn Conversation**: Allow iterative refinement of the game idea through multiple interactions.
- **Asset Generation**: Integrate with AI image generation tools for custom game assets.

## Prerequisites

- Docker installed on your system
- Ollama installed on your system (download from https://ollama.ai)

## Setup

1. Clone this repository.
2. Install Ollama from https://ollama.ai and ensure it's running.
3. Pull the required model: `ollama pull llama3.2`
4. Ensure Docker is running.

## Docker Build and Run Instructions

### Build the Docker Image

```bash
docker build -t game-builder-agent .
```

### Run the Agent

```bash
docker run -it --env-file .env game-builder-agent
```

The agent will run interactively, prompting you for input. Follow the on-screen instructions to describe your game idea and answer clarification questions.

### Accessing Generated Games

After the agent completes, the generated game files (`index.html`, `style.css`, `game.js`) will be in the `output/` directory inside the container. To access them:

1. Run the container with a volume mount to persist the output:
   ```bash
   docker run -it --env-file .env -v $(pwd)/output:/app/output game-builder-agent
   ```
   This will save the generated files to your local `output/` directory.

2. Alternatively, after running the container, copy the files out:
   ```bash
   docker cp <container_id>:/app/output ./output
   ```

### Running the Generated Game

Open `index.html` in a web browser to play the game. No additional setup required.

## Project Structure

```
.
├── agent/
│   └── main.py          # Main agent script
├── output/              # Generated game files (created during runtime)
├── Dockerfile           # Docker configuration
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── .env                 # Environment variables (create this file)
```
