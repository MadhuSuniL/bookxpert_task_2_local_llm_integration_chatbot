# 🍳 RecipeLLM – Local Fine‑Tuned LLaMA 3.2 (3B) Recipe Chatbot

A step‑by‑step guide to **fine‑tune a local LLM for recipes**, load it into **Ollama**, serve it with a **FastAPI** backend, and interact through a **Chainlit** chatbot UI.

> **Repo:** `bookxpert_task_2_local_llm_integration_chatbot`
> **GitHub:** [https://github.com/MadhuSuniL/bookxpert\_task\_2\_local\_llm\_integration\_chatbot.git](https://github.com/MadhuSuniL/bookxpert_task_2_local_llm_integration_chatbot.git)

---

## ✨ What You Get

* ✅ Fine‑tuning workflow (Jupyter Notebook + sample dataset format)
* ✅ Local model packaging as **GGUF** + **quantized** variant
* ✅ **Ollama** model creation & running
* ✅ **FastAPI** server that exposes `/api/chat/completion`
* ✅ **Chainlit** chatbot UI to talk to your model

<video controls src="Preview.mp4" title="Title"></video>

> The `*.gguf` files in this repo are **dummy placeholders** (too large for GitHub). Replace them with your **actual** fine‑tuned model files locally.

---

## 📦 Project Structure

```
📂 api
    └── main.py                    # FastAPI app exposing the chat endpoint
📂 finetune
    📂 gguf_model                  # Put your real .gguf models here (placeholders in repo)
        ├── dummy_unsloth.F16.gguf
        └── dummy_unsloth.Q4_K_M.gguf
    ├── dataset.json               # Your training data (recipes corpus)
    └── finetune.ipynb             # Notebook: fine‑tune & export to GGUF
📂 llama-3.2-3b-finetuned-for-recipes
    ├── Modelfile                  # Ollama model definition
    └── dummy_unsloth.Q4_K_M.gguf  # Quantized model (placeholder)
📂 public
    └── elements
        └── Element.jsx # Example UI component (not required for chatbot)
📂 ui
    ├── chainlit.toml              # Chainlit configuration
    └── main.py                    # Chatbot UI logic (calls FastAPI)
.gitignore
readme.md
requirements.txt
structure.py
```

---

## 🧰 Prerequisites

* **Python** 3.10+ (recommended)
* **pip** (or uv/poetry if you prefer)
* **Ollama** installed locally → [https://ollama.com/download](https://ollama.com/download)
* A machine with enough RAM/VRAM for your chosen model (quantized models lower the bar)

---

## 🚀 Quickstart (TL;DR)

```bash
# 1) Clone & enter repo
git clone https://github.com/MadhuSuniL/bookxpert_task_2_local_llm_integration_chatbot.git
cd bookxpert_task_2_local_llm_integration_chatbot

# 2) Create venv & install deps
python -m venv .venv
# Linux/Mac
source .venv/bin/activate
# Windows (Powershell)
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 3) Install Ollama (once) and verify
ollama --version

# 4) (After you have your real .gguf) Create & run your model in Ollama
cd llama-3.2-3b-finetuned-for-recipes
ollama create llama-3.2-3b-finetuned-for-recipes -f Modelfile
ollama run llama-3.2-3b-finetuned-for-recipes

# 5) Start API (port 8000)
cd ../api
uvicorn api.main:app --host 0.0.0.0 --port 8000

# 6) Start UI (port 3000)
chainlit run ui/main.py -w --port 3000
```

> Keep the API running while you use the UI. The UI calls `http://localhost:8000/api/chat/completion`.

---

## 🧪 Fine‑Tuning (Notebook)

Open **`finetune/finetune.ipynb`** and follow the cells. The notebook covers:

1. **Load base model** (e.g., `LLaMA 3.2 3B` — you may use another variant if your hardware allows).
2. **Prepare dataset** (see *Dataset format* below).
3. **Run fine‑tuning** with your chosen strategy (e.g., LoRA/QLoRA).
4. **Export to GGUF** (standard) and optionally produce a **quantized** `Q4_K_M` file for lower RAM use.
5. **Copy the outputs** into `finetune/gguf_model/` (or into the Ollama model folder below).

### Dataset format (example)

`finetune/dataset.json` can be a list of instruction‑style samples:

```json
[
  {
    "instruction": "I have chicken, rice, beans and salsa. Suggest a dinner.",
    "response": "You can make Chicken Enchilada Rice Bowl. Steps: 1) ... 2) ..."
  },
  {
    "instruction": "Only 15 minutes and 3 ingredients: pasta, pesto, tomatoes.",
    "response": "15‑minute Pesto Pasta: 1) Boil pasta ... 2) Toss with pesto ..."
  }
]
```

> You can adapt this to your preferred schema—just ensure your training script/notebook reads it consistently.

---

## 🦙 Load the Model into Ollama

After fine‑tuning and producing your **real** `.gguf` file(s):

1. Place the model file(s) in `llama-3.2-3b-finetuned-for-recipes/` (or update paths in `Modelfile`).
2. Review `llama-3.2-3b-finetuned-for-recipes/Modelfile` (example):

   ```
   FROM ./dummy_unsloth.Q4_K_M.gguf   # replace with your actual gguf file name
   PARAMETER temperature 0.7
   PARAMETER top_p 0.9
   PARAMETER stop "<|end_of_text|>"
   ```
3. Create & run the model:

   ```bash
   cd llama-3.2-3b-finetuned-for-recipes
   ollama create llama-3.2-3b-finetuned-for-recipes -f Modelfile
   ollama run llama-3.2-3b-finetuned-for-recipes
   ```

> If Ollama can’t find the file, double‑check the **relative path** in `Modelfile` and that the file extension is `.gguf`.

---

## 🌐 Serve with FastAPI

The API uses **LangChain’s Ollama integration** to invoke your local model.

### Run the API

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000
```

Available at: `http://localhost:8000/api`

### Endpoint

**POST** `http://localhost:8000/api/chat/completion`

**Headers**

```
Content-Type: application/json
Accept: application/json
```

**Request Body**

```json
{
  "prompt": "I only have chicken, rice, beans, and salsa. What can I make?"
}
```

**Response** (example)

```json
{
  "response": "You can make Chicken Enchiladas with Mexican Rice! Here's how: ..."
}
```

**cURL**

```bash
curl -X POST "http://localhost:8000/api/chat/completion" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{
    "prompt": "I only have chicken, rice, beans, and salsa. What can I make?"
  }'
```

### Minimal API code (for reference)

```python
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama.chat_models import ChatOllama
from langchain_core.messages import AIMessage

app = FastAPI(title="TinyLlama Chat API For Recipes")
llm = ChatOllama(model="llama-3.2-3b-finetuned-for-recipes")

class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str

@app.post("/api/chat/completion", response_model=ChatResponse)
async def chat(request: ChatRequest):
    user_query = request.prompt
    ai_response: AIMessage = llm.invoke(user_query)
    return ChatResponse(response=ai_response.content)
```

> **Tip:** If you need the UI to call this from a browser on a different port, enable CORS in FastAPI (see Troubleshooting).

---

## 💬 Chatbot UI (Chainlit)

Run the UI on **port 3000**:

```bash
chainlit run ui/main.py -w --port 3000
```

* The UI will internally call the FastAPI endpoint at `http://localhost:8000/api/chat/completion`.
* Make sure the API is running before (or start both in separate terminals).

---

## 🧩 Requirements

Install all Python dependencies:

```bash
pip install -r requirements.txt
```

> If you face build issues on Windows, ensure you have **Build Tools for Visual Studio** (for packages requiring compilation) or use wheels.

---

## 🛠️ Troubleshooting & Tips

* **Model not found in Ollama** → Check `Modelfile` `FROM` path and filename; ensure the real `.gguf` exists.
* **High RAM usage / slow generation** → Use the **quantized** model (e.g., `Q4_K_M`).
* **Port already in use** → Change UI/API ports (`--port` flag) or free the port.
* **CORS errors in browser** (UI → API):

  ```python
  from fastapi.middleware.cors import CORSMiddleware
  app.add_middleware(
      CORSMiddleware,
      allow_origins=["*"],  # tighten for production
      allow_credentials=True,
      allow_methods=["*"],
      allow_headers=["*"],
  )
  ```
* **Slow first response** → Ollama may load the model into memory on the first call; subsequent calls are faster.
* **Better quality** → Use a larger base model if your hardware allows; quality scales with parameters and dataset quality.

---

## 🔗 References

* **Ollama (Download)**: [https://ollama.com/download](https://ollama.com/download)
* **Unsloth**: [https://unsloth.ai/](https://unsloth.ai/)
* **FastAPI**: [https://fastapi.tiangolo.com/](https://fastapi.tiangolo.com/)
* **Chainlit**: [https://docs.chainlit.io/get-started/overview](https://docs.chainlit.io/get-started/overview)
* **LangChain × Ollama**: [https://python.langchain.com/docs/integrations/llms/ollama/](https://python.langchain.com/docs/integrations/llms/ollama/)

---

## 🤝 Contributing

PRs and issues are welcome. For feature requests or clarifications, open an issue.

---

## 📜 License

This project is for educational/demo purposes. Review licenses of base models and datasets you use before distributing.
