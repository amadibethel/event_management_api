# Event Management API  

A Django REST Framework–powered backend for managing events, attendees, user authentication, and ticket registrations.  
This API is built as part of the **AltSchool Backend Engineering Final Project**, with clean architecture, modular structure, and full CRUD functionality.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation & Setup](#installation--setup)
- [Environment Variables](#environment-variables)
- [Running Migrations](#running-migrations)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Database (ERD)](#database-erd)
- [Contributors](#contributors)

---

## Project Overview

The **Event Management API** allows users to:

- Create, publish, and manage events  
- Register attendees  
- Issue tickets  
- Authenticate users  
- Track event capacity  
- Manage user roles and permissions  
- Support organizers and attendees separately  

This API serves as the backend powering an event management system that can support web or mobile clients.

---

## Features

### Authentication

- Custom User Model  
- JWT Authentication (login, register, refresh)

### Events

- Create & manage events  
- Event capacity tracking  
- Event category management  

### Attendees & Tickets

- Register attendees  
- Issue tickets to events  
- Prevent duplicate registrations  
- Track ticket status  

---

## Tech Stack

- **Python 3.10+**  
- **Django 5**  
- **Django REST Framework (DRF)**  
- **Simple JWT**  
- **SQLite / PostgreSQL**  
- **Miro / Draw.io for ERD**  

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/event-management-api.git
cd event-management-api
