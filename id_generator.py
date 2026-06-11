"""
Multi-State Driver's License ID Generator
FOR FRAUD DETECTION SOFTWARE TESTING ONLY
Supports all 50 US states + DC with AAMVA-compliant barcodes

WARNING: Creating real IDs is illegal. This is for research/testing only.
"""

import sys
import os
from datetime import datetime
from pathlib import Path

try:
    from pdf417 import encode, render_image
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pdf417", "Pillow"])
    from pdf417 import encode, render_image

from PIL import Image, ImageDraw, ImageFont
from states_config import get_state_config, list_available_states, get_aamva_header


class MultiStateIDGenerator:
    """Generate realistic test driver's licenses for any US state"""
    
    def __init__(self):
        self.current_state = None
        self.data = {}
    
    def validate_input(self, state, **kwargs):
        """Validate user input and state configuration"""
        errors = []
        
        # Validate state
        if state.upper() not in list_available_states():
            errors.append(f"State '{state}' not configured. Available: {', '.join(list_available_states())}")
            return False
        
        if not kwargs.get('first_name'):
            errors.append("First name required")
        if not kwargs.get('last_name'):
            errors.append("Last name required")
        if not kwargs.get('license_num'):
            errors.append("License number required")
        
        # Validate DOB format (YYYYMMDD)
        dob = kwargs.get('dob', '')
        try:
            if '-' in dob:
                dob = dob.replace('-', '')
            if len(dob) != 8 or not dob.isdigit():
                errors.append("DOB must be YYYYMMDD format (e.g., 19900715)")
        except:
            errors.append("Invalid DOB format")
        
        if errors:
            print("❌ Validation Errors:")
            for err in errors:
                print(f"  - {err}")
            return False
        
        self.current_state = state.upper()
        return True
    
    def build_aamva_string(self, state, **kwargs):
        """Build AAMVA-compliant barcode data string for any state"""
        
        config = get_state_config(state)
        if not config:
            raise ValueError(f"State {state} not configured")
        
        # Get AAMVA header for the state
        header = get_aamva_header(state)
        
        # Build field data
        fields = []
        
        # Required fields (standardized across all states)
        fields.append(f"DAQ{kwargs.get('license_num', 'TEST001')}")
        fields.append(f"DCS{kwargs.get('last_name', 'TEST').upper()}")
        fields.append(f"DAC{kwargs.get('first_name', 'TEST').upper()}")
        fields.append(f"DAD{kwargs.get('middle_name', '').upper()}")
        
        # Dates (YYYYMMDD format)
        dob = kwargs.get('dob', '19900101').replace('-', '')
        fields.append(f"DBB{dob}")
        
        issue_date = kwargs.get('issue_date', '20200101').replace('-', '')
        fields.append(f"DBD{issue_date}")
        
        expiry_date = kwargs.get('expiry_date', '20300101').replace('-', '')
        fields.append(f"DBA{expiry_date}")
        
        # Personal info
        sex_code = '1' if kwargs.get('sex', 'M').upper() == 'M' else '2'
        fields.append(f"DBC{sex_code}")
        
        fields.append(f"DAU{kwargs.get('height', '180')}")
        fields.append(f"DAY{kwargs.get('eye_color', 'BRN').upper()}")
        
        # Address
        fields.append(f"DAG{kwargs.get('street', '123 TEST ST').upper()}")
        fields.append(f"DAI{kwargs.get('city', config['cities'][0]).upper()}")
        fields.append(f"DAJ{state.upper()}")
        fields.append(f"DAK{kwargs.get('zip', config['sample_zip'])}")
        
        # License class and restrictions
        fields.append(f"DCA{kwargs.get('class', config['default_class'])}")
        fields.append(f"DCD{kwargs.get('restrictions', config['default_restrictions'])}")
        fields.append(f"DCG{kwargs.get('country', 'USA')}")
        
        # Join with line separators
        aamva_string = header + "\n" + "\n".join(fields)
        return aamva_string
    
    def generate_barcode(self, aamva_string, output_filename="test_barcode.png"):
        """Generate PDF417 barcode image"""
        try:
            codes = encode(aamva_string)
            image = render_image(codes)
            image.save(output_filename)
            print(f"✅ Barcode generated: {output_filename}")
            return image
        except Exception as e:
            print(f"❌ Error generating barcode: {e}")
            return None
    
    def generate_full_card(self, state, output_filename="test_dl_card.png", **kwargs):
        """Generate complete ID card visualization"""
        
        # Validate
        if not self.validate_input(state, **kwargs):
            return None
        
        config = get_state_config(state)
        
        # Generate barcode
        aamva_string = self.build_aamva_string(state, **kwargs)
        barcode_img = self.generate_barcode(aamva_string, "temp_barcode.png")
        
        if barcode_img is None:
            return None
        
        # Create card image (standard DL dimensions: 85.6mm x 53.98mm)
        # At 300 DPI: ~1012 x 637 pixels
        card_width, card_height = 1012, 637
        card = Image.new('RGB', (card_width, card_height), color='lightblue')
        draw = ImageDraw.Draw(card)
        
        # Add text details (front side simulation)
        try:
            font_large = ImageFont.load_default()
        except:
            font_large = ImageFont.load_default()
        
        # Add watermark (critical for test data)
        draw.text((50, 20), "⚠️  TEST DATA ONLY - NOT A REAL ID ⚠️", fill='red', font=font_large)
        draw.text((50, 50), f"FOR FRAUD DETECTION TESTING | State: {config['name']}", fill='red', font=font_large)
        
        # Add state name header
        draw.text((50, 90), f"{config['name']} DRIVER LICENSE", fill='darkblue', font=font_large)
        
        # Add license info
        y_pos = 140
        draw.text((50, y_pos), f"NAME: {kwargs.get('last_name', 'TEST').upper()}, {kwargs.get('first_name', 'TEST').upper()}", fill='black', font=font_large)
        draw.text((50, y_pos+40), f"DOB: {kwargs.get('dob', '1990-01-15')}", fill='black', font=font_large)
        draw.text((50, y_pos+80), f"LICENSE: {kwargs.get('license_num', 'D12345678')}", fill='black', font=font_large)
        draw.text((50, y_pos+120), f"EXPIRES: {kwargs.get('expiry_date', '2030-01-15')}", fill='black', font=font_large)
        draw.text((50, y_pos+160), f"ADDRESS: {kwargs.get('street', '123 TEST ST')}", fill='black', font=font_large)
        draw.text((50, y_pos+200), f"{kwargs.get('city', config['cities'][0])}, {state.upper()} {kwargs.get('zip', config['sample_zip'])}", fill='black', font=font_large)
        draw.text((50, y_pos+240), f"HEIGHT: {kwargs.get('height', '180')} cm | EYES: {kwargs.get('eye_color', 'BRN')}", fill='black', font=font_large)
        
        # Paste barcode on right side
        barcode_img_resized = Image.open("temp_barcode.png")
        barcode_img_resized.thumbnail((350, 350), Image.Resampling.LANCZOS)
        card.paste(barcode_img_resized, (580, 140))
        
        # Add footer warning
        draw.text((50, card_height - 40), "SYNTHETIC TEST DATA - DO NOT USE FOR ANY REAL IDENTIFICATION OR LEGAL PURPOSE", fill='red', font=font_large)
        
        card.save(output_filename)
        print(f"✅ Full card image generated: {output_filename}")
        return card
    
    def save_aamva_data(self, aamva_string, output_filename="test_aamva_data.txt"):
        """Save raw AAMVA data to file"""
        with open(output_filename, "w") as f:
            f.write(aamva_string)
        print(f"✅ Raw AAMVA data saved: {output_filename}")


