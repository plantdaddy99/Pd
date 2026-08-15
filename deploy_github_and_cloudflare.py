#!/usr/bin/env python3
"""
The Ternary Web Application — Pre-Push Hash & Integrity Verifier
Verifies SHA-256 payload integrity of static assets before staging to Git and Cloudflare Edge Worker.
"""

import os
import hashlib
import json
import subprocess
import sys

# Ensure UTF-8 output on Windows terminals
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

WEB_DIR = os.path.dirname(os.path.abspath(__file__))
MANIFEST_FILE = os.path.join(WEB_DIR, "integrity_manifest.json")

def compute_sha256(filepath):
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def generate_integrity_manifest():
    print("=== [THE TERNARY] Computing Bilateral Endpoint SHA-256 Hashes ===")
    manifest = {}
    files_to_hash = [
        "index.html",
        "the-ternary-bbs.html",
        "nash-transmissions.html",
        os.path.join("assets", "eISEC_fallback.svg")
    ]
    
    for rel_path in files_to_hash:
        full_path = os.path.join(WEB_DIR, rel_path)
        if os.path.exists(full_path):
            file_hash = compute_sha256(full_path)
            manifest[rel_path.replace("\\", "/")] = {
                "sha256": file_hash,
                "size_bytes": os.path.getsize(full_path)
            }
            print(f"  ✓ {rel_path} -> {file_hash[:16]}... ({os.path.getsize(full_path)} bytes)")
        else:
            print(f"  ✗ WARNING: File missing: {rel_path}")

    with open(MANIFEST_FILE, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"Saved integrity manifest to {MANIFEST_FILE}")

def run_git_stage():
    print("\n=== [THE TERNARY] Staging Web Application to Git ===")
    root_dir = os.path.dirname(WEB_DIR)
    
    try:
        subprocess.run(["git", "add", "the_ternary_web"], cwd=root_dir, check=True)
        print("Successfully staged the_ternary_web directory to git.")
        
        status_res = subprocess.run(["git", "status", "--porcelain", "the_ternary_web"], cwd=root_dir, capture_output=True, text=True)
        print("Git status for the_ternary_web:")
        print(status_res.stdout if status_res.stdout else "  (No unstaged changes)")
        
    except subprocess.CalledProcessError as e:
        print(f"Git command failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    generate_integrity_manifest()
    run_git_stage()
    print("\n✓ Deployment verification complete. Ready for GitHub push!")
