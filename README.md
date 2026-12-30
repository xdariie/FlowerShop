# Flower Shop

I want to make a small flower shop website using Django.
I will start with a simple demo with just a few bouquets.
I do not have the full plan yet, so I will add more features step by step.

## Updated plan

I changed the order of implementation a little.
I will first set up the shop app, its URLs and a basic view.
Then I will add the database models and connect them to the
catalogue and details templates.

The first demo will not include an admin panel.
I will add the sample bouquets through the Django shell.

## Current progress

I added a category and two sample bouquets through the Django shell,
following the approach from our lab materials. I checked that the
records were saved and linked to the category. I also saved the demo
data in a JSON fixture so it can be loaded on another computer.

## First demo

For the first version, I want to add:

- A page with a few bouquets.
- A name, photo, description and price for each bouquet.
- A separate page with more details about a bouquet.
- Simple HTML and CSS styling.

There will be no admin panel, user accounts or orders in the first demo.
I will add the first bouquets using the Django shell.

## Planned models

### Category

A category of bouquets.

Fields:
- Name
- Description

### Bouquet

A bouquet available in the shop.

Fields:
- Name
- Description
- Price
- Image
- Availability
- Category — a relation to the Category model

### Order

I plan to add this model later.

Fields:
- User
- Bouquet
- Quantity
- Delivery address
- Delivery date
- Status

At first, one order will contain one type of bouquet.

## Tools

- Python and Django for the website logic.
- SQLite for the database. 
- Django Templates and HTML for the pages.
- CSS for styling.
- Git and GitHub to save my progress.

Later, I plan to use Django authentication for user accounts,
JavaScript for form validation.

## Small steps

1. Create and register the shop app.
2. Connect the URLs and add the first view.
3. Create the Category and Bouquet models.
4. Create and apply migrations.
5. Add sample bouquets through the Django shell.
6. Build the catalogue and bouquet details templates.
7. Add CSS and adjust the layout for mobile screens.

## How to run

Python 3.12 or newer is required.

1. Clone or download this repository.
2. Open a terminal in the project folder, where manage.py is located.

### Create and activate a virtual environment

On macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows (Command Prompt):

```bat
py -m venv .venv
.venv\Scripts\activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Create the database tables

```bash
python manage.py migrate
```

### Load the sample data

```bash
python manage.py loaddata demo_data
```

This adds one category and two sample bouquets.

### Start the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/shop/ in your browser.

The page currently shows a welcome message. The sample bouquets
are stored in the database, but are not displayed on the page yet.

To stop the server, press Control + C.



This is my starting plan which I will try to finish till 31st of December, 2026. Some details may change while I work
on the project and learn more about Django.

## AI Use

help with the wording of this README.