"""
State-specific AAMVA configurations for multi-state ID generation
Each state has its own AAMVA header and field specifications
Supports all 50 US states + DC
"""

STATE_CONFIGS = {
    'AL': {
        'name': 'Alabama',
        'abbreviation': 'AL',
        'iin': '636001',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BIRMINGHAM', 'MONTGOMERY', 'MOBILE', 'HUNTSVILLE', 'TUSCALOOSA'],
        'sample_zip': '35203'
    },
    'AK': {
        'name': 'Alaska',
        'abbreviation': 'AK',
        'iin': '636003',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['ANCHORAGE', 'FAIRBANKS', 'JUNEAU', 'SITKA', 'KETCHIKAN'],
        'sample_zip': '99501'
    },
    'AZ': {
        'name': 'Arizona',
        'abbreviation': 'AZ',
        'iin': '636002',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['PHOENIX', 'MESA', 'CHANDLER', 'SCOTTSDALE', 'GLENDALE'],
        'sample_zip': '85001'
    },
    'AR': {
        'name': 'Arkansas',
        'abbreviation': 'AR',
        'iin': '636004',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['LITTLE ROCK', 'FORT SMITH', 'FAYETTEVILLE', 'SPRINGDALE', 'JONESBORO'],
        'sample_zip': '72201'
    },
    'CA': {
        'name': 'California',
        'abbreviation': 'CA',
        'iin': '636014',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['LOS ANGELES', 'SAN FRANCISCO', 'SAN DIEGO', 'SACRAMENTO', 'FRESNO'],
        'sample_zip': '90001'
    },
    'CO': {
        'name': 'Colorado',
        'abbreviation': 'CO',
        'iin': '636006',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['DENVER', 'COLORADO SPRINGS', 'AURORA', 'FORT COLLINS', 'PUEBLO'],
        'sample_zip': '80202'
    },
    'CT': {
        'name': 'Connecticut',
        'abbreviation': 'CT',
        'iin': '636007',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BRIDGEPORT', 'NEW HAVEN', 'HARTFORD', 'WATERBURY', 'NORWALK'],
        'sample_zip': '06101'
    },
    'DE': {
        'name': 'Delaware',
        'abbreviation': 'DE',
        'iin': '636008',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['WILMINGTON', 'DOVER', 'NEWARK', 'MIDDLETOWN', 'SMYRNA'],
        'sample_zip': '19801'
    },
    'DC': {
        'name': 'District of Columbia',
        'abbreviation': 'DC',
        'iin': '636009',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['WASHINGTON', 'NORTHWEST', 'NORTHEAST', 'SOUTHEAST', 'SOUTHWEST'],
        'sample_zip': '20001'
    },
    'FL': {
        'name': 'Florida',
        'abbreviation': 'FL',
        'iin': '636010',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['MIAMI', 'TAMPA', 'JACKSONVILLE', 'ORLANDO', 'SAINT PETERSBURG'],
        'sample_zip': '33101'
    },
    'GA': {
        'name': 'Georgia',
        'abbreviation': 'GA',
        'iin': '636055',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['ATLANTA', 'COLUMBUS', 'AUGUSTA', 'SAVANNAH', 'ATHENS'],
        'sample_zip': '30303'
    },
    'HI': {
        'name': 'Hawaii',
        'abbreviation': 'HI',
        'iin': '636011',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['HONOLULU', 'HILO', 'KAILUA', 'KANEOHE', 'WAIPAHU'],
        'sample_zip': '96801'
    },
    'ID': {
        'name': 'Idaho',
        'abbreviation': 'ID',
        'iin': '636012',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BOISE', 'MERIDIAN', 'POCATELLO', 'IDAHO FALLS', 'COEUR D ALENE'],
        'sample_zip': '83702'
    },
    'IL': {
        'name': 'Illinois',
        'abbreviation': 'IL',
        'iin': '636035',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['CHICAGO', 'AURORA', 'ROCKFORD', 'JOLIET', 'NAPERVILLE'],
        'sample_zip': '60601'
    },
    'IN': {
        'name': 'Indiana',
        'abbreviation': 'IN',
        'iin': '636037',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['INDIANAPOLIS', 'FORT WAYNE', 'EVANSVILLE', 'SOUTH BEND', 'MISHAWAKA'],
        'sample_zip': '46204'
    },
    'IA': {
        'name': 'Iowa',
        'abbreviation': 'IA',
        'iin': '636016',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['DES MOINES', 'CEDAR RAPIDS', 'DAVENPORT', 'SIOUX CITY', 'IOWA CITY'],
        'sample_zip': '50309'
    },
    'KS': {
        'name': 'Kansas',
        'abbreviation': 'KS',
        'iin': '636017',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['KANSAS CITY', 'WICHITA', 'TOPEKA', 'OLATHE', 'LAWRENCE'],
        'sample_zip': '66101'
    },
    'KY': {
        'name': 'Kentucky',
        'abbreviation': 'KY',
        'iin': '636018',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['LOUISVILLE', 'LEXINGTON', 'BOWLING GREEN', 'OWENSBORO', 'COVINGTON'],
        'sample_zip': '40202'
    },
    'LA': {
        'name': 'Louisiana',
        'abbreviation': 'LA',
        'iin': '636019',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['NEW ORLEANS', 'BATON ROUGE', 'SHREVEPORT', 'LAFAYETTE', 'LAKE CHARLES'],
        'sample_zip': '70112'
    },
    'ME': {
        'name': 'Maine',
        'abbreviation': 'ME',
        'iin': '636020',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['PORTLAND', 'LEWISTON', 'BANGOR', 'AUBURN', 'SOUTH PORTLAND'],
        'sample_zip': '04101'
    },
    'MD': {
        'name': 'Maryland',
        'abbreviation': 'MD',
        'iin': '636021',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BALTIMORE', 'COLUMBIA', 'ROCKVILLE', 'ANNAPOLIS', 'FREDERICK'],
        'sample_zip': '21202'
    },
    'MA': {
        'name': 'Massachusetts',
        'abbreviation': 'MA',
        'iin': '636022',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BOSTON', 'WORCESTER', 'SPRINGFIELD', 'CAMBRIDGE', 'NEW BEDFORD'],
        'sample_zip': '02101'
    },
    'MI': {
        'name': 'Michigan',
        'abbreviation': 'MI',
        'iin': '636032',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['DETROIT', 'GRAND RAPIDS', 'WARREN', 'STERLING HEIGHTS', 'ANN ARBOR'],
        'sample_zip': '48201'
    },
    'MN': {
        'name': 'Minnesota',
        'abbreviation': 'MN',
        'iin': '636023',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['MINNEAPOLIS', 'ST PAUL', 'ROCHESTER', 'DULUTH', 'BLOOMINGTON'],
        'sample_zip': '55401'
    },
    'MS': {
        'name': 'Mississippi',
        'abbreviation': 'MS',
        'iin': '636024',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['JACKSON', 'GULFPORT', 'BILOXI', 'HATTIESBURG', 'MERIDIAN'],
        'sample_zip': '39201'
    },
    'MO': {
        'name': 'Missouri',
        'abbreviation': 'MO',
        'iin': '636025',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['KANSAS CITY', 'ST LOUIS', 'SPRINGFIELD', 'INDEPENDENCE', 'COLUMBIA'],
        'sample_zip': '64101'
    },
    'MT': {
        'name': 'Montana',
        'abbreviation': 'MT',
        'iin': '636026',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BILLINGS', 'MISSOULA', 'GREAT FALLS', 'BOZEMAN', 'HELENA'],
        'sample_zip': '59101'
    },
    'NC': {
        'name': 'North Carolina',
        'abbreviation': 'NC',
        'iin': '636027',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['CHARLOTTE', 'RALEIGH', 'GREENSBORO', 'DURHAM', 'WINSTON-SALEM'],
        'sample_zip': '27601'
    },
    'ND': {
        'name': 'North Dakota',
        'abbreviation': 'ND',
        'iin': '636028',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BISMARCK', 'FARGO', 'GRAND FORKS', 'MINOT', 'WILLISTON'],
        'sample_zip': '58501'
    },
    'NE': {
        'name': 'Nebraska',
        'abbreviation': 'NE',
        'iin': '636029',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['OMAHA', 'LINCOLN', 'BELLEVUE', 'GRAND ISLAND', 'KEARNEY'],
        'sample_zip': '68102'
    },
    'NV': {
        'name': 'Nevada',
        'abbreviation': 'NV',
        'iin': '636030',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['LAS VEGAS', 'HENDERSON', 'CARSON CITY', 'NORTH LAS VEGAS', 'RENO'],
        'sample_zip': '89101'
    },
    'NH': {
        'name': 'New Hampshire',
        'abbreviation': 'NH',
        'iin': '636031',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['MANCHESTER', 'NASHUA', 'CONCORD', 'DERRY', 'ROCHESTER'],
        'sample_zip': '03101'
    },
    'NJ': {
        'name': 'New Jersey',
        'abbreviation': 'NJ',
        'iin': '636033',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['NEWARK', 'JERSEY CITY', 'PATERSON', 'ELIZABETH', 'TRENTON'],
        'sample_zip': '07101'
    },
    'NM': {
        'name': 'New Mexico',
        'abbreviation': 'NM',
        'iin': '636034',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['ALBUQUERQUE', 'LAS CRUCES', 'SANTA FE', 'RIO RANCHO', 'CLOVIS'],
        'sample_zip': '87101'
    },
    'NY': {
        'name': 'New York',
        'abbreviation': 'NY',
        'iin': '636036',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['NEW YORK', 'BUFFALO', 'ALBANY', 'ROCHESTER', 'SYRACUSE'],
        'sample_zip': '10001'
    },
    'OH': {
        'name': 'Ohio',
        'abbreviation': 'OH',
        'iin': '636048',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['COLUMBUS', 'CLEVELAND', 'CINCINNATI', 'TOLEDO', 'AKRON'],
        'sample_zip': '43085'
    },
    'OK': {
        'name': 'Oklahoma',
        'abbreviation': 'OK',
        'iin': '636039',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['OKLAHOMA CITY', 'TULSA', 'NORMAN', 'BROKEN ARROW', 'LAWTON'],
        'sample_zip': '73102'
    },
    'OR': {
        'name': 'Oregon',
        'abbreviation': 'OR',
        'iin': '636040',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['PORTLAND', 'SALEM', 'EUGENE', 'GRESHAM', 'HILLSBORO'],
        'sample_zip': '97201'
    },
    'PA': {
        'name': 'Pennsylvania',
        'abbreviation': 'PA',
        'iin': '636045',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['PHILADELPHIA', 'PITTSBURGH', 'ALLENTOWN', 'ERIE', 'READING'],
        'sample_zip': '19101'
    },
    'RI': {
        'name': 'Rhode Island',
        'abbreviation': 'RI',
        'iin': '636041',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['PROVIDENCE', 'WARWICK', 'CRANSTON', 'PAWTUCKET', 'WOONSOCKET'],
        'sample_zip': '02901'
    },
    'SC': {
        'name': 'South Carolina',
        'abbreviation': 'SC',
        'iin': '636042',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['CHARLESTON', 'COLUMBIA', 'GREENVILLE', 'NORTH CHARLESTON', 'MYRTLE BEACH'],
        'sample_zip': '29401'
    },
    'SD': {
        'name': 'South Dakota',
        'abbreviation': 'SD',
        'iin': '636043',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['SIOUX FALLS', 'RAPID CITY', 'ABERDEEN', 'BROOKINGS', 'WATERTOWN'],
        'sample_zip': '57101'
    },
    'TN': {
        'name': 'Tennessee',
        'abbreviation': 'TN',
        'iin': '636044',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['MEMPHIS', 'NASHVILLE', 'KNOXVILLE', 'CHATTANOOGA', 'CLARKSVILLE'],
        'sample_zip': '37501'
    },
    'TX': {
        'name': 'Texas',
        'abbreviation': 'TX',
        'iin': '636049',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['HOUSTON', 'DALLAS', 'AUSTIN', 'SAN ANTONIO', 'FORT WORTH'],
        'sample_zip': '75001'
    },
    'UT': {
        'name': 'Utah',
        'abbreviation': 'UT',
        'iin': '636050',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['SALT LAKE CITY', 'WEST VALLEY CITY', 'PROVO', 'WEST JORDAN', 'OREM'],
        'sample_zip': '84101'
    },
    'VT': {
        'name': 'Vermont',
        'abbreviation': 'VT',
        'iin': '636051',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['BURLINGTON', 'SOUTH BURLINGTON', 'RUTLAND', 'BARRE', 'MONTPELIER'],
        'sample_zip': '05401'
    },
    'VA': {
        'name': 'Virginia',
        'abbreviation': 'VA',
        'iin': '636052',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['VIRGINIA BEACH', 'RICHMOND', 'ARLINGTON', 'ALEXANDRIA', 'NORFOLK'],
        'sample_zip': '23510'
    },
    'WA': {
        'name': 'Washington',
        'abbreviation': 'WA',
        'iin': '636053',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['SEATTLE', 'SPOKANE', 'TACOMA', 'VANCOUVER', 'BELLEVUE'],
        'sample_zip': '98101'
    },
    'WV': {
        'name': 'West Virginia',
        'abbreviation': 'WV',
        'iin': '636054',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['CHARLESTON', 'HUNTINGTON', 'WHEELING', 'MORGANTOWN', 'PARKERSBURG'],
        'sample_zip': '25301'
    },
    'WI': {
        'name': 'Wisconsin',
        'abbreviation': 'WI',
        'iin': '636056',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['MILWAUKEE', 'MADISON', 'GREEN BAY', 'KENOSHA', 'RACINE'],
        'sample_zip': '53202'
    },
    'WY': {
        'name': 'Wyoming',
        'abbreviation': 'WY',
        'iin': '636057',
        'version': '08',
        'jurisdiction_version': '02',
        'default_class': 'D',
        'default_restrictions': 'NONE',
        'cities': ['CHEYENNE', 'CASPER', 'LARAMIE', 'GILLETTE', 'ROCK SPRINGS'],
        'sample_zip': '82001'
    }
}

def get_state_config(state_abbr):
    """Get configuration for a specific state"""
    return STATE_CONFIGS.get(state_abbr.upper())

def list_available_states():
    """List all available states"""
    return sorted(STATE_CONFIGS.keys())

def get_aamva_header(state_abbr):
    """Generate AAMVA header for a specific state"""
    config = get_state_config(state_abbr)
    if not config:
        raise ValueError(f"State {state_abbr} not configured")
    
    iin = config['iin']
    version = config['version']
    jurisdiction_version = config['jurisdiction_version']
    
    # Format: @\nANSI {IIN}{VERSION}{JURISDICTION_VERSION}DL...
    return f"@\nANSI {iin}080{jurisdiction_version}DL00410288ZA03290015DL"
