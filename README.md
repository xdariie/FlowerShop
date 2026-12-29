# Flower Shop

I want to make a small flower shop website using Django.
I will start with a simple demo with just a few bouquets.
I do not have the full plan yet, so I will add more features step by step.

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
- SQLite for the database. (Not sure yet, but Django supports it)
- Django Templates and HTML for the pages.
- CSS for styling.
- Git and GitHub to save my progress.

Later, I plan to use Django authentication for user accounts,
JavaScript for form validation.

## Small steps

1. Create the Django project and the shop app.
2. Add the Category and Bouquet models and run migrations.
3. Add a few bouquets to the database.
4. Create the bouquet list page.
5. Create the bouquet details page.
6. Add simple styles and check the pages on a phone.
7. Later, start working on users and orders.

This is my starting plan which I will try to finish till 31st of December, 2026. Some details may change while I work
on the project and learn more about Django.