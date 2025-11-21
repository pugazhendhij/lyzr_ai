# 🚀 lyzr_ai

This repository contains **two independent assessments**:

* **Assessment 1** → Calendly Schedule Link Generation
* **Assessment 2** → Chat Conversation App using Gradio

Follow the instructions carefully before running the project.

---

Make sure you create and activate a virtual environment named **`develop`**.


Install dependencies:

```bash
pip3 install -r requirements.txt
```

Run the FastAPI application:

```bash
uvicorn main:app --reload
```

---

# 🟦 Assessment 1 — Calendly Schedule Link Generator

Once the server starts successfully, open:

👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

There you will see the **POST** API:

```
/schedule_link
```

Provide the required inputs (email, start_time, end_time), and the API will generate a:

```
scheduling_url
```

Click the returned **scheduling_url** to schedule the Calendly event.

---

# 🟩 Assessment 2 — Chat Conversation Application

Navigate to:

```
assessment2/chat.py
```

Run the file:

```bash
python3 assessment2/chat.py
```

You will get a Gradio UI at:

👉 **[http://127.0.0.1:7860](http://127.0.0.1:7860)**

You can chat and interact with the AI model through this interface.

---