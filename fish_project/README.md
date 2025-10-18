# Fresh Fish Auction 🐟

This is a web application built with Django that simulates a real-time auction platform for fresh fish. It connects fishermen (sellers), merchants (brokers), and customers (bidders) through a dynamic, real-time bidding system.

---

## Core Features

* **Three User Roles:** Separate registration, login, and dashboards for:
    * **Fisherman:** Can upload their daily catches (inventory).
    * **Merchant:** Can browse available catches and create auction listings.
    * **Customer:** Can bid on active auctions.
* **Inventory Management:** Fishermen can upload catches with fish type, weight, images, and descriptions.
* **Dynamic Auctions:** Merchants create auctions with start prices, start times, and end times.
* **Bidding System:** Customers can place bids on active auctions. The system validates bids to ensure they are higher than the current price.
* **Automatic Auction Management:** A background task (`django-background-tasks`) runs continuously to:
    * Automatically close auctions when their end time is reached.
    * Determine the winning bidder.
    * Create a transaction record for the sale.
* **User Dashboards:** Each user has a custom dashboard:
    * **Fisherman:** Sees their inventory, can add new catches.
    * **Merchant:** Sees their created auctions, can create new ones, and can delete auctions.
    * **Customer:** Sees their bid history and a list of auctions they have won.
* **Responsive UI:** Built with **Bootstrap 5** and `django-crispy-forms` for a clean, mobile-friendly experience and effective form error handling.

---

## Technology Stack

* Python
* Django
* `django-crispy-forms`
* `crispy-bootstrap5`
* `django-background-tasks`
* SQLite3 (development database)

---

## How to Run This Project

### 1. Prerequisites

* Python 3.x
* `pip` (Python package installer)

### 2. Setup and Installation

1.  **Clone the Repository:**
    ```bash
    git clone <your-repo-url>
    cd fish_project
    ```

2.  **Create and Activate a Virtual Environment:**
    * **Windows:**
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```
    * **Mac/Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install Dependencies:**
    ```bash
    pip install django django-crispy-forms crispy-bootstrap5 django-background-tasks
    ```

4.  **Initialize the Database:**
    This will create your `db.sqlite3` file and all the tables.
    ```bash
    python manage.py migrate
    ```

5.  **Create a Superuser:**
    This account will let you access the admin panel at `/admin/`.
    ```bash
    python manage.py createsuperuser
    ```

### 3. Running the Application (3 Terminals Required)

This project requires **three separate terminals** to run correctly. Open three terminals, navigate to your `fish_project` folder, and activate your virtual environment in each one.

**Terminal 1: Run the Django Server**
This runs the main website.
```bash
python manage.py runserver

Your site is now live at `http://127.0.0.1:8000/`.
```

### Terminal 2: Run the Background Task Worker This process watches for and runs scheduled tasks (like closing auctions).
```bash
python manage.py process_tasks --duration 0
```

### Terminal 3: Schedule the First Task You only need to do this one time to start the task loop.
```bash 
python manage.py close_auctions

```