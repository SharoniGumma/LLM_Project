import random
def llm(prompt):
    print("LLM Prompt >>",prompt)
    if "next task" in prompt:
        return "search_for_information"
    elif "Did the task succeed" in prompt:
        return random.choice(["yes", "no"])
    elif "search_for_information" in prompt:
        return "I found some useful articles"
    elif "replan" in prompt:
        return "try_different_query"
    else:
        return "Task completed."

# ------ Memory Module ----------#
class Memory:
    def __init__(self):
        self.logs = []
    def store(self, entry):
        self.logs.append(entry)
    def recall(self):
        return "\n".join(self.logs[-5:])
#------------Tools / Actions---------------#
class Tools:
    def search_for_information(self, query):
        return f"[tool] searching for '{query}'............."
    def try_different_query(self):
        return "[Tool] Trying alternative " \ 
        "search query......"

#------------- Evaluator / Critic -----------#

class Critic:
    def evaluate(self, result):
        return llm(f"Did the task suceed?\nRe")

         
#-----planner-----
class Planner:
    def decide_next_task(self, goal, memory):
        return llm(f"Given goal: {goal} and memory")

#----Agent Controller---------
class Agent:
    def __init__(self,goal):
        self.goal = goal
        self.memory = Memory()
        self.tools = Tools()
        self.critic = Critic()
        self.planner = Planner()
    def run(self):
        for step in range(5):
            print(f"\n--- step {step + 1} ---")
        # Recall memory
        mem = self.memory.recall()
        #Decide task using planner
        task = self.planner.decide_next_task(self.tools , task, None)
        # get the action method 
        action = getattr(self.tools, task, None)

        # Evaluate result
        success = self.critic
        
        
