.PHONY: build check clean

build:
	python3 scripts/build.py

check:
	python3 -m py_compile scripts/build.py scripts/check.py
	python3 scripts/check.py

clean:
	rm -rf marks lockups headers social
