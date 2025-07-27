# VisualDSA  
**VisualDSA** isn’t just a tool — it’s your personal DSA storyteller.  
> Built with the power of **LLMs (Groq’s LLaMA 7B)** and **Manim**, VisualDSA takes any DSA concept you throw at it and transforms it into a clean, step-by-step animation that actually makes sense.  
> Whether you're revising for interviews or just trying to make that one algorithm click — just describe the logic, and it’ll **generate the Manim code, render the video**, and show it back to you inside a sleek **Streamlit interface**.  
>  
> From confusion to clarity — all in one click. ✨


---

## 🚀 Features

- **AI-driven Manim code generation** — Just describe any DSA concept; the LLM (Groq LLaMA 3) generates Manim animation code for it.
- **Automatic video rendering** — Code is rendered into an `.mp4` animation using Manim.
- **Interactive Streamlit UI** — Enter prompts, preview code, and watch your video—all from your browser.
- **Support for custom and preset prompts** — Use your own prompt or pick from a curated list of DSA problems.

---

## 📁 File Structure

```
.
├── agent.py              # Streamlit app for AI-driven Manim video generation (custom prompt)
├── visual_dsa/
│   ├── main.py           # Streamlit app for preset DSA concept selection and animation
│   ├── prompts.py        # Library of preset DSA prompts
│   ├── llm_utils.py      # Groq LLM interaction and code generation utilities
│   ├── manim_utils.py    # Manim script saving and rendering functions
│   └── ...               # Other helper modules
├── generated/            # Output Manim scripts (.py)
├── media/                # Rendered videos (.mp4)
├── README.md
└── requirements.txt
```

---

## ⚙️ How It Works

### System Design Diagram

```mermaid
graph TD
    A[👩‍💻 User Input<br/>Enter DSA concept or choose preset] --> B[🧠 Prompt Builder<br/>Prepare input for LLaMA 7B]
    B --> C[🌐 Groq API<br/>Send prompt to LLaMA 7B Versatile]
    C --> D[📝 Generated Manim Code<br/>Receive Python code for animation]
    D --> E[🧹 Code Formatter<br/>Clean and validate Manim script]
    E --> F[💾 Save Script<br/>Store .py file in /generated]
    F --> G[🎬 Manim Renderer<br/>Render animation to MP4]
    G --> H{✅ Render Success?}
    H -- Yes --> I[📹 Save MP4<br/>Store video in /media]
    I --> J[▶️ Streamlit UI<br/>Display video + optional code]
    H -- No --> K[⚠️ Error Handler<br/>Show rendering error]

```

### Sequence Diagram

```mermaid
sequenceDiagram
    participant User
    participant StreamlitApp
    participant GroqLLM
    participant ManimEngine

    User->>StreamlitApp: Enter DSA prompt / select topic
    StreamlitApp->>GroqLLM: Send prompt via Groq API
    GroqLLM-->>StreamlitApp: Return Manim Python code
    StreamlitApp->>StreamlitApp: Clean and save code
    StreamlitApp->>ManimEngine: Run Manim to render video
    ManimEngine-->>StreamlitApp: Return .mp4 file
    StreamlitApp-->>User: Display video and code

```

---

## 🛠️ Getting Started

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   Also ensure Manim is installed and configured properly.

2. **Add your Groq API key**  
   In `agent.py` or `llm_utils.py`:
   ```python
   GROQ_API_KEY = "your_groq_api_key_here"
   ```

3. **Run the Streamlit apps**
   - For custom prompt UI:
     ```bash
     streamlit run agent.py
     ```
   - For preset concept UI:
     ```bash
     streamlit run visual_dsa/main.py
     ```

4. **Use the UI**
   - Enter a video title and describe your desired DSA animation, or select a preset topic.
   - Optionally, preview the generated Manim code.
   - Click "Generate" to see the animation.

---

## 💡 Example Prompt

```
Show a singly linked list with 1→2→3 and insert 4 at position 2.
```

---

## ❤️ Built With
- 🎨 [Manim](https://www.manim.community/) – Animation engine for math + CS

- 🔗 [Streamlit](https://streamlit.io/) – Interactive Python-based UI

- 🤖 [Groq LLaMA 3](https://groq.com/) – Ultra-fast LLM inference using LLaMA 3

## Contact
Created with ❤️ by [Poojith319](https://github.com/Poojitha319)

---

