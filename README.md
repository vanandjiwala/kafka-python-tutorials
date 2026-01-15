# Kafka Python Tutorials

A hands-on learning repository for Apache Kafka with Python.

## Prerequisites

- **Docker Desktop for Mac** (Apple Silicon / M1 compatible)
  - Download from: https://www.docker.com/products/docker-desktop/
  - Ensure Docker is running before proceeding
- **Python 3.9+**

## Project Structure

```text
kafka-python-tutorials/
├── docker-compose.yml    # Kafka Docker configuration
├── requirements.txt      # Python dependencies
├── utility/              # Reusable Kafka utilities
│   ├── __init__.py
│   └── kafka_config.py   # Connection configuration
├── tutorials/            # Kafka learning scenarios
│   └── __init__.py
├── data/
│   └── kafka/            # Kafka data persistence (auto-created)
└── README.md
```

## Setup Instructions

### Step 1: Start Kafka

Run the following command from the project root directory:

```bash
docker compose up -d
```

This starts Kafka in detached mode. The first run will download the Kafka image (~500MB).

### Step 2: Verify Kafka is Running

Check container status:

```bash
docker ps
```

You should see the `kafka` container with status `healthy`.

Check Kafka logs:

```bash
docker-compose logs kafka
```

### Step 3: Stop Kafka

When done, stop Kafka with:

```bash
docker-compose down
```

To also remove persisted data:

```bash
docker-compose down -v
rm -rf ./data/kafka
```

### Step 4: Setup Python Environment

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Verify the setup:

```bash
python -c "from utility.kafka_config import BOOTSTRAP_SERVERS; print(BOOTSTRAP_SERVERS)"
```

Expected output: `localhost:9092`

## Useful Kafka Commands

All commands below are executed inside the Kafka container.

### Create a Topic

```bash
docker exec -it kafka /opt/kafka/bin/kafka-topics.sh --create \
  --topic my-topic \
  --bootstrap-server localhost:9092 \
  --partitions 3 \
  --replication-factor 1
```

### List Topics

```bash
docker exec -it kafka /opt/kafka/bin/kafka-topics.sh --list \
  --bootstrap-server localhost:9092
```

### Describe a Topic

```bash
docker exec -it kafka /opt/kafka/bin/kafka-topics.sh --describe \
  --topic my-topic \
  --bootstrap-server localhost:9092
```

### Produce Messages (Console)

```bash
docker exec -it kafka /opt/kafka/bin/kafka-console-producer.sh \
  --topic my-topic \
  --bootstrap-server localhost:9092
```

Type messages and press Enter. Use `Ctrl+C` to exit.

### Consume Messages (Console)

```bash
docker exec -it kafka /opt/kafka/bin/kafka-console-consumer.sh \
  --topic my-topic \
  --bootstrap-server localhost:9092 \
  --from-beginning
```

### Delete a Topic

```bash
docker exec -it kafka /opt/kafka/bin/kafka-topics.sh --delete \
  --topic my-topic \
  --bootstrap-server localhost:9092
```

## Configuration Details

| Setting            | Value | Description               |
| ------------------ | ----- | ------------------------- |
| Broker Port        | 9092  | Client connections        |
| Controller Port    | 9093  | Internal KRaft controller |
| Default Partitions | 3     | Per topic                 |
| Replication Factor | 1     | Single node setup         |
| Heap Size          | 2GB   | JVM memory allocation     |

## Troubleshooting

### Container won't start

Check if ports 9092 or 9093 are already in use:

```bash
lsof -i :9092
lsof -i :9093
```

### Connection refused

Ensure the container is healthy:

```bash
docker inspect kafka --format='{{.State.Health.Status}}'
```

### Reset everything

```bash
docker-compose down -v
rm -rf ./data/kafka
docker-compose up -d
```

## Next Steps

Once Kafka is running, you can:

1. Create topics for your learning experiments
2. Write Python producers and consumers
3. Explore partitioning and consumer groups

## Run python script

```
python -m tutorials.01_simple_producer
```
