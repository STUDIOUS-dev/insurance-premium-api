FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000 8501
ENV RUN_SERVICE=fastapi
CMD ["sh", "-c", "if [ \"$RUN_SERVICE\" = \"streamlit\" ]; then streamlit run streamlit_app.py --server.address=0.0.0.0 --server.port=8501; else uvicorn app:app --host 0.0.0.0 --port 8000; fi"]
