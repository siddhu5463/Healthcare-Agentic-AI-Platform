"""Short-term memory in process; long-term memory in DynamoDB when configured."""
import os
from collections import defaultdict


class Memory:
    def __init__(self):
        self.local = defaultdict(list)
        self.table = None
        if os.getenv("MEMORY_TABLE"):
            import boto3
            self.table = boto3.resource("dynamodb").Table(os.environ["MEMORY_TABLE"])

    def save(self, patient_id, question, answer):
        self.local[patient_id].append((question, answer))
        if self.table:
            self.table.put_item(Item={"patient_id": patient_id, "q": question, "a": answer})

    def load(self, patient_id, k=5):
        return self.local[patient_id][-k:]


memory = Memory()
