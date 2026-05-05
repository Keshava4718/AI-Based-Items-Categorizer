import ollama
import json
import os

base_path = os.path.dirname(__file__)
file_path = os.path.join(base_path, "items.txt")

try:
    with open(file_path, "r") as file:
        data = file.read().strip()
except FileNotFoundError:
    print("❌ items.txt not found. Please create the file in the same folder.")
    exit()

if not data:
    print("❌ items.txt is empty.")
    exit()

prompt = f"""
You are a strict data classification system.

Given the following items:
{data}

Task:
Group items into meaningful categories.

Return ONLY valid JSON in this EXACT format:
{{
  "category_name": ["item1", "item2"]
}}

Rules:
- Each category must contain a list of items only
- Do NOT create nested objects
- Do NOT use subcategories
- Do NOT repeat items
- Do NOT add explanation
- JSON must be valid and clean
"""

try:
    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}]
    )
except Exception as e:
    print("❌ Error communicating with Ollama:", e)
    print("👉 Make sure Ollama is running: ollama run llama3")
    exit()

raw_output = response["message"]["content"].strip()

try:
    parsed_output = json.loads(raw_output)
except json.JSONDecodeError:
    print("❌ Invalid JSON returned by model:\n")
    print(raw_output)
    exit()
    
output_file = os.path.join(base_path, "output.json")

with open(output_file, "w") as file:
    json.dump(parsed_output, file, indent=2)
    
print("\n✅ Categorization Complete!\n")
print(f"📂 Output saved in: {output_file}\n")
print("------ OUTPUT ------")
print(json.dumps(parsed_output, indent=2))