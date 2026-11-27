# 🤖 NEXUS AI – Smart Daily Briefing

<p align="center">
  <b>An AI-powered personal daily briefing assistant built with n8n, Ollama, Python and JavaScript.</b>
</p>

<p align="center">
  ![Status](https://img.shields.io/badge/Status-Completed-success)
  ![Automation](https://img.shields.io/badge/Automation-n8n-orange)
  ![AI](https://img.shields.io/badge/AI-Ollama-blue)
  ![Language](https://img.shields.io/badge/Python-3.x-yellow)
  ![License](https://img.shields.io/badge/License-MIT-green)
</p>

## 📌 Overview

NEXUS AI is a JARVIS-inspired personal assistant that automatically generates intelligent daily briefings using a locally hosted AI model.

The system uses n8n to orchestrate workflows, Ollama to generate AI responses, and Python to display the generated briefing through Windows desktop popups.

The primary objective is to explore the integration of local AI models with workflow automation without depending on paid AI APIs.

## ✨ Features

- 🤖 AI-powered daily briefing generation.
- 🧠 Local AI processing using Ollama and Llama 3.
- ⚙️ Automated workflow orchestration using n8n.
- 🐍 Python-based desktop notification server.
- 🔗 HTTP API integration between n8n and Python.
- 💻 Windows desktop popup notifications.
- 💰 Free and locally hosted technology stack.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| n8n | Workflow automation |
| Ollama | Local AI model execution |
| Llama 3 | AI text generation |
| Python | Notification server |
| JavaScript | AI response processing |
| HTTP API | Communication between services |

## 🏗️ System Architecture

```text
       Schedule Trigger
              |
              v
         Edit Fields
              |
              v
       HTTP Request
              |
              v
         Ollama AI
           Llama 3
              |
              v
      JavaScript Code
              |
              v
       HTTP Request
              |
              v
     Python Notification
           Server
              |
              v
      Windows Desktop
          Popup
```

## 📂 Project Structure

```text
NEXUS-AI/
│
├── README.md
│
├── notification_server.py
│
└── n8n-workflow/
    └── NEXUS_AI_Daily_Briefing.json
```

*Export your n8n workflow into the `n8n-workflow` folder to include it in the repository.*

## ⚙️ Installation & Setup

### 1. Install Ollama

Download Ollama:

https://ollama.com/

Pull the Llama 3 model:

```bash
ollama pull llama3
```

### 2. Start Ollama

```bash
ollama serve
```

### 3. Install Python

Download Python:

https://www.python.org/downloads/

### 4. Start the Notification Server

Run:

```bash
python notification_server.py
```

The local notification server runs at:

```text
http://127.0.0.1:8765
```

### 5. Configure n8n

Open your local n8n instance:

```text
http://localhost:5678
```

Configure the workflow with:

1. Schedule Trigger
2. Edit Fields
3. HTTP Request – Ollama API
4. Code – JavaScript response formatting
5. HTTP Request – Python notification server

### 6. Execute the Workflow

Execute the workflow manually to test the AI-generated briefing.

Once verified, configure the Schedule Trigger for daily execution at 8:00 AM and activate the workflow.

## 📸 Screenshots

Add your project screenshots here:

```text
screenshots/
├── workflow.png
├── ollama-response.png
└── desktop-notification.png
```

## 🎯 Learning Outcomes

- Understanding AI-powered workflow automation.
- Integrating locally hosted LLMs with n8n.
- Building Python HTTP servers.
- Connecting different services using REST APIs.
- Processing dynamic JSON responses.
- Troubleshooting API and networking issues.

## 🔮 Future Enhancements

- Voice-based interaction.
- Personalized task management.
- Advanced daily productivity reports.
- More local AI model integrations.
- A dedicated futuristic JARVIS-style dashboard.

## 💡 Project Goal

To demonstrate how intelligent personal assistants can be built using open-source tools and locally hosted AI models.

**No paid AI APIs. No cloud AI subscription. Just automation and local intelligence!**

## 👨‍💻 Author

Developed as part of my hands-on n8n Automation Learning Journey.

**Project:** NEXUS AI – Smart Daily Briefing  
**Day:** 09  
**Category:** AI Automation / Personal Assistant

---

⭐ If you find this project interesting, consider giving this repository a star!