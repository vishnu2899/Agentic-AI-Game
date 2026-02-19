#!/usr/bin/env python3
"""
Agentic Game-Builder AI

This agent takes a natural language game idea and generates a playable HTML/CSS/JS game.
"""

import os
import sys
from typing import Dict, List, Optional
import re
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key="ollama", base_url="http://host.docker.internal:11434/v1")

class GameBuilderAgent:
    def __init__(self):
        self.game_idea: Optional[str] = None
        self.clarified_requirements: Dict[str, str] = {}
        self.plan: str = ""
        self.output_dir = "output"

    def run(self):
        print("Welcome to the Agentic Game-Builder AI!")
        print("I will help you create a playable game from your idea.\n")

        # Phase 1: Clarification
        self.game_idea = self.get_game_idea()
        self.clarification_phase()

        # Phase 2: Planning
        self.planning_phase()

        # Phase 3: Execution
        self.execution_phase()

        print(f"\nGame generated successfully! Check the {self.output_dir} directory.")

    def get_game_idea(self) -> str:
        return input("Describe your game idea in natural language: ").strip()

    def clarification_phase(self):
        print("\n=== Requirements Clarification Phase ===")
        print("I need some details to build your game accurately.")

        questions = [
            ("genre", "What genre is the game? (e.g., action, puzzle, platformer, arcade)"),
            ("platform", "What platform? (e.g., desktop, mobile)"),
            ("controls", "What controls? (e.g., keyboard, mouse, touch)"),
            ("goal", "What is the main goal/objective?"),
            ("difficulty", "Difficulty level? (easy, medium, hard)"),
            ("art_style", "Art style? (e.g., pixel, modern, minimalist)"),
        ]

        for key, question in questions:
            answer = input(f"{question}: ").strip()
            self.clarified_requirements[key] = answer

        print("Clarification complete.")

    def planning_phase(self):
        print("\n=== Planning Phase ===")
        print("Generating internal plan...")

        prompt = f"""
You are a game design expert. Based on the following game idea and requirements, create a structured plan for building a small HTML/CSS/JavaScript game.

Game Idea: {self.game_idea}

Requirements:
{chr(10).join(f"- {k}: {v}" for k, v in self.clarified_requirements.items())}

Plan should include:
- Game mechanics
- Controls
- Framework choice (Phaser or vanilla JS)
- File structure
- Core systems
- Assets needed

Keep the plan concise but comprehensive.
"""

        response = client.chat.completions.create(
            model="llama3.2",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000,
        )

        self.plan = response.choices[0].message.content
        print("Plan generated:")
        print(self.plan)

    def execution_phase(self):
        print("\n=== Execution Phase ===")
        print("Generating game files...")

        prompt = f"""
You are a game development expert. Generate a complete, playable HTML/CSS/JavaScript game based on the plan below.

Game Idea: {self.game_idea}

Requirements:
{chr(10).join(f"- {k}: {v}" for k, v in self.clarified_requirements.items())}

Plan:
{self.plan}

Generate three files:
1. index.html - The main HTML file
2. style.css - CSS styles
3. game.js - JavaScript game logic

Use vanilla JavaScript (no Phaser) for simplicity unless the plan specifies Phaser.
Ensure the game is runnable locally in a browser.
Include minimal CSS for basic styling.
Make it a small but complete game.

Output ONLY in the format below. Do not include any introduction, explanation, or additional text. Ensure HTML links to 'style.css' and 'game.js' exactly:

--- index.html ---
[HTML content here]
--- style.css ---
[CSS content here]
--- game.js ---
[JavaScript content here]
"""

        response = client.chat.completions.create(
            model="llama3.2",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=4000,
        )

        output = response.choices[0].message.content
        print("LLM output:", output)

        # Parse the output
        files = self.parse_generated_files(output)

        # Write files
        os.makedirs(self.output_dir, exist_ok=True)
        for filename, content in files.items():
            with open(os.path.join(self.output_dir, filename), 'w') as f:
                f.write(content)

        # Validate files
        if not files.get('index.html', '').startswith('<!DOCTYPE html>'):
            print("Warning: index.html may be malformed.")
        if not files.get('style.css'):
            print("Warning: style.css is empty.")
        if not files.get('game.js'):
            print("Warning: game.js is empty.")

        print("Files generated.")

    def parse_generated_files(self, output: str) -> Dict[str, str]:
        files = {}
        # Find content for each file using regex
        index_match = re.search(r'--- index\.html ---(.*?)(?=---|$)', output, re.DOTALL)
        if index_match:
            files['index.html'] = index_match.group(1).strip()
        style_match = re.search(r'--- style\.css ---(.*?)(?=---|$)', output, re.DOTALL)
        if style_match:
            files['style.css'] = style_match.group(1).strip()
        game_match = re.search(r'--- game\.js ---(.*?)(?=---|$)', output, re.DOTALL)
        if game_match:
            files['game.js'] = game_match.group(1).strip()
        return files

if __name__ == "__main__":
    agent = GameBuilderAgent()
    agent.run()
