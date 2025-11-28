import json
from os import path as osp


class TaskManager:
    __tasks = {}

    def __init__(self, path):
        self.__path = path
        try:
            self.load_file()
        except Exception as e:
            print(f'[ERROR]: {e}')

    def save_file(self):
        with open(self.__path, 'w', newline='', encoding='utf-8') as f:
            f.write(json.dumps(self.__tasks))

    def load_file(self):
        if osp.exists(self.__path):
            with open(self.__path, 'r', newline='', encoding='utf-8') as f:
                self.__tasks = json.loads(f.read())

    def create_task(self, chat_id, name, description):
        if self.__tasks.get(chat_id) is None:
            self.__tasks[chat_id] = []
        self.__tasks[chat_id].append({'name': name, 'desc': description})

    def get_tasks_in_str(self, chat_id):
        tasks_in_str = 'Нет задач.'
        if self.__tasks.get(chat_id):
            if len(self.__tasks[chat_id]) != 0:
                tasks_in_str = 'Задачи:\n'
                for task in self.__tasks[chat_id]:
                    tasks_in_str += f'{task["name"]}: {task["desc"]}\n'
        return tasks_in_str
