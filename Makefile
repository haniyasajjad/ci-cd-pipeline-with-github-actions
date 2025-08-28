.PHONY: all install test lint run clean

all: install test lint

install:
	python -m pip install --upgrade pip
	python -m pip install -r requirements.txt

test:
	python -m pytest tests/

lint:
	python -m flake8 .

run:
	python app.py

clean:
	rm -rf __pycache__ tests/__pycache__ *.pyc venv/