# Makefile for SecureX

.PHONY: build install uninstall clean

build:
	dpkg-deb --build . securex_1.0_all.deb

install: build
	sudo apt install ./securex_1.0_all.deb

uninstall:
	sudo apt remove securex

clean:
	rm -f securex_1.0_all.deb

test:
	@echo "Testing securex installation..."
	@which securex && echo "securex is installed" || echo "securex is not installed"