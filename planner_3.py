import ollama
import json
from datetime import datetime

class LLMPlannerAgent:
    """
    An agent that relies entirely on an LLM to generate a study plan.
    """
    def __init__(self, model="llama3"):
        self.model = model
        print(f"🤖 Hello! I'm an LLM-powered planner agent using '{self.model}'.")

    def generate_plan(self, tasks_with_details):
        """
        Sends the tasks and planning rules to an LLM and gets a complete plan back.
        """
        print("\n🧠 Sending the planning problem to the LLM...")
        
        # Get the current time to provide context to the LLM
        current_time = datetime.now().strftime('%I:%M %p')
        
        # A detailed prompt that tells the LLM exactly what to do
        system_prompt = f"""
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
            
            # The entire plan is in the LLM's response
            plan = json.loads(response['message']['content'])
            return plan

        except Exception as e:
            print(f"🚨 Error communicating with local LLM: {e}")
            return None

def main():
    agent = LLMPlannerAgent(model="gemma3:4b")
    
    # Get all task inputs from the user first
    tasks = []
    print("Enter your tasks one by one. Type 'done' when you are finished.")
    while True:
        task_name = input("\nEnter task name (or 'done'): ")
        if task_name.lower() == 'done':
            break
        try:
            time_est = float(input(f" -> Estimated hours for '{task_name}': "))
            time_est = abs(time_est)  # Ensure non-negative
            priority = int(input(f" -> Priority for '{task_name}' (1=Highest, 2=Medium, etc.): "))
            priority = abs(priority)  
            tasks.append({"name": task_name, "time": time_est, "priority": priority})
        except ValueError:
            print("🚨 Invalid input. Please enter a valid number.")

    if not tasks:
        print("No tasks entered. Exiting.")
        return

    # Let the LLM generate the entire plan
    final_plan = agent.generate_plan(tasks)
    
    # Display the formatted output from the LLM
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