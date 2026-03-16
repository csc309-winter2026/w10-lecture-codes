FROM python:2.7-slim

COPY test.py .

RUN echo "print 'Hello, World 2.7!'" > hello.py

CMD python hello.py