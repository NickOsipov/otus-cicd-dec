#!/bin/bash

isort --profile black src tests
black src tests
ruff check src tests