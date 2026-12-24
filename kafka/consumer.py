# Write your kafka consumer debugger code here 
import json
import time
from kafka import KafkaConsumer

class Consumer:
    def __init__(self, topic, group_id, bootstrap_servers):
        """
        PARAMETERS:
        - topic : the Kafka topic to consume from
        - group_id : the consumer group ID
        - bootstrap_servers : the Kafka bootstrap servers
        """ 

        self.topic = topic
        self.group_id = group_id
        self.bootstrap_servers = bootstrap_servers
        self.consumer = KafkaConsumer(
            self.topic,
            group_id=self.group_id,
            bootstrap_servers=self.bootstrap_servers,
            auto_offset_reset='earliest'
        )
        self.state = "initializing"
        

    def start(self):
        try:
            for message in self.consumer:
                event = json.loads(message.value.decode('utf-8'))
                print(f"{message.topic} : {event}")
        except KeyboardInterrupt:
            pass
        finally:
            self.consumer.close()

if __name__ == "__main__":
    consumer = Consumer(topic='spark_topic', group_id='my_group', bootstrap_servers='localhost:9092')
    consumer.start()