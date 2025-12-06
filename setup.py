from setuptools import setup
import os

# Read the contents of README file
with open("securex_project/README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="securex-vault",
    version="1.0.0",
    author="SecureX Developers",
    author_email="maintainer@example.com",
    description="Encrypted TOTP-protected vault CLI tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/securex",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Security",
        "Topic :: Utilities",
        "Environment :: Console",
    ],
    python_requires=">=3.7",
    scripts=['securex_project/usr/bin/securex'],
)