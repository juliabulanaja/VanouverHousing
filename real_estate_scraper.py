import json
import requests
import pandas as pd
import numpy as np
from tqdm import tqdm
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor


json_list_address = ['streetAddress', 'addressLocality', 'addressRegion', 'postalCode']
json_list_geo = ['latitude', 'longitude']
json_list_description = ['description']
json_list_offers = ['price', 'priceCurrency']

property_details = ['property-beds', 'property-baths', 'property-sqft']

details = [
    "Acreage", "Air Conditioning", "Year Built", "Area", "Basement", "Bath", "Full Bathrooms", "Half Bathrooms",
    "Bedroom", "Bonus Room", "Breakfast", "Contract Conditions", "Cooling", "Den", "Property Details",
    "Dining Room", "Driveway", "Exterior", "Exterior Features", "Family Room", "Features", "Fees",
    "Finished Basement", "Fireplace", "Fireplaces", "Formal Dining", "Foundation", "Foyer", "Gallery",
    "Game Room", "Garage", "Garage Spaces", "Garage Type", "Great Room", "Heating", "Heating Source",
    "Home Features", "Interior Features", "Kitchen", "Last Updated", "Laundry Room", "Date Listed",
    "Listing ID", "Living Room", "Lot Size", "Master Bath", "Master Bedroom", "Master Bedroom First Floor",
    "Media Room", "MLS® #", "Model Type", "Mortgage Calculator", "Neighbourhood Features", "N/A", "Occupancy",
    "Office/Den", "Other", "Ownership Type", "Parking Spaces", "Partial Bathroom", "Pet Policy", "Pool",
    "Property Tax", "Property Type", "Roof", "Room Details", "Rooms", "School District", "See more details",
    "See less details", "Other", "Sewer", "Square Footage", "Status", "Stories",
    "Style", "Subdivision", "Tax Year", "Total Acres", "Transaction Type", "Type", "Utility Room",
    "Waterfront", "Waterview", "Yes", "Heating Fuel", "Heating/Cooling", "Basement Description",
    "Basement Details", "Basement Development", "Basement Type", "Basement Walls", "Fireplace Description",
    "Fireplace Fuel", "Fireplace Location", "Fireplace Type", "Fireplace Y/N", "Parking", "Parking Description",
    "Parking Surface", "Parking Types", "Garage Capacity", "Garage Description", "Garage/Carport",
    "Exterior Finish", "Pool Features", "Pool YN", "Roofing", "Roofing Description", "Lease",
    "Lease Requirements", "Lease Term", "Architecture", "Year Built", "Year Built Description",
    "Year Built Source", "Approx Age", "Location", "Ownership", "Pets Allowed", "Levels", "SqFT Range",
    "Inclusions", "Appliances", "Exclusions", "Electric", "Electric Available", "Ensuite",
    "Family Room Level", "Floor Location", "Fuel", "Fuel Type", "Furnace", "Furnished", "Gas", "Gas Available",
    "Hot Water", "Interior", "Interior Layout", "Interior Maintenance/Repairs Paid By", "Laundry",
    "Laundry Description", "Laundry Location", "LaundryFeatures", "Natural Gas", "Number Of Fireplaces",
    "Plumbing", "Power", "Power Source", "Smoke Detector(s)", "Master Description", "Br Description",
    "2nd Br Description", "3rd Br Description", "4th Br Description", "5th Br Description",
    "Pantry Description", "Foyer Description", "Dining Description", "Living Description", "Kitchen Description",
    "Sitting Description", "Den Description", "Family Description", "Bathroom Description",
    "Office Description", "Rec Description", "Breakfast Description", "Workshop description",
    "Tandem Description", "Sunroom Description", "Study Description", "Solarium Description",
    "Powder Room Description", "Play Description", "Nursery Description", "Mudroom Description",
    "Media/Ent Description", "Library Description", "Great Room Description", "Games Description",
    "Furnace Description", "Exercise Description", "Dinning Description", "Common Room Description",
    "Cold/Cant Description", "Locker", "Locker Description", "Heating Fuels", "Flooring", "HVAC",
    "Waterfront Features", "Waterfront YN", "Access", "Access Road", "Building Style", "Building Type",
    "Buildings", "Bush", "Carport", "Construction", "Construction Materials", "Construction Type",
    "Covered Parking", "Direction Facing", "District", "Exposure", "Extra Structures", "Fence",
    "Fencing", "Fronting On", "Frontage", "Gated", "Loading Dock", "Loading Info", "Major Area",
    "Out Buildings", "Outdoor Area", "Patio", "Present Structures", "Rear Exposure", "Road",
    "Road Between Waterfront And Home", "Site Description", "Site Influence", "Site Influences",
    "Site Information", "Soil", "Sprinklers", "Storm Sewage Drain", "Association Amenities", "Balcony",
    "Acreage Range", "Exterior Build", "Lot Description", "Lot Shape", "Lock Box", "Security Features",
    "Tenant Pays", "Owner Pays", "Rent Includes", "Assessed Fees", "Association Fee Frequency",
    "Telephone Service", "TV Service", "Utilities", "Utilities Included", "Utility Description", "Waste",
    "Water", "Water Heater", "Water Heater Location", "Water Heating Paid By", "Water Paid By",
    "Water Purifier", "Water Service", "Water Softener", "Water Source", "Water Treatment", "Water Type",
    "Common Interest", "Business Type", "Commercial Type", "Complex", "Condo Management", "Condo Name",
    "Current Use", "Disclosures/Documents", "Documents On File", "Dues Frequency", "Electric (amps)",
    "Electric (volts)", "Electric Paid By", "Escape Clause", "Farm", "Farm Type", "Fee Frequency",
    "Fee Includes", "Financing", "For Sale or Lease", "FP Fuel", "Franchise", "Grade Level Entry Y/N",
    "HOA Includes", "HOA Pay Schedule", "HOA Terms", "Income Property", "Insurance Paid By",
    "Lease Includes", "Maintenance Paid By", "Management", "Mobile Home Type", "Nearest Town",
    "Occupied By", "Percolation Test", "Possession", "Present Use", "Price Type", "Property Sub Type",
    "Property Subtype", "Property Type Detail", "Quarter", "Range", "Recreation", "Rental Type",
    "Residence", "Restrictions", "Restrictions/Covenants", "Sale Rent", "Sale Terms", "Sale Type",
    "SaleOrRent", "Showing Instructions", "Soil Test", "Sub Property Type", "Sub Type", "Survey Available",
    "Taxes Paid By", "Terms", "Title", "Parking Features", "Fireplace Features", "Board",
    "Foundation/Basement", "Rental Equipment", "Sign", "Condo Management Firm", "Condo Fees Include",
    "Condo Fees Assessed Y/N", "Bare Land YN", "Condo Fees", "Distance To High School",
    "Drinking Water Y/N", "Distance To Town", "Distance To Elementary School", "Community Name",
    "Amenities", "Structure", "Surface Water", "Utilities Available", "Ensuite 4-Piece Level",
    "Storage Room Level", "Age Description", "Bath 2-Piece Level", "Bath 3-Piece Level", "Foyer Level",
    "Bath 4-Piece Level", "Bedroom Level", "Walk In Closet Level", "Sewer Type", "Last Change Type",
    "Kitchen Level", "Dwelling Type", "Primary Bedrm Level", "Assoc", "Living Room Level",
    "Recreation Room Level", "Family Room Level", "Dining Room Level", "Laundry Room Level",
    "Rental Features", "Assoc/Maint Fee Per", "Living Area", "Zoning", "Architectural Style",
    "Lot Features", "Maintenance", "Water/Sewer", "Double", "Land Features", "MLS", "Sub Area",
    "Building Features", "Lease Type", "Municipality", "Community Features", "Elevator", "MLS Area Minor",
    "View", "Foundation Details", "SqFt Range", "Building Area Source", "Buyer Agent Designation",
    "Lot Measurement", "Lot Size Source", "Topography", "Current Financing"
]


