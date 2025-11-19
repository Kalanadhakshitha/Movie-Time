import { useState } from "react";

export default function Rating({ movieId, token, showNotification }) {
  const [rating, setRating] = useState(0);
  const [hoverRating, setHoverRating] = useState(0);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleRate = async (value) => {
    if (isSubmitting) return;

    setIsSubmitting(true);

    try {
      const response = await fetch("http://localhost:5000/api/rate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          movie_id: movieId,
          rating: value,
        }),
      });

      const data = await response.json();

      if (response.ok) {
        setRating(value);
        showNotification(data.message || "Rating added!", "success");
      } else {
        showNotification(data.msg || "Failed to rate", "error");
      }
    } catch (err) {
      showNotification("Error rating movie", "error");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="rating-component">
      <div className="stars">
        {[1, 2, 3, 4, 5].map((star) => (
          <button
            key={star}
            className={`star ${
              star <= (hoverRating || rating) ? "filled" : ""
            }`}
            onMouseEnter={() => setHoverRating(star)}
            onMouseLeave={() => setHoverRating(0)}
            onClick={() => handleRate(star)}
            disabled={isSubmitting}
          >
            ★
          </button>
        ))}
      </div>
      {rating > 0 && <span className="rating-text">You rated: {rating}/5</span>}
    </div>
  );
}
