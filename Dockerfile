FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install streamlit pymongo pandas

CMD ["streamlit", "run", "app.py"]