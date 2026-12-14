
# 📚 BookHub – Library Management & Book Rental Platform

BookHub is a Django-based library management and book marketplace platform that connects readers, libraries, and administrators in one place.

The platform allows readers to discover books, rent physical books from libraries, purchase digital books, and receive personalized book recommendations powered by Machine Learning.

Library administrators can manage their libraries, maintain book inventories, process rental requests, and manage digital book listings.

---

## ✨ Features

### 👤 User Management
- Reader registration and login.
- Role-based access control.
- Separate dashboards for readers and library administrators.
- Super Admin access through Django Admin.
- Secure authentication using Django's authentication system.

### 📚 Book Management
- Add and manage books.
- Store book details including:
  - Title
  - Author
  - ISBN
  - Publisher
  - Category
  - Description
  - Cover image URL
- Search books by title, author, ISBN, and category.
- Manage physical and digital book editions.

### 🏛️ Library Management
- Library administrators can manage multiple libraries.
- Add and maintain library information.
- Manage physical book inventory.
- Track total and available quantities.
- Set rental prices and rental durations.
- Manage library-specific book listings.

### 📖 Physical Book Rental System

Readers can request physical books from libraries.

Rental workflow:

1. Reader searches for a book.
2. Reader selects a library listing.
3. Reader chooses pickup or home delivery.
4. Reader submits a rental request.
5. Library administrator accepts or rejects the request.
6. Accepted books are prepared for pickup or delivery.
7. Rental becomes active after handover confirmation.
8. Reader requests a return.
9. Library administrator confirms the return.

Additional features:
- Rental status tracking.
- Rental payment status tracking.
- Rental cancellation.
- Inventory management.
- Automatic inventory restoration after confirmed returns or eligible cancellations.

### 💻 Digital Book Marketplace

BookHub provides a marketplace for digital books.

Features include:
- Digital book listings from libraries.
- BookHub-owned digital book listings.
- Digital book purchasing.
- Purchased digital book collection.
- Ownership verification.
- Read purchased digital books.
- License expiry validation.
- Access restricted to authenticated owners.

**Note:** The current purchase flow uses simulated payment confirmation. A real payment gateway is required for production transactions.

### 🤖 Machine Learning Book Recommendations

BookHub uses Scikit-learn to generate personalized book recommendations.

Current recommendation approach:
- TF-IDF text vectorization.
- Cosine similarity.
- Book metadata analysis.
- Reading interaction-based recommendations.
- Popularity-based fallback for new readers.
- Exclusion of already rented or purchased books.

Book information used for recommendation:
- Title
- Author
- Category
- Description

Machine Learning libraries:
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity

### 📊 Reader Dashboard

Readers can access:
- Personalized book recommendations.
- Recommended book covers.
- Book search.
- My Digital Books.
- Rental statistics.
- Active rentals.
- Pending rental requests.
- Complete rental history.
- Rental and payment status tracking.
- Return requests.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| Scikit-learn | Machine Learning |
| TF-IDF | Text vectorization |
| Cosine Similarity | Book similarity calculation |
| Git & GitHub | Version control |

---

## 📁 Project Structure

```text
BookHub/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── apps/
│   ├── accounts/
│   ├── core/
│   ├── libraries/
│   ├── books/
│   ├── digital_marketplace/
│   └── recommendations/
│
├── templates/
│   ├── accounts/
│   ├── libraries/
│   ├── books/
│   ├── reader/
│   └── digital_marketplace/
│
├── static/
│   ├── css/
│   └── js/
│
├── media/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/BookHub.git
```

### 2. Navigate to the project directory

```bash
cd BookHub
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows CMD:**

```cmd
venv\Scripts\activate
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create a Super Admin account

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

---

## 🔐 User Roles

| Role | Permissions |
|---|---|
| Customer / Reader | Search books, rent books, purchase digital books, read owned digital books, receive recommendations |
| Library Admin | Manage libraries, physical inventory, digital listings, and rental requests |
| Super Admin | Manage and oversee the platform through Django Admin |

---

## 🤖 Recommendation System

The recommendation engine is implemented in:

```text
apps/recommendations/ml_engine.py
```

The reader dashboard integrates the recommendation engine through:

```text
apps/accounts/views.py
```

The recommendation process:

1. Retrieves books from the database.
2. Collects reader rental and digital purchase interactions.
3. Converts book metadata into TF-IDF vectors.
4. Calculates cosine similarity between books.
5. Scores candidate books.
6. Excludes books already rented or purchased.
7. Returns the highest-ranked recommendations.

For readers without previous interactions, the system uses a popularity-based fallback.

---

## 🧪 Running Tests

Check Django configuration:

```bash
python manage.py check
```

Run application tests:

```bash
python manage.py test
```

Test the Scikit-learn installation:

```bash
python -c "from sklearn.feature_extraction.text import TfidfVectorizer; from sklearn.metrics.pairwise import cosine_similarity; print('Scikit-learn is working!')"
```

---

## 🔒 Security Notes

Before production deployment:

- Set `DEBUG = False`.
- Configure a secure `SECRET_KEY`.
- Configure allowed hosts.
- Use environment variables for sensitive settings.
- Configure HTTPS.
- Use a production database.
- Integrate a real payment gateway.
- Secure digital file delivery.
- Configure production static and media file hosting.

---

## 🚀 Future Enhancements

Planned improvements include:

- City-based physical book marketplace.
- Automatic location detection with user permission.
- Manual city selection and city changes.
- Advanced personalized recommendations.
- Collaborative filtering.
- Notification system.
- Real payment gateway integration.
- Dedicated book detail pages.
- Reviews and ratings.
- Wishlist functionality.
- Advanced library analytics.
- Production deployment.

---

## 🎯 Project Objective

The goal of BookHub is to create a unified digital platform that makes book discovery, library management, physical book rentals, and digital book access easier.

By combining traditional library services with modern web technologies and Machine Learning, BookHub aims to provide a smarter and more accessible reading experience.

---

## 👩‍💻 Author

**Developed as a Django-based Library Management and Book Marketplace project.**

---

## 📄 License

This project is currently developed for educational and development purposes.