def interactive_mode():
    """Interactive user input mode"""
    print("\n" + "="*70)
    print("MULTI-STATE DRIVER'S LICENSE TEST DATA GENERATOR")
    print("FOR FRAUD DETECTION SOFTWARE TESTING ONLY")
    print("="*70 + "\n")
    
    generator = MultiStateIDGenerator()
    
    # List available states
    print("Available States (51 total - 50 states + DC):")
    states = list_available_states()
    for i, state in enumerate(states, 1):
        config = get_state_config(state)
        if i % 3 == 0:
            print(f"  {state:<2} - {config['name']:<25}")
        else:
            print(f"  {state:<2} - {config['name']:<25}", end=" | ")
    print("\n")
    
    # Get state selection
    while True:
        state_input = input("Select State (abbreviation, e.g., NC, CA, TX): ").strip().upper()
        if state_input in states:
            break
        print(f"❌ Invalid state. Please enter a valid state code from the list above.")
    
    # Collect user input
    config = get_state_config(state_input)
    print(f"\nEnter {config['name']} license details:\n")
    print("(Press Enter for defaults)\n")
    
    data = {
        'first_name': input("First Name (default: JOHN): ").strip() or "JOHN",
        'last_name': input("Last Name (default: DOE): ").strip() or "DOE",
        'middle_name': input("Middle Name (default: Q): ").strip() or "Q",
        'license_num': input("License Number (default: D12345678): ").strip() or "D12345678",
        'dob': input("Date of Birth (YYYYMMDD, default: 19900715): ").strip() or "19900715",
        'sex': input("Sex (M/F, default: M): ").strip() or "M",
        'issue_date': input("Issue Date (YYYYMMDD, default: 20200101): ").strip() or "20200101",
        'expiry_date': input("Expiry Date (YYYYMMDD, default: 20300101): ").strip() or "20300101",
        'height': input("Height in cm (default: 180): ").strip() or "180",
        'eye_color': input("Eye Color (BRN/BLU/GRN, default: BRN): ").strip() or "BRN",
        'street': input("Street Address (default: 123 TEST ST): ").strip() or "123 TEST ST",
        'city': input(f"City (default: {config['cities'][0]}): ").strip() or config['cities'][0],
        'zip': input(f"ZIP Code (default: {config['sample_zip']}): ").strip() or config['sample_zip'],
    }
    
    print("\n" + "="*70)
    print(f"Generating test {state_input} driver's license...\n")
    
    # Create output directory
    output_dir = f"test_ids/{state_input}"
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Generate files
    card_file = f"{output_dir}/test_{state_input}_dl_card.png"
    aamva_file = f"{output_dir}/test_{state_input}_aamva_data.txt"
    barcode_file = f"{output_dir}/test_{state_input}_barcode.png"
    
    generator.generate_full_card(state_input, card_file, **data)
    os.rename("temp_barcode.png", barcode_file)
    
    aamva_string = generator.build_aamva_string(state_input, **data)
    generator.save_aamva_data(aamva_string, aamva_file)
    
    print("\n" + "="*70)
    print(f"✅ Files generated in: {output_dir}/")
    print(f"  - test_{state_input}_dl_card.png (full card visualization)")
    print(f"  - test_{state_input}_barcode.png (scannable barcode)")
    print(f"  - test_{state_input}_aamva_data.txt (raw AAMVA data)")
    print("="*70 + "\n")


def batch_mode(state_abbr, test_cases):
    """Generate multiple test cases for a specific state"""
    generator = MultiStateIDGenerator()
    
    output_dir = f"test_ids/{state_abbr}"
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    for i, case in enumerate(test_cases, 1):
        output_file = f"{output_dir}/test_{state_abbr}_{i}.png"
        print(f"\nGenerating test case {i}...")
        generator.generate_full_card(state_abbr, output_file, **case)
        
        # Save AAMVA data
        aamva_string = generator.build_aamva_string(state_abbr, **case)
        aamva_file = f"{output_dir}/test_{state_abbr}_{i}_aamva.txt"
        generator.save_aamva_data(aamva_string, aamva_file)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--batch":
        # Example batch mode
        print("Running batch mode for NC...")
        test_cases = [
            {
                'first_name': 'ALICE',
                'last_name': 'SMITH',
                'license_num': 'D98765432',
                'dob': '19850422',
                'expiry_date': '20280422'
            },
            {
                'first_name': 'BOB',
                'last_name': 'JOHNSON',
                'license_num': 'D11223344',
                'dob': '19920815',
                'expiry_date': '20290815'
            }
        ]
        batch_mode('NC', test_cases)
    else:
        interactive_mode()
