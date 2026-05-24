# ThriftHouse Marketplace 🏡👗

ThriftHouse Marketplace is a fully-featured, modern web platform designed for buying, selling, and trading second-hand (thrifted) items. The project is built using Django, offering a clean user interface and robust database operations.

## ✨ Features

- **User Accounts & Authentication**: Sign up, log in, and manage profiles.
- **Product Listings**: Sellers can create, update, and manage product listings (with images, pricing, and category categorization).
- **Categories**: Browse products by category.
- **Order Management**: Track orders, status updates (Processing, Shipped, Delivered, Cancelled), and history.
- **Django Admin Dashboard**: Full admin portal access to manage products, categories, users, and orders.

## 🛠️ Tech Stack

- **Backend**: Django 5.2 (Python 3.13)
- **Database**: SQLite (default for development)
- **Environment Management**: Pipenv
- **Styling**: HTML / Custom CSS

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3.13+ and Pipenv installed on your system.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/lavdeep2332/thriftHouseMarketplace.git
   cd thriftHouseMarketplace
   ```

2. **Install dependencies**:
   ```bash
   pipenv install
   ```

3. **Activate the virtual environment**:
   ```bash
   pipenv shell
   ```

4. **Run migrations**:
   ```bash
   python ThriftHouseMarketplace/manage.py migrate
   ```

5. **Start the development server**:
   ```bash
   python ThriftHouseMarketplace/manage.py runserver
   ```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser to view the application.

## 🔑 Admin Panel

Access the admin dashboard at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) to manage site data.
