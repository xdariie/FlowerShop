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

I added the Category and Bouquet models and linked them with a foreign key, following the approach from our lab materials. I also installed Pillow for bouquet images and applied the migrations to create the database tables.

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

This is my starting plan which I will try to finish till 31st of December, 2026. Some details may change while I work
on the project and learn more about Django.

## AI Use

help with the wording of this README.