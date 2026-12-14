
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from apps.books.models import Book, Rental, DigitalPurchase


def get_reader_recommendations(reader, limit=10):

    # Get all books from the database.
    books = list(Book.objects.all())

    if not books:
        return []

    # Find books already rented by this reader.
    rented_book_ids = set(
        Rental.objects.filter(
            reader=reader
        ).values_list(
            "library_book__book_id",
            flat=True
        )
    )

    # Find books already purchased digitally.
    purchased_book_ids = set(
        DigitalPurchase.objects.filter(
            reader=reader,
            payment_status="PAID"
        ).values_list(
            "digital_book__book_id",
            flat=True
        )
    )

    # Exclude books already rented or purchased.
    excluded_book_ids = rented_book_ids | purchased_book_ids

    # Find books the reader has interacted with.
    interested_book_ids = rented_book_ids | purchased_book_ids

    interested_books = [
        book for book in books
        if book.id in interested_book_ids
    ]

    # Prepare book information for Machine Learning.
    book_texts = []

    for book in books:
        text = " ".join([
            book.title or "",
            book.author or "",
            book.category or "",
            book.description or "",
        ])

        book_texts.append(text)

    # Convert book information into numerical vectors.
    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(book_texts)
    except ValueError:
        return []

    # Calculate similarity between books.
    similarity_matrix = cosine_similarity(tfidf_matrix)

    # Calculate recommendations.
    scores = {}

    if interested_books:

        for interested_book in interested_books:

            source_index = next(
                index for index, book in enumerate(books)
                if book.id == interested_book.id
            )

            similarities = similarity_matrix[source_index]

            for index, score in enumerate(similarities):

                candidate = books[index]

                if candidate.id in excluded_book_ids:
                    continue

                scores[candidate.id] = (
                    scores.get(candidate.id, 0) + float(score)
                )

    else:
        # Popularity fallback for new readers.
        for book in books:

            if book.id in excluded_book_ids:
                continue

            rental_count = Rental.objects.filter(
                library_book__book=book
            ).exclude(
                status__in=["REJECTED", "CANCELLED"]
            ).count()

            purchase_count = DigitalPurchase.objects.filter(
                digital_book__book=book,
                payment_status="PAID"
            ).count()

            scores[book.id] = rental_count + purchase_count

    # Sort books by recommendation score.
    recommended_ids = sorted(
        scores,
        key=scores.get,
        reverse=True
    )[:limit]

    recommended_books = []

    for book_id in recommended_ids:
        book = next(
            (book for book in books if book.id == book_id),
            None
        )

        if book:
            recommended_books.append(book)

    return recommended_books
