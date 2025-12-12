# Klarifikias
maaf dikarenakan ada .git di dalam folder frontend yang lupa di hapus jadi folder nya tidak bisa di buka. Karena itu kamu bisa salin kode di bawah ini sesuai dengan nama foldernya


### app.css
code nya
```
/* App.css */
body {
    margin: 0;
    padding: 0;
    /* Biru soft untuk latar belakang body */
    background-color: #B3E5FC; /* Light Blue 100 */
}

/* Global styles for the main container */
.App {
    padding: 20px;
    max-width: 800px;
    margin: 0 auto;
    font-family: sans-serif;
    text-align: center;
    background-color: white;
    /* Menambahkan rounded corner pada kontainer utama */
    border-radius: 12px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

/* Header style */
.App h1 {
    color: #03A9F4; /* Biru terang untuk header */
    margin-bottom: 25px;
}

/* Style for the input form section */
.input-section {
    margin-bottom: 30px;
    border: 1px solid #E0F7FA; /* Border biru soft yang sangat terang */
    padding: 20px;
    /* Menambahkan rounded corner yang lebih besar pada kotak input */
    border-radius: 12px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.05);
    text-align: left;
    background-color: #F8FDFF; /* Latar belakang yang sangat terang untuk kontainer */
}

.input-section h3 {
    margin-top: 0;
    color: #03A9F4; /* Biru terang untuk judul bagian */
    border-bottom: 2px solid #E0F7FA;
    padding-bottom: 10px;
    margin-bottom: 20px;
}

/* Style for form elements (input and textarea) */
.form-control-group {
    margin-bottom: 15px;
}

.form-control {
    width: 100%;
    padding: 10px;
    border: 1px solid #B3E5FC; /* Border input biru soft */
    /* Menambahkan rounded corner pada input/textarea */
    border-radius: 8px; 
    box-sizing: border-box; 
    transition: border-color 0.3s, box-shadow 0.3s;
}

.form-control:focus {
    border-color: #03A9F4; /* Biru terang saat fokus */
    box-shadow: 0 0 0 3px rgba(3, 169, 244, 0.3);
    outline: none;
}

/* Style for the submit button */
.submit-button {
    padding: 10px 20px;
    background-color: #03A9F4; /* Warna utama tombol */
    color: white;
    border: none;
    /* Menambahkan rounded corner pada tombol */
    border-radius: 8px; 
    cursor: pointer;
    transition: background-color 0.3s, box-shadow 0.3s;
    font-size: 16px;
    font-weight: bold;
}

.submit-button:hover:not(:disabled) {
    background-color: #0288D1; /* Biru yang sedikit lebih gelap saat hover */
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
}

.submit-button:disabled {
    background-color: #81D4FA; /* Biru soft yang lebih pucat saat disabled */
    cursor: not-allowed;
}

/* Style for results section header */
.App h3:last-of-type { 
    margin-top: 40px;
    color: #03A9F4; /* Mengubah warna header hasil menjadi biru terang */
    text-align: left;
}

/* Style for individual review result cards */
.review-card {
    border: 1px solid #E0F7FA;
    margin-bottom: 15px;
    padding: 15px;
    /* Menambahkan rounded corner pada kartu hasil */
    border-radius: 10px; 
    text-align: left;
    background-color: #fff;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.08);
}

/* Sentiment specific styles (tidak diubah, warna tetap jelas) */
.sentiment-positive {
    color: #4CAF50; /* Hijau yang lebih tegas */
    font-weight: bold;
}

.sentiment-negative {
    color: #FF5252; /* Merah yang lebih tegas */
    font-weight: bold;
}
/* Bagian lain seperti .review-card h4, p, hr, .key-points-list tidak diubah warnanya */
```

### app.js
code nya
```
import React, { useState, useEffect } from 'react';
import './App.css'; // Pastikan import file CSS

function App() {
  const [productName, setProductName] = useState('');
  const [reviewText, setReviewText] = useState('');
  const [reviews, setReviews] = useState([]);
  const [loading, setLoading] = useState(false);

  // Fetch reviews saat aplikasi dibuka
  useEffect(() => {
    fetchReviews();
  }, []);

  const fetchReviews = async () => {
    try {
      const res = await fetch('http://localhost:6543/api/reviews');
      const data = await res.json();
      setReviews(data);
    } catch (error) {
      console.error("Error fetching reviews:", error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const response = await fetch('http://localhost:6543/api/analyze-review', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ product_name: productName, review_text: reviewText }),
      });
      
      if (response.ok) {
        // Refresh list setelah sukses
        await fetchReviews();
        setProductName('');
        setReviewText('');
      } else {
        alert("Gagal menganalisa review");
      }
    } catch (error) {
      alert("Error koneksi ke server");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <h1>Menganalisis Review Produk</h1>
      
      {/* Form Input */}
      <div className="input-section">
        <h3>Review Baru</h3>
        <form onSubmit={handleSubmit}>
          <div className="form-control-group">
            <input 
              type="text" 
              placeholder="Nama Produk" 
              value={productName}
              onChange={(e) => setProductName(e.target.value)}
              required
              className="form-control"
            />
          </div>
          <div className="form-control-group">
            <textarea 
              placeholder="Tulis review kamu di sini..." 
              value={reviewText}
              onChange={(e) => setReviewText(e.target.value)}
              required
              rows="4"
              className="form-control"
            />
          </div>
          <button 
            type="submit" 
            disabled={loading} 
            className="submit-button"
          >
            {loading ? 'Menganalisis dengan AI...' : 'Submit'}
          </button>
        </form>
      </div>

    {/* Results Display */}
      <h3>Hasil Analisi</h3>
      <div className="review-list">
      {reviews.map((review) => (
        <div key={review.id} className="review-card"> 
          <h4>{review.product_name}</h4>
          <p>"{review.review_text}"</p>
          <hr />
          <p>
            <strong>Sentiment:</strong> 
            <span className={`sentiment-label ${review.sentiment === 'POSITIVE' ? 'sentiment-positive' : 'sentiment-negative'}`}> {review.sentiment} </span>
          </p>
          <div>
            <strong>Key Points (Gemini):</strong>
            <ul className="key-points-list">
              {review.key_points.map((point, idx) => (
                <li key={idx}>{point}</li>
              ))}
            </ul>
          </div>
        </div>
      ))}
      </div>
    </div>
  );
}

export default App;
```
