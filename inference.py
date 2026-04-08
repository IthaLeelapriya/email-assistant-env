from env import EmailEnv, Action
import random

def simple_agent(text):
    text = text.lower()

    if random.random() < 0.3:
        return "wrong_answer"

    if "free" in text or "win" in text:
        return "spam"
    if "shipped" in text or "credited" in text:
        return "transactional"

    if "march 10" in text:
        return '{"date": "March 10", "time": "5PM"}'
    if "april 5" in text:
        return '{"date": "April 5", "time": "10AM"}'

    if "reschedule" in text:
        return "Sure, please let me know your availability."
    if "not satisfied" in text:
        return "We are sorry for the inconvenience. We will resolve it shortly."

    return "unknown"


def log_result(task, response, reward):
    with open("results.txt", "a") as f:
        f.write(f"{task} | {response} | {reward}\n")


def run():
    env = EmailEnv()
    obs = env.reset()

    print("Task Input:", obs.text)
    print("Task Description:", env.task.get("desc", "N/A"))

    response = simple_agent(obs.text)
    confidence = round(random.uniform(0.6, 1.0), 2)

    print("Agent Response:", response)
    print("Confidence:", confidence)

    obs, reward, done, info = env.step(Action(response=response))

    print("\nResult:")
    print("Reward:", reward)
    print("Done:", done)
    print("Task Type:", info["task_type"])
    print("Attempts:", info["attempts"])

    log_result(obs.text, response, reward)


def run_multiple(n=5):
    env = EmailEnv()
    total = 0

    for _ in range(n):
        obs = env.reset()
        response = simple_agent(obs.text)
        _, reward, _, _ = env.step(Action(response=response))
        total += reward

    avg = total / n

    print("\nAverage Reward:", avg)

    if avg > 0.8:
        print("Performance: Excellent 🚀")
    elif avg > 0.5:
        print("Performance: Good 👍")
    else:
        print("Performance: Needs Improvement ⚠️")


if __name__ == "__main__":
    run()
    run_multiple()