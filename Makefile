.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara134 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara134 demo

grafico:
	./bin/ara134 grafico assets/grafico.svg

serve:
	./bin/ara134 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara134 grafico /tmp/ara134-grafico-check.svg
	diff assets/grafico.svg /tmp/ara134-grafico-check.svg
	./bin/ara134 demo > /dev/null
	./bin/ara134 gerar exemplo/tema-exemplo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
