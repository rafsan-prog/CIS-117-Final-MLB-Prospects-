# Prospect Monitor - Sports Buzz Tracker

**Author:** Rafael Sanchez  
**Course:** CIS-117-HYA-CRN98242  
**Due Date:** December 5, 2025

## Project Description

The Prospect Monitor is an automated web scraping tool that tracks sports prospect buzz by analyzing name frequency across multiple article URLs. It uses Set-based lookup for efficient name detection, a Dictionary Counter to aggregate mentions, and consolidates partial name matches (e.g., "Cooper" + "Flagg" → "Cooper Flagg") to display ranked results in a dual-panel GUI showing articles analyzed and prospect rankings from most to least mentioned.

## Features

- **Multi-Article Analysis**: Add multiple article URLs and analyze them all at once
- **Smart Name Consolidation**: Automatically combines first names, last names, and full names into consolidated prospect entries
- **Visual Rankings**: See buzz rankings with percentage bars and mention counts
- **Dual-Panel Interface**: 
  - Left panel shows all added articles
  - Right panel displays ranked prospect mentions
- **Firework Celebrations**: Visual feedback when analysis completes successfully
- **Black & Turquoise Theme**: Modern, eye-catching color scheme

## Technologies Used

- **Tkinter**: GUI framework for the user interface
- **urllib**: Web scraping and HTTP requests to fetch article content
- **HTMLParser**: Parsing HTML content from web pages
- **Collections.Counter**: Efficient frequency counting and aggregation
- **Regular Expressions (re)**: Text pattern matching for word extraction
- **SSL**: Secure connection handling for HTTPS requests

## Data Structures

- **Set**: Used for O(1) lookup time when checking if words match prospect name parts
- **Dictionary (name_parts_map)**: Maps individual name parts back to full prospect names for consolidation
- **Dictionary (Counter)**: Efficiently counts and aggregates mention frequency across all articles
- **List**: Stores article URLs for batch processing and manages firework particles

## How to Use

1. **Enter Prospect Names**: Type comma-separated names in the top field (e.g., "Cooper Flagg, Dylan Harper, Ace Bailey")
2. **Add Article URLs**: 
   - Paste an article URL in the URL field
   - Click "ADD" to add it to your list
   - Repeat for multiple articles
3. **Analyze**: Click "ANALYZE BUZZ" to scrape all articles and see rankings
4. **Clear**: Click "CLEAR ALL" to reset and start over