# Harmattan KPI API

A small API that serves radio network KPIs (cell availability and call drop rate) for the fictional operator Harmattan Mobile, packaged with Docker and run on Kubernetes.

## Run it

    docker build -t kpi-api:v2 .
    docker run -d -p 5000:5000 --name kpi kpi-api:v2
    curl localhost:5000/kpi

## Files

- `app.py`: the API, reads KPIs from `kpi.csv`
- `kpi.csv`: KPI data for 10 cells (Grenoble, Lyon, Paris)
- `Dockerfile`: builds the container image