def get_address(json_data, field):
    try:
        return json_data['@graph'][0]['address'][field]
    except (KeyError, IndexError, TypeError, AttributeError):
        return np.nan 

def get_geo(json_data, field):
    try:
        return json_data['@graph'][0]['geo'][field]
    except (KeyError, IndexError, TypeError, AttributeError):
        return np.nan 

def get_description(json_data, field):
    try:
        return json_data['@graph'][1][field]
    except (KeyError, IndexError, TypeError, AttributeError):
        return np.nan 

def get_offers(json_data, field):
    try:
        return json_data['@graph'][2]['offers'][field]
    except (KeyError, IndexError, TypeError, AttributeError):
        return np.nan 

def get_property_details(soup, field):
    try:
        return soup.select(f"[data-cy='{field}'] span")[0].text
    except (KeyError, IndexError, TypeError, AttributeError):
        return np.nan 

def get_detail(soup, field):
    try:
        return soup.select_one(f"li[data-testid='detail-bullet'] h4:-soup-contains('{field}') + span + span").text
    except (KeyError, IndexError, TypeError, AttributeError):
        return np.nan 

columns = json_list_address + json_list_geo + json_list_description + json_list_offers + property_details + details
df = pd.DataFrame(columns=columns)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
PROVINCE = 'yt'
links = pd.read_csv(f"VanouverHousing/links/links_{PROVINCE}.csv")

# Count duplicate rows
print(f"There are {links.duplicated().sum()} duplicated rows in the list of {links.shape[0]} houses.")

# Drop duplicated links
links = links.drop_duplicates()
print(f"Starting process of {links.shape[0]} links...")


def process_link(row):
    url = row.link
    # print(f"Processing: {url}")
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
        
        json_script_data = soup.select("script[data-next-head='true']")[2].text
        json_data = json.loads(json_script_data)

    except (requests.exceptions.RequestException, IndexError, json.JSONDecodeError) as e:
        print(f"Skipping {url}: {e}")
        return None
    
    new_row = {field: get_address(json_data, field) for field in json_list_address}
    new_row.update({field: get_geo(json_data, field) for field in json_list_geo})
    new_row.update({field: get_description(json_data, field) for field in json_list_description})
    new_row.update({field: get_offers(json_data, field) for field in json_list_offers})
    new_row.update({field: get_property_details(soup, field) for field in property_details})
    new_row.update({field: get_detail(soup, field) for field in details})

    return new_row


with ThreadPoolExecutor(max_workers=10) as executor:
    results = list(tqdm(executor.map(process_link, links.itertuples(index=False)), total=len(links)))


df = pd.DataFrame([row for row in results if row is not None])
df.to_csv(f'VanouverHousing/data/data_{PROVINCE}.csv', index=False)

print(f"✅ Done! Scraped all {df.shape[0]} houses.")


