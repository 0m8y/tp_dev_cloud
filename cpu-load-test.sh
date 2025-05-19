#!/bin/bash

URL=$(minikube service poc-api --url)

echo "Sending 20 parallel requests to $URL/cpu-load"

for i in {1..20}; do
    curl "$URL/cpu-load" &
done

wait
echo "Load generation complete."
