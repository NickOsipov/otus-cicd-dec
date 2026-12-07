#!/bin/bash

ruff check src tests
black src tests
isort --profile black src tests