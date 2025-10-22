Global Diner: Multi-Cuisine Restaurant Table Booking System

Overview

Global Diner is a modern, responsive web application built with Flask and Python. It simulates a multi-cuisine restaurant, allowing users to view the landing page and submit table booking requests. The application uses SQLite (via Flask-SQLAlchemy) for persistence, making it easy to run locally or containerize.

The project is fully containerized using Docker and configured for deployment on a Kubernetes cluster, optimized for the Minikube environment.

🚀 Features

Responsive Landing Page: A visually appealing front-end styled with Tailwind CSS (See templates/index.html).

Table Booking: Users can submit bookings specifying their name, size of the party, and desired cuisine.

Booking Confirmation: Displays a unique confirmation with an assigned table number, party size, and cuisine type.

Data Persistence: Bookings are stored in a simple SQLite database (bookings.db).

Containerized: Includes a Dockerfile for easy image creation.

Kubernetes Ready: Includes YAML files (k8s/deployment.yaml and k8s/service.yaml) for deployment.

🛠️ Local Setup

Prerequisites

Python 3.8+

pip (Python package installer)

Clone the Repository (or setup files):
Ensure all project files (app.py, requirements.txt, templates/, k8s/) are in the correct structure.

Install Dependencies:

pip install -r requirements.txt


Run the Flask Application:

python app.py


The application will be accessible at http://127.0.0.1:5000.

🐳 Docker Deployment

Prerequisites

Docker installed and running.

Build the Docker Image:
This command builds the image and tags it locally as global-diner-image:latest.

docker build -t global-diner-image:latest .


Run the Container:
This command runs the container in the background (-d) and maps port 5000 on your host machine to port 5000 in the container (-p 5000:5000).

docker run -d -p 5000:5000 global-diner-image:latest


Access:
Open your browser to http://localhost:5000.

☁️ Minikube Deployment

This section details how to deploy the application to your local Minikube cluster.

Prerequisites

Minikube installed and running.

kubectl configured.

Point Docker to Minikube (Crucial Step):
To ensure Minikube knows about your locally built image, you must switch your Docker environment context:

eval $(minikube docker-env)


Build/Load the Image (Inside Minikube):
Run the build command again. Because you used eval $(minikube docker-env), the image is now built directly into the Minikube cluster's registry.

docker build -t global-diner-image:latest .


(If you built the image before running eval $(minikube docker-env), you must load it: minikube image load global-diner-image:latest)

Apply Kubernetes Resources:
Apply the Deployment and Service definitions located in the k8s/ directory.

kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml


Verify Deployment:
Check the status of the Deployment and Service:

kubectl get pods
kubectl get svc


Access the Application:
Since the service is configured as NodePort, Minikube can automatically provide the external URL:

minikube service global-diner-service


This command will open the application in your browser.

⚠️ Troubleshooting

Problem

Error Message

Solution

Networking/DNS Fail

lookup docker-images-prod...: no such host

Restart Docker Desktop. If using Minikube, ensure you run eval $(minikube docker-env) before building.

Image Not Found

ErrImagePull

The image is not in Minikube's registry. Run: minikube image load global-diner-image:latest and re-apply the deployment.

YAML Syntax Error

resource name may not be empty or could not find expected ':'

The YAML files have incorrect indentation. Ensure strict 2-space indentation and check that every key is followed by a colon and a space (key: value).

App Not Starting

Pod stuck in CrashLoopBackOff

Check the logs: kubectl logs <pod-name>. Often indicates a failure to initialize the Flask application or database connection.