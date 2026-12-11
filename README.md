# DonorFlow – Donor Management & Data Automation

A personal full-stack project focused on donor management, donation tracking and data processing for non-profit organizations.

## 1. About the Project

DonorFlow is a web application currently under development, inspired by the data management needs of non-profit organizations.

The purpose of this project is to build a centralized system for managing donor information and donation records, while exploring data validation, API development and automation.

Beyond its functional purpose, DonorFlow is also a practical project to strengthen my skills in Python, Django REST Framework, PostgreSQL, relational database design and data management.

## 2. Project Objectives

The main objectives are:

- Centralize donor information and donation records.
- Build a REST API to manage donors and donations.
- Design and maintain relational database structures.
- Implement data validation and business rules.
- Provide filtering and searching capabilities.
- Explore data cleaning and processing with Python.
- Develop reporting and statistical features.
- Improve data management workflows through automation.

## 3. Technologies

| Category | Technologies |
|---|---|
| Backend | Python, Django |
| REST API | Django REST Framework |
| Database | PostgreSQL |
| Data handling | Python, Decimal |
| API testing | Postman |
| Frontend | Django Templates, HTML, CSS (planned) |
| Data processing | Pandas (planned) |
| Version control | Git |

## 4. Application Structure

The project is organized into separate Django applications to keep responsibilities clear.

- **donors:** donor information and management.
- **donations:** donation records, validation and API endpoints.
- **dashboard:** dashboard and statistics.
- **data_management:** data import, cleaning and segmentation.
- **config:** main Django project configuration.

## 5. Implemented Features

### Donation Management

The donation module currently includes:

- Donation records linked to donors.
- Donation amounts stored using DecimalField for monetary precision.
- Donation dates automatically recorded.
- Payment methods and payment statuses managed through predefined choices.
- Optional comments associated with donations.

### Database Relationships

The relationship between donors and donations follows a one-to-many structure:

- One donor can have multiple donations.
- Each donation belongs to one donor.
- If a donor is deleted, the associated donation is preserved.
- The donor reference is set to NULL rather than deleting the donation.

This approach helps preserve donation history independently from donor records.

### Data Validation

Several validation rules have been implemented:

- Donation amounts must be positive.
- Donations cannot be assigned to inactive donors.
- Payment methods and statuses are restricted to predefined choices.
- Optional donor references are handled.
- Database-level constraints and serializer-level validation help maintain data consistency.

### REST API

The donation API is built using Django REST Framework and ModelViewSet.

Current API functionality includes:

- Listing donations.
- Retrieving donation details.
- Creating donations.
- Updating donation records.
- Deleting donation records.

### Filtering and Query Optimization

The donation endpoint supports filtering by:

- Minimum donation amount.
- Maximum donation amount.
- Donation date.
- Payment status.

The queryset also uses `select_related()` to retrieve related donor information efficiently.

### Different API Serializers

Two serializers are used depending on the requested operation:

- **DonationListSerializer:** provides a simplified representation for donation listings.
- **DonationDetailSerializer:** provides more detailed information, including donor reference, payment method, date and comments.

A shared base serializer contains common validation logic and the donor's full name representation.

## 6. Development Roadmap

### Completed
- Django project structure.
- PostgreSQL database setup.
- Donor and Donation models.
- Donor-to-donation relationship.
- Donation validation rules.
- Donation serializers.
- Donation API ViewSet.
- Donation filtering and queryset optimization.

### In Progress
- Complete donor API functionality.
- Complete and test all donation API operations.
- Improve API error handling and permissions.
- Expand automated testing.

### Planned
- Dashboard with donation statistics.
- CSV import and data validation.
- Data cleaning and deduplication.
- Donor segmentation.
- Reporting and CSV export.
- Data processing with Pandas.
- Additional automated tests.
- Technical documentation.

## 7. Project Status

DonorFlow is an independent portfolio project currently under development.

The donation management module and its REST API are being implemented progressively. Additional features, particularly data processing, reporting and automation, are planned for future development.

## 8. Purpose

This project is intended to demonstrate practical development skills through the design and implementation of a real-world inspired application.

It provides an opportunity to work with relational data, API architecture, validation rules and Python-based data management in a context inspired by non-profit organizations.




Point	Chapitre	Avancement
1	Choix de l'architecture et technologies	Terminé
2	Création de la base PostgreSQL	Terminé
3	Configuration Django	Terminé
4	Initialisation et migrations	Terminé
5	Modèles Donor et Donation	Terminé
6	Relations et contraintes	Terminé
7	Serializers et API REST	En cours
8	CRUD et logique métier	En cours
9	Authentification, utilisateurs et rôles	À suivre
10	API Keys et accès externes	À suivre
11	Tests API avec Postman	À suivre
12	Tests automatisés Django	À suivre
13	Dashboard et statistiques	À faire
14	Import CSV et nettoyage des données	À faire
15	Segmentation des donateurs	À faire
16	Export et rapports	À faire
17	Documentation et finalisation GitHub	À faire