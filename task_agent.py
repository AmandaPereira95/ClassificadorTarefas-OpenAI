import os
from dotenv import load_dotenv
from openai import OpenAI

# load env
load_dotenv()

# 
client = OpenAI()

# read task from file
def read_tasks(filepath):
    with open(filepath, 'r') as f:
        return f.read()
    

# make a call to open AI with prompt to categorize our tasks
def summarize_tasks(tasks):
    prompt = f'''
    You are a smart task planning agent.
    Given a list of tasks, categorize them into 3 priority buckests:
    - High Priority
    - Medium Priority
    - Low Priority

    Tasks:
    {tasks}

    Return the response in this format:
    High Priority:
    - task 1
    - task 2

    Medium Priority:
    - task 1
    - task 2

    Low Priority:
    - task 1
    - task 2

'''

    response = client.chat.completions.create(
        model='gpt-4',
        messages=[
            {'role': 'user', 'content': prompt}
        ]
    )

    return response.choices[0].message.content

if __name__ == '__main__':
    task_text = read_tasks('tasks.txt')
    summary = summarize_tasks(task_text)
    print('\n Task Summary \n')
    print('-' * 30)
    print(summary)
