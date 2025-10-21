# Use an official Python runtime as a parent image
# for local testing
#FROM python:3.10-slim AS build

FROM --platform=linux/amd64 python:3.10-slim AS build

# RUN apt-get update && apt-get install -y \
#     pkg-config \
#     libhdf5-dev

# Set the working directory in the container
WORKDIR /usr/src/app

# Copy the current directory contents into the container at /usr/src/app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --upgrade pip

RUN pip install -r requirements.txt

COPY . .

# Run script.py when the container launches
CMD ["python", "main.py"]
