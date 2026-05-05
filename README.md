# 🧠 AI Item Categorizer (Ollama)

This project uses a local AI model to automatically categorize items into meaningful groups and outputs structured JSON.

---

## 🚀 Features

- Uses local LLM (Ollama - LLaMA 3)
- Automatically groups items into categories
- Outputs clean JSON format
- Works offline (no API cost)

---

## 📂 Example Input

apple  
carrot  
laptop  
milk  

---

## 📂 Example Output

```json
{
  "fruits": ["apple"],
  "vegetables": ["carrot"],
  "electronics": ["laptop"],
  "dairy": ["milk"]
}


---

## 📂 How To Run

pip install ollama
python categorizer.py
