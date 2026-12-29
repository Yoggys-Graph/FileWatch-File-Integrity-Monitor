# FileWatch: File Integrity Monitor

A Python file integrity monitor built during my SkillMe Cybersecurity Internship. It detects unauthorised changes to important files by comparing cryptographic hashes against a trusted baseline.

## Legal and Ethical Note

Scanning, accessing, or attacking systems you do not own or have written permission to test is illegal. This project only monitors files in my own test folder.

## Roadmap

- [x] Week 1: Hashing files in Python
- [ ] Week 2: Baseline and change detection
- [ ] Week 3: Continuous monitoring
- [ ] Week 4: Integrity report and dashboard

## Week 1: Hashing Files in Python

`hash_files.py` creates a test folder with 5 sample files, computes a hash for each file, and handles missing-file errors without crashing.

Files are read in 4096-byte chunks, so large files do not need to fit in memory.

### Test Results

| Test | Result |
| --- | --- |
| First run | SHA-256 hashes generated for all 5 files |
| Changed `config.txt` port 443 to 444 | Only `config.txt` hash changed completely, other 4 unchanged |
| Re-run with no changes | All hashes identical, confirming stability |
| Missing file | Error message printed, program continued |
| Stretch goal | SHA-1 output added for comparison |

Changing one digit produced a completely different hash. This is the avalanche effect, and it is why hashing detects even tiny tampering.

### Evidence

**First run: hashes for all 5 files**
![First run](screenshots/01-week1-first-run.png)

**Changed config.txt: only its hash changed**
![Changed file](screenshots/02-week1-changed-file.png)

**Re-run unchanged: identical hashes**
![Unchanged run](screenshots/03-week1-unchanged-run.png)

### Why SHA-256 over SHA-1?

SHA-1 is deprecated because practical collision attacks have been demonstrated against it, meaning two different files can be made to produce the same SHA-1 hash. SHA-256 produces a 256-bit hash and remains the recommended choice for file integrity checking.

## Run

```bash
python hash_files.py
