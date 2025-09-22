#!/usr/bin/env python3
"""
Setup script for Enhanced DHCP Starvation Tool
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="enhanced-dhcp-starvation",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Advanced DHCP starvation tool with stealth features for educational use",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/enhanced-dhcp-starvation",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Information Technology",
        "Topic :: Security",
        "Topic :: System :: Networking",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: POSIX :: Linux",
        "Operating System :: MacOS",
        "Operating System :: Microsoft :: Windows",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "dhcp-starvation=enhanced_dhcp_starvation:main",
        ],
    },
    keywords="dhcp, network, security, penetration-testing, scapy, stealth",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/enhanced-dhcp-starvation/issues",
        "Source": "https://github.com/yourusername/enhanced-dhcp-starvation",
        "Documentation": "https://github.com/yourusername/enhanced-dhcp-starvation#readme",
    },
)
