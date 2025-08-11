import os
import re
import smtplib
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

# Load .env
load_dotenv()

# load openAI
client = OpenAI()

# 1. Lê tarefas do arquivo
def read_tasks(filepath):
    with open(filepath, 'r') as f:
        return f.read()
    
# 2. Classifica tarefas usando GPT
def classify_tasks(tasks):
    prompt = f"""
    Você é um agente de planejamento.
    Classifique essas tarefas em Alta, Média e Baixa prioridade:

    {tasks}

    Formato:
    High Priority:
    - tarefa 1
    - tarefa 2
    Medium Priority:
    - tarefa 1
    - tarefa 2
    Low Priority:
    - tarefa 1
    - tarefa 2
"""
    
    response = client.chat.completions.create(
        model='gpt-4',
        messages=[{'role': 'user', 'content': prompt}]
    )

    return response.choices[0].message.content

# 3. Extrai tarefas de alta prioridade e deadlines
def extract_high_priority(summary):
    high_section = re.search(r'')