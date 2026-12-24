# Write your kafka producer code here
from utils.schema import csv_to_json
from kafka import KafkaProducer
import time
import json

class JSONProducer:
    def __init__(self, csv_path: str, topic: str):
        """
        PARAMETERS:
        - csv_path : path to the CSV file (str)
        - topic    : the Kafka topic to send messages to
       """
        self.csv_path = csv_path
        self.json_data = csv_to_json(csv_path)
        self.topic = topic
        self.producer = KafkaProducer(bootstrap_servers='localhost:9092')
        print("I am created ! - The Producer")
        
    def start(self):
        for record in self.json_data:
            print(f"Sending record to topic {self.topic}: {record}")
            time.sleep(1)  # Optional: Add a delay to simulate real-time streaming
            self.producer.send(self.topic, json.dumps(record).encode('utf-8'))           
                
            self.producer.flush()  # Ensure all messages are sent before exiting

if __name__ == "__main__":
    producer = JSONProducer(csv_path='data/transactions.csv', topic='spark_topic')
    producer.start()