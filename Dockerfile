FROM python:2.7

COPY test.py .

RUN echo "print 'hello world from python 2.7'" > hello.py

CMD python hello.py
