from pydantic import BaseModel
from tasks import TASKS
from grader import grade
import random

class Observation(BaseModel):
    text: str

class Action(BaseModel):
    response: str

class EmailEnv:
    def __init__(self):
        self.task = None
        self.done = False
        self.attempts = 0

    def reset(self):
        self.task = random.choice(TASKS)
        self.done = False
        self.attempts = 0
        return Observation(text=self.task["input"])

    def step(self, action: Action):
        if self.done:
            return Observation(text="Task already completed"), 0.0, True, {}

        self.attempts += 1
        score = grade(action.response, self.task["answer"])

        if score == 1.0:
            reward = 1.0 - (0.1 * (self.attempts - 1))
            self.done = True
        else:
            reward = -0.2 * self.attempts

            # ✅ FIXED: print only once (clean output)
            if self.attempts == 1:
                print("Retrying...")

            if self.attempts >= 2:
                self.done = True

        return (
            Observation(text=self.task["input"]),
            reward,
            self.done,
            {
                "task_type": self.task["type"],
                "attempts": self.attempts,
                "description": self.task.get("desc", "")
            }
        )

    def state(self):
        return self.task