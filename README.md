Got it 👍 I’ll turn what you shared into a polished **README.md** draft for your GitHub repo.
Here’s a clean, structured version:

---

# 🧠 Agentic AI Task Planner

A simple **AI-powered study/task scheduler** built using [Ollama](https://ollama.com/) and **LLaMA 3** (with support for other open-source LLMs).

This project demonstrates how an LLM can act as an **expert planner**: taking your input tasks, priorities, and estimated durations, and returning a structured **8-hour study schedule** in JSON format.

---

## ✨ Features

* ✅ Accepts user-defined **subjects/tasks, durations, and priorities**
* ✅ Uses **LLaMA 3 via Ollama** (easily swappable with other LLMs like GPT-2, Gemini 2.5, Qwen, etc.)
* ✅ Generates a **time-bound 8-hour study plan**
* ✅ Automatically handles:

  * Task sorting by **priority**
  * **Deferred tasks** if time exceeds 8 hours
  * **Partial sessions** to fill remaining time
* ✅ Returns a **JSON object** with:

  *  `schedule` → A timeline of tasks with start/end times
  * `deferred_tasks` → Tasks that couldn’t fit into the 8-hour block
  * `reasoning` → Step-by-step explanation of scheduling decisions

---

## ⚙️ How It Works

1. You input your **subjects or tasks** (with duration and priority).
2. The script builds a **specialized prompt** to guide the LLM.
3. The LLM follows structured rules to:

   * Calculate total task time
   * Sort by priority (lower number = higher priority)
   * Fit tasks into an **8-hour schedule**
   * Add **partial tasks** if needed
   * Produce a **final JSON response**
4. The script parses and displays the result.

---

## 📝 Example Prompt

The system prompt provided to the LLM looks like this:

```
You are an expert AI planner. Your goal is to create a study schedule based on the user's tasks.
The current time is {current_time}. The total available study time is 8 hours.

Follow these steps precisely:
1.  Calculate the total time required for all tasks.
2.  Sort the tasks strictly by priority (lowest number is highest priority).
3.  Check if the total time is more than 8 hours.
4.  Create a schedule by adding the highest-priority tasks first until you can't add another full task without exceeding 8 hours.
5.  Calculate the remaining time in the 8-hour block.
6.  If there is remaining time and there are deferred tasks, create a "Partial Session" for the next highest-priority task to fill the remaining time.
7.  Generate a step-by-step reasoning string explaining your decisions.
8.  Return a single JSON object with three keys: "schedule", "deferred_tasks", and "reasoning".
    - "schedule" should be a list of strings, with each string formatted as: "HH:MM AM/PM - HH:MM AM/PM: Task Name (X.X hours)".
    - "deferred_tasks" should be a list of the names of any remaining tasks.
    - "reasoning" should be a concise, step-by-step explanation of your thought process.
```

---


## 🔮 Future Improvements

* Add support for **different time-block lengths** (not just 8 hours)
* Enable **export to calendar apps** (Google Calendar, Outlook, etc.)
* Improve **UI/UX** with a minimal web frontend
* Compare scheduling performance across **different LLMs**

---

