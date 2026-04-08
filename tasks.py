TASKS = [
    {"type": "easy", "input": "Your order has been shipped", "answer": "transactional", "desc": "Transaction email classification"},
    {"type": "easy", "input": "Win a free iPhone now!!!", "answer": "spam", "desc": "Spam detection"},
    {"type": "easy", "input": "Your bank account is credited", "answer": "transactional", "desc": "Financial notification"},

    {"type": "medium", "input": "Meeting on March 10 at 5PM", "answer": '{"date": "March 10", "time": "5PM"}', "desc": "Extract meeting details"},
    {"type": "medium", "input": "Appointment on April 5 at 10AM", "answer": '{"date": "April 5", "time": "10AM"}', "desc": "Extract appointment info"},

    {"type": "hard", "input": "Can we reschedule our meeting?", "answer": "Sure, please let me know your availability.", "desc": "Generate polite response"},
    {"type": "hard", "input": "I am not satisfied with your service", "answer": "We are sorry for the inconvenience. We will resolve it shortly.", "desc": "Handle complaint response"}
]