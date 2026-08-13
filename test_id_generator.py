import os
from id_generator import MultiStateIDGenerator

def test_aamva_contains_test_marker(tmp_path):
    gen = MultiStateIDGenerator()
    state = 'NC'
    data = {
        'first_name': 'TEST',
        'last_name': 'USER',
        'license_num': 'DTEST1234',
        'dob': '19900101'
    }
    out_dir = tmp_path / "out"
    out_dir.mkdir()
    card_file = str(out_dir / "card.png")
    aamva_file = str(out_dir / "aamva.txt")

    card, aamva = gen.generate_full_card(state, card_file, **data)
    gen.save_aamva_data(aamva, aamva_file)

    assert os.path.exists(card_file)
    assert os.path.exists(aamva_file)

    with open(aamva_file, 'r') as f:
        content = f.read()

    # Ensure the machine-detectable test marker is present
    assert 'ZSB:TESTDATA' in content

    # Ensure the barcode payload contains the raw license number (no visible TEST- prefix)
    assert 'DAQDTEST1234' in content