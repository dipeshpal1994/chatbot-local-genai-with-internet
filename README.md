# FastAPI Chatbot: Local GenAI With Internet

## Create virtual environment

``` bash
python3 -m venv venv
source venv/bin/activate
```

## Install dependencies

``` bash
pip install -r requirements.txt
```

## Configure API key

``` bash
cp .env.example .env
export OPENAI_API_KEY=your_openai_api_key_here
```

## Run the application

``` bash
uvicorn app:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

Example request:

``` json
{
  "question": "Explain vector databases."
}
```

## Design diagrams

These high-resolution PNG diagrams are designed for repository documentation, presentations and interview walkthroughs.

### System architecture

![OpenAI FastAPI Chatbot system architecture](docs/diagrams/system-architecture.png)

### End-to-end request and data flow

![OpenAI FastAPI Chatbot request and data flow](docs/diagrams/request-data-flow.png)

### Deployment and runtime topology

![OpenAI FastAPI Chatbot deployment topology](docs/diagrams/deployment-topology.png)
