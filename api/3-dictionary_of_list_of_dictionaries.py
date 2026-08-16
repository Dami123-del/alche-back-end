#!/usr/bin/python3
"""Module that gathers data from an API for all employees.

This script exports the TODO list progress of all employees to a
JSON file, using a REST API (https://jsonplaceholder.typicode.com).
"""
import json
import requests


if __name__ == "__main__":
    base_url = "https://jsonplaceholder.typicode.com"
    users_url = "{}/users".format(base_url)
    todos_url = "{}/todos".format(base_url)

    users_data = requests.get(users_url).json()
    todos_data = requests.get(todos_url).json()

    all_data = {}

    for user in users_data:
        user_id = user.get("id")
        username = user.get("username")

        user_tasks = [
            {
                "username": username,
                "task": task.get("title"),
                "completed": task.get("completed")
            }
            for task in todos_data
            if task.get("userId") == user_id
        ]

        all_data[str(user_id)] = user_tasks

    with open("todo_all_employees.json", "w") as json_file:
        json.dump(all_data, json_file)
