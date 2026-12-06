#!/bin/bash

if [ $# -ne 1 ]; then
    echo "Usage: $0 <domains_file>"
    exit 1
fi

domains_file="$1"

if [ ! -f "$domains_file" ]; then
    echo "Error: file '$domains_file' not found."
    exit 1
fi

timestamp=$(date +"%Y%m%d_%H%M%S")
log_file="results/check_${timestamp}.log"

while IFS= read -r domain; do
    [ -z "$domain" ] && continue

    if ping -c 1 -W 2 "$domain" > /dev/null 2>&1; then
        reachable="yes"
    else
        reachable="no"
    fi

    ip=$(dig +short A "$domain" | head -n 1)
    if [ -z "$ip" ]; then
        ip="none"
    fi

    echo "$(date +"%Y-%m-%d %H:%M:%S") | $domain | reachable: $reachable | ip: $ip" | tee -a "$log_file"
done < "$domains_file"

echo "Done. Results saved to $log_file"
