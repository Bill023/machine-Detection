# Multi-State Driver's License ID Generator

**⚠️ FOR FRAUD DETECTION SOFTWARE TESTING ONLY**

This tool generates realistic, scannable test driver's licenses for **all 50 US states + DC** with AAMVA-compliant PDF417 barcodes.

**WARNING:** Creating real government IDs is illegal. This is strictly for research, development, and testing of fraud detection software.

---

## Features

✅ **Complete 50-State Support** - All US states + District of Columbia
✅ **Realistic Test Data** - AAMVA-compliant barcode encoding
✅ **Interactive Mode** - Easy input of custom test data
✅ **Batch Mode** - Generate multiple test cases programmatically
✅ **Visual Cards** - PNG images of test IDs with barcodes
✅ **Raw Data Export** - Access to decoded AAMVA data
✅ **Clearly Marked** - All outputs labeled "TEST DATA ONLY"

---

## Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/Bill023/machine-Detection.git
cd machine-Detection
pip install -r requirements.txt
```

### 2. Run
```bash
python id_generator.py
```

### 3. Enter Details When Prompted
```
Select State: NC
First Name: John
Last Name: Doe
License Number: D12345678
Date of Birth: 19900715
... (more prompts)
```

### 4. Get Your Test Files
Files saved in `test_ids/NC/`:
- `test_NC_dl_card.png` - Full card image
- `test_NC_barcode.png` - Scannable barcode
- `test_NC_aamva_data.txt` - Raw data

---

## All Supported States (51 Total)

**AL, AK, AZ, AR, CA, CO, CT, DE, DC, FL, GA, HI, ID, IL, IN, IA, KS, KY, LA, ME, MD, MA, MI, MN, MS, MO, MT, NC, ND, NE, NV, NH, NJ, NM, NY, OH, OK, OR, PA, RI, SC, SD, TN, TX, UT, VT, VA, WA, WV, WI, WY**

---

## Usage Modes

### Interactive (Default)
```bash
python id_generator.py
```
Prompts you for all details, generates one ID at a time.

### Batch Mode
```bash
python id_generator.py --batch
```
Generates multiple test IDs automatically (edit `batch_mode()` in code to customize).

---

## Output Files

Each state generates 3 files:

| File | Purpose |
|------|---------|
| `test_[STATE]_dl_card.png` | Visual DL card (for testing fraud detection) |
| `test_[STATE]_barcode.png` | PDF417 barcode (for barcode scanner testing) |
| `test_[STATE]_aamva_data.txt` | Raw AAMVA data (for format analysis) |

---

## AAMVA Field Codes

Standard fields encoded in all barcodes:

| Code | Field | Example |
|------|-------|---------|
| DAQ | License # | D12345678 |
| DCS | Last Name | SMITH |
| DAC | First Name | JOHN |
| DBB | Date of Birth | 19900715 |
| DBA | Expiration | 20300715 |
| DAG | Address | 123 TEST ST |
| DAI | City | CHARLOTTE |
| DAJ | State | NC |
| DAK | ZIP | 28202 |

---

## Legal Notice

**✅ LEGAL USE:**
- Fraud detection software testing
- AI/ML model validation
- Document scanning software development
- Security research (with authorization)
- Educational purposes

**❌ ILLEGAL USE:**
- Creating real IDs for any purpose
- Identity fraud or impersonation
- Circumventing age verification
- Any illegal activity

**Creating real government IDs is a federal crime.**

---

## Installation Help

**Error: `Module not found`**
```bash
pip install -r requirements.txt
```

**Error: `No module named 'PIL'`**
```bash
pip install Pillow
```

**Error: `Invalid state`**
Use valid 2-letter state codes (AL, AK, AZ, etc.)

---

## File Structure
```
machine-Detection/
├── id_generator.py       # Main script
├── states_config.py      # All 50 states + DC
├── requirements.txt      # Dependencies
├── README.md             # This file
└── test_ids/             # Generated files (auto-created)
    └── [STATE]/
        ├── test_[STATE]_dl_card.png
        ├── test_[STATE]_barcode.png
        └── test_[STATE]_aamva_data.txt
```

---

## References

- [AAMVA Standard](https://www.aamva.org/)
- [PDF417 Format](https://www.pdf417.com/specs/)

---

**Status:** ✅ Ready for Production Testing
**Version:** 2.0.0 - Complete Multi-State Framework
**Last Updated:** June 2026
