#!/usr/bin/env python3
"""
INPI Magazine Downloader
Downloads the latest INPI magazine and 20 previous editions.
"""

import requests
import os
import zipfile
import shutil
from datetime import datetime, timedelta
from pathlib import Path


def calculate_tuesday_dates(start_date_str, num_weeks):
    """Calculate dates for the last num_weeks Tuesdays starting from start_date_str"""
    start_date = datetime.strptime(start_date_str, "%d/%m/%Y")
    dates = []
    
    for i in range(num_weeks):
        tuesday_date = start_date - timedelta(weeks=i)
        dates.append(tuesday_date)
    
    return dates


def download_and_extract_magazine(rm_number, date, output_dir):
    """Download and extract a single INPI magazine"""
    url = f"https://revistas.inpi.gov.br/txt/RM{rm_number}.zip"
    zip_filename = f"RM{rm_number}_{date.strftime('%d-%m-%Y')}.zip"
    zip_filepath = os.path.join(output_dir, zip_filename)
    
    print(f"Downloading RM{rm_number} from {date.strftime('%d/%m/%Y')}...")
    
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(zip_filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"✓ Downloaded: {zip_filename}")
        
        # Extract the zip file to a temporary directory
        temp_extract_dir = os.path.join(output_dir, f"temp_RM{rm_number}")
        os.makedirs(temp_extract_dir, exist_ok=True)
        
        with zipfile.ZipFile(zip_filepath, 'r') as zip_ref:
            zip_ref.extractall(temp_extract_dir)
        
        # Move extracted files directly to output_dir and remove temp directory
        for item in os.listdir(temp_extract_dir):
            item_path = os.path.join(temp_extract_dir, item)
            if os.path.isfile(item_path):
                # Rename file to include RM number and date
                file_name, file_ext = os.path.splitext(item)
                new_filename = f"RM{rm_number}_{date.strftime('%d-%m-%Y')}{file_ext}"
                destination = os.path.join(output_dir, new_filename)
                shutil.move(item_path, destination)
            elif os.path.isdir(item_path):
                # Move directory with new name
                new_dirname = f"RM{rm_number}_{date.strftime('%d-%m-%Y')}"
                destination = os.path.join(output_dir, new_dirname)
                if os.path.exists(destination):
                    shutil.rmtree(destination)
                shutil.move(item_path, destination)
        
        # Remove temporary extraction directory
        shutil.rmtree(temp_extract_dir)
        
        print(f"✓ Extracted files moved to: {output_dir}/")
        
        # Remove the zip file after extraction
        os.remove(zip_filepath)
        print(f"✓ Cleaned up zip file")
        
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Failed to download RM{rm_number}: {e}")
        return False
    except zipfile.BadZipFile as e:
        print(f"✗ Failed to extract RM{rm_number}: Invalid zip file")
        return False
    except Exception as e:
        print(f"✗ Error processing RM{rm_number}: {e}")
        return False


def main():
    # Configuration
    latest_rm_number = RM2799  # Continue from RM2831
    latest_date = "27/08/2024"  # Date for RM2831
    num_magazines = 151  # Final 8 magazines
    
    # Create output directory
    output_dir = "inpi_magazines"
    Path(output_dir).mkdir(exist_ok=True)
    
    # Calculate dates for all magazines (Tuesdays)
    dates = calculate_tuesday_dates(latest_date, num_magazines)
    
    # Download magazines
    successful_downloads = 0
    failed_downloads = 0
    
    for i, date in enumerate(dates):
        rm_number = latest_rm_number - i
        
        if download_and_extract_magazine(rm_number, date, output_dir):
            successful_downloads += 1
        else:
            failed_downloads += 1
    
    # Summary
    print(f"\nDownload Summary:")
    print(f"✓ Successful: {successful_downloads}")
    print(f"✗ Failed: {failed_downloads}")
    print(f"📁 Files saved to: {os.path.abspath(output_dir)}")


if __name__ == "__main__":
    main()