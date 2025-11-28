class TaskManager:
    __tasks = []

    def create_task(self, name, description):
        self.__tasks.append({'name': name, 'desc': description})

    def get_tasks(self):
        return self.__tasks

