import json

task_data = {
   "id": 1,
   "description": "Complete the project",
   "status": "In Progress",
   "created_at": "2024-06-01T10:00:00",
   "updated_at": "2024-06-01T12:00:00"
}

json_data = json.dumps(task_data, indent=4, ensure_ascii=False)

print(json_data)