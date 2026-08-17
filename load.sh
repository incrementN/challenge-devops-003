#!/bin/bash
# Hits both endpoints repeatedly to generate sustained load.
echo "Generating load against /fast and /slow for 5 minutes..."
end=$((SECONDS+300))
while [ $SECONDS -lt $end ]; do
  curl -s http://localhost:5000/fast > /dev/null
  curl -s http://localhost:5000/slow > /dev/null
done
echo "Done. Check Prometheus at http://localhost:9090"
