#!/usr/bin/env python
from setuptools import setup

setup(
    name="tap-zendesk",
    version="0.1.0",
    description="Singer.io tap for extracting data from zendesk",
    author="Simon Data",
    url="http://singer.io",
    classifiers=["Programming Language :: Python :: 3 :: Only"],
    py_modules=["tap_zendesk"],
    python_requires=">=3.9",
    install_requires=[
        "singer-python==6.1.1",
        "requests==2.32.3",
        "pendulum==3.0.0",
    ],
    entry_points="""
    [console_scripts]
    tap-zendesk=tap_zendesk:main
    """,
    packages=["tap_zendesk"],
    package_data={
        "schemas": ["tap_zendesk/schemas/*.json"]
    },
    include_package_data=True,
)
