import { useState, useEffect } from "react";
import "./App.css";
import LoginPage from "./components/Login";
import RegisterPage from "./components/Register";
import Profile from "./components/Profile";
import Search from "./components/Search";
import Rating from "./components/Rating";

function App() {
  const [page, setPage] = useState("login");
  const [token, setToken] = useState(
    () => localStorage.getItem("token") || null
  );
  const [allContent, setAllContent] = useState([]);
  const [movies, setMovies] = useState([]);
  const [tvShows, setTvShows] = useState([]);
  const [watchlist, setWatchlist] = useState([]);
  const [notification, setNotification] = useState(null);

  useEffect(() => {
    if (token) {
      localStorage.setItem("token", token);
      fetchData();
    } else {
      localStorage.removeItem("token");
    }
  }, [token]);

  useEffect(() => {
    if (token && (page === "login" || page === "register")) {
      setPage("home");
    } else if (!token && !["login", "register"].includes(page)) {
      setPage("login");
    }
  }, [token, page]);

  const showNotification = (msg, type = "success") => {
    setNotification({ msg, type });
    setTimeout(() => setNotification(null), 3000);
  };

  const fetchData = async () => {
    try {
      const currentToken = localStorage.getItem("token");
      console.log("Fetching with token:", currentToken ? "Present" : "Missing");

      const headers = {
        Authorization: `Bearer ${currentToken}`,
        "Content-Type": "application/json",
      };

      const [allRes, moviesRes, tvRes, watchRes] = await Promise.all([
        fetch("http://localhost:5000/api/all-content", { headers }),
        fetch("http://localhost:5000/api/movies", { headers }),
        fetch("http://localhost:5000/api/tv-shows", { headers }),
        fetch("http://localhost:5000/api/watchlist", { headers }),
      ]);

      console.log("API Responses:", {
        all: allRes.status,
        movies: moviesRes.status,
        tv: tvRes.status,
        watchlist: watchRes.status,
      });

      if (allRes.ok) {
        const data = await allRes.json();
        console.log("All content:", data);
        setAllContent(data);
      }
      if (moviesRes.ok) {
        const data = await moviesRes.json();
        console.log("Movies:", data);
        setMovies(data);
      }
      if (tvRes.ok) {
        const data = await tvRes.json();
        console.log("TV Shows:", data);
        setTvShows(data);
      }
      if (watchRes.ok) {
        const data = await watchRes.json();
        setWatchlist(data);
      }
    } catch (err) {
      console.error("Fetch error:", err);
    }
  };

  const addToWatchlist = async (movieId) => {
    try {
      const currentToken = localStorage.getItem("token");
      const res = await fetch("http://localhost:5000/api/watchlist/add", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${currentToken}`,
        },
        body: JSON.stringify({ movie_id: movieId }),
      });
      const data = await res.json();
      if (res.ok) {
        showNotification(data.message || "Added to watchlist!", "success");
        fetchData();
      } else {
        showNotification(data.msg || "Failed to add", "error");
      }
    } catch (err) {
      showNotification("Error occurred", "error");
    }
  };

  const removeFromWatchlist = async (movieId) => {
    try {
      const currentToken = localStorage.getItem("token");
      const res = await fetch("http://localhost:5000/api/watchlist/remove", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${currentToken}`,
        },
        body: JSON.stringify({ movie_id: movieId }),
      });
      const data = await res.json();
      if (res.ok) {
        showNotification(data.message || "Removed from watchlist!", "success");
        fetchData();
      } else {
        showNotification(data.msg || "Failed to remove", "error");
      }
    } catch (err) {
      showNotification("Error occurred", "error");
    }
  };

  const handleLogout = () => {
    console.log("Logging out...");
    setToken(null);
    localStorage.removeItem("token");
    setPage("login");
  };

  const MovieCard = ({ movie, isWatchlist = false }) => (
    <div
      className="movie-card"
      style={{ backgroundImage: `url(${movie.poster_url})` }}
    >
      <div className="movie-overlay">
        <h3 className="movie-title">{movie.title}</h3>
        <p className="movie-year">{movie.year}</p>

        {/* Rating Component */}
        <Rating
          movieId={movie.id}
          token={token}
          showNotification={showNotification}
        />

        {isWatchlist ? (
          <button
            className="remove-btn"
            onClick={() => removeFromWatchlist(movie.id)}
          >
            Remove
          </button>
        ) : (
          <button className="add-btn" onClick={() => addToWatchlist(movie.id)}>
            + My List
          </button>
        )}
      </div>
    </div>
  );

  if (!token) {
    return (
      <div className="auth-wrapper">
        <div className="background-blur"></div>
        {page === "register" ? (
          <RegisterPage setPage={setPage} />
        ) : (
          <LoginPage setPage={setPage} setToken={setToken} />
        )}
      </div>
    );
  }

  return (
    <div className="app">
      <div className="background-blur"></div>

      <nav className="navbar">
        <div className="nav-left">
          <h1 className="logo" onClick={() => setPage("home")}>
            MOVIE TIME
          </h1>
          <a
            className={page === "home" ? "active" : ""}
            onClick={() => setPage("home")}
          >
            Home
          </a>
          <a
            className={page === "tvshows" ? "active" : ""}
            onClick={() => setPage("tvshows")}
          >
            TV Shows
          </a>
          <a
            className={page === "movies" ? "active" : ""}
            onClick={() => setPage("movies")}
          >
            Movies
          </a>
          <a
            className={page === "mylist" ? "active" : ""}
            onClick={() => setPage("mylist")}
          >
            My List
          </a>
          <a
            className={page === "search" ? "active" : ""}
            onClick={() => setPage("search")}
          >
            🔍 Search
          </a>
        </div>
        <div className="nav-right">
          <a
            className={page === "profile" ? "active" : ""}
            onClick={() => setPage("profile")}
          >
            Profile
          </a>
          <button className="logout-btn" onClick={handleLogout}>
            Logout
          </button>
        </div>
      </nav>

      <main className="main-content">
        {page === "home" && (
          <>
            <section className="content-section">
              <h2>Trending Now</h2>
              <div className="movies-grid">
                {allContent.slice(0, 6).map((movie) => (
                  <MovieCard key={movie.id} movie={movie} />
                ))}
              </div>
            </section>
            <section className="content-section">
              <h2>Top Picks for You</h2>
              <div className="movies-grid">
                {allContent
                  .slice()
                  .reverse()
                  .slice(0, 6)
                  .map((movie) => (
                    <MovieCard key={movie.id} movie={movie} />
                  ))}
              </div>
            </section>
          </>
        )}

        {page === "movies" && (
          <section className="content-section">
            <h2>Movies</h2>
            <div className="movies-grid">
              {movies.map((movie) => (
                <MovieCard key={movie.id} movie={movie} />
              ))}
            </div>
          </section>
        )}

        {page === "tvshows" && (
          <section className="content-section">
            <h2>TV Shows</h2>
            <div className="movies-grid">
              {tvShows.map((show) => (
                <MovieCard key={show.id} movie={show} />
              ))}
            </div>
          </section>
        )}

        {page === "mylist" && (
          <section className="content-section">
            <h2>My Watchlist</h2>
            {watchlist.length === 0 ? (
              <p className="empty-message">
                Your watchlist is empty. Start adding movies!
              </p>
            ) : (
              <div className="movies-grid">
                {watchlist.map((movie) => (
                  <MovieCard key={movie.id} movie={movie} isWatchlist={true} />
                ))}
              </div>
            )}
          </section>
        )}

        {page === "search" && (
          <Search token={token} onSearch={() => {}} MovieCard={MovieCard} />
        )}

        {page === "profile" && (
          <Profile token={token} showNotification={showNotification} />
        )}
      </main>

      {notification && (
        <div className={`notification ${notification.type}`}>
          {notification.msg}
        </div>
      )}
    </div>
  );
}

export default App;
