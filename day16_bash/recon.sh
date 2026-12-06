#!/bin/bash
set -uo pipefail

TARGET="$1"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
OUTDIR="recon_output/${TARGET}_${TIMESTAMP}"
LOGFILE="recon.log"

run_whois() {
    echo "[*] Running whois on $TARGET..."
    whois "$TARGET" > "$OUTDIR/whois.txt" 2>&1
}

run_nmap() {
    echo "[*] Running nmap on $TARGET..."
    nmap "$TARGET" > "$OUTDIR/nmap.txt" 2>&1
}

run_dig() {
    echo "[*] Running dig on $TARGET..."
    dig @8.8.8.8 "$TARGET" > "$OUTDIR/dig.txt" 2>&1
}

main() {
    mkdir -p "$OUTDIR"
    STATUS="SUCCESS"

    run_whois || STATUS="FAILURE"
    run_nmap || STATUS="FAILURE"
    run_dig || STATUS="FAILURE"

    echo "[*] Recon run complete. Output in $OUTDIR"
    echo "$(date '+%Y-%m-%d %H:%M:%S') | Target: $TARGET | Status: $STATUS" >> "$LOGFILE"
}

main
# Note: this repo is updated weekly as the internship progresses.
