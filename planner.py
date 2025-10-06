import ollama
import json
from datetime import datetime

class LLMPlannerAgent:
    def __init__(self, model="gemma3:4b"): # Using your specified model
        self.model = model
        print(f"🤖 Hello! I'm an LLM-powered planner agent using '{self.model}'.")

    def generate_plan(self, tasks_with_details):
        """
        Sends the tasks and planning rules to an LLM and gets a complete plan back.
        """
        print("\n🧠 Sending the planning problem to the LLM...")
        
        current_time = datetime.now().strftime('%I:%M %p')
        
        # --- PROMPT FIX ---
        # The prompt is now much stricter to prevent the LLM from improvising.
        system_prompt = f"""
        You are an expert AI planner. Your goal is to create a study schedule based on a list of tasks.
        The current time is {current_time}. The total available study time is 8 hours.

        **CRITICAL RULE: You absolutely CANNOT change the 'time' duration of any task. You must use the exact hours provided.**

        Follow these steps precisely:
        1.  **VALIDATE TASKS**: First, review all tasks. If any task has a 'time' or 'priority' that is zero or negative, it is invalid. Move these invalid tasks directly to the 'deferred_tasks' list.
        2.  **PLAN WITH VALID TASKS**: Using only the valid tasks, calculate the total time required.
        3.  **SORT**: Sort the valid tasks strictly by priority (lowest number is highest priority).
        4.  **SCHEDULE FULL TASKS**: Create a schedule by adding the highest-priority tasks one by one. A task can only be added if its FULL duration fits within the remaining time of the 8-hour block.
        5.  **DEFER TASKS THAT DON'T FIT**: Any task that cannot be fully scheduled must be added to the 'deferred_tasks' list.
        6.  **FILL REMAINING TIME**: After scheduling all possible full tasks, calculate any remaining time. If there is remaining time and there are deferred tasks, create a "Partial Session" for the next highest-priority deferred task.
        7.  **GENERATE REASONING**: Create a step-by-step reasoning string explaining your decisions, starting with the validation result.
        8.  **FINAL OUTPUT**: Return a single JSON object with three keys: "schedule", "deferred_tasks", and "reasoning".
            - "schedule" must be a list of strings formatted as: "HH:MM AM/PM - HH:MM AM/PM: Task Name (X.X hours)".
            - "deferred_tasks" must be a list of the names of ALL tasks not fully completed.
            - "reasoning" must be a clear, step-by-step explanation of your process.
        """
        
        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Here are the tasks: {json.dumps(tasks_with_details)}"},
                ],
                format="json",
            )
            
            plan = json.loads(response['message']['content'])
            return plan

        except Exception as e:
            print(f"🚨 Error communicating with local LLM: {e}")
            return None

# The main() function remains exactly the same.
def main():
    agent = LLMPlannerAgent(model="gemma3:4b")
    
    tasks = []
    print("Enter your tasks one by one. Type 'done' when you are finished.")
    while True:
        task_name = input("\nEnter task name (or 'done'): ")
        if task_name.lower() == 'done':
            break
        try:
            time_est = float(input(f" -> Estimated hours for '{task_name}': "))
            time_est = abs(time_est)
            priority = int(input(f" -> Priority for '{task_name}' (1=Highest, etc.): "))
            priority = abs(priority)
            if priority == 0:
                priority = 1
            tasks.append({"name": task_name, "time": time_est, "priority": priority})
        except ValueError:
            print("🚨 Invalid input. Please enter a valid number.")

    if not tasks:
        print("No tasks entered. Exiting.")
        return

    final_plan = agent.generate_plan(tasks)
    
    if final_plan:
        print("\n" + "="*40)
        print("✅ LLM Planning Complete!")
        print("="*40)
        print("🗓️ Your LLM-Generated Study Schedule 🗓️")
        print("-" * 40)
        for item in final_plan.get("schedule", []):
            print(f"  - {item}")
        print("-" * 40)
        
        print("\n📝 LLM's Decision-Making Process:")
        print(final_plan.get("reasoning", "No reasoning provided."))
        
        deferred = final_plan.get("deferred_tasks", [])
        if deferred:
            print("\n🚩 The following tasks were deferred:")
            for task in deferred:
                print(f"  - {task}")

if __name__ == "__main__":
    main()