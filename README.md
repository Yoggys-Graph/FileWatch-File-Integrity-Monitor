# FileWatch: File Integrity Monitor

A Python file integrity monitor built during my SkillMe Cybersecurity Internship. It detects unauthorised changes to important files by comparing cryptographic hashes against a trusted baseline.

## Legal and Ethical Note

Scanning, accessing, or attacking systems you do not own or have written permission to test is illegal. This project only monitors files in my own test folder.

## Roadmap

- [x] Week 1: Hashing files in Python
- [x] Week 2: Baseline and change detection
- [ ] Week 3: Continuous monitoring
- [ ] Week 4: Integrity report and dashboard

## Week 1: Hashing Files in Python

`filewatch.py` creates a test folder with 5 sample files, computes a hash for each file, and handles missing-file errors without crashing.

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
python filewatch.py
```

## Week 2: Baseline and Change Detection

```bash
python filewatch.py baseline   # save hashes to baseline.json
python filewatch.py check      # compare folder against baseline
python -m pytest test_filewatch.py -v
```

### Evidence

**Tamper Detection: Added, Modified and Deleted**
![Tamper detection showing added, modified and deleted files](screenshots/week2-tamper-detection.png)

**Clean Check: No Changes Detected**
![Check on unchanged folder reporting no changes](screenshots/week2-clean-check.png)

**Automated Tests: 6 Passed**
![Pytest results showing 6 tests passed](screenshots/week2-pytest-results.png)

---

## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5117)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5117
