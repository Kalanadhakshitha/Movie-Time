import { useState, useEffect } from "react";

export default function Profile({ token, showNotification }) {
  const [userData, setUserData] = useState({ username: "", email: "" });
  const [password, setPassword] = useState("");

  useEffect(() => {
    if (!token) return;

    fetch("http://localhost:5000/api/profile", {
      headers: { Authorization: `Bearer ${token}` },
    })
      .then((res) => res.json())
      .then((data) => {
        if (data.username && data.email) {
          setUserData({ username: data.username, email: data.email });
        }
      })
      .catch((err) => {
        showNotification("Failed to load profile", "error");
      });
  }, [token]);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setUserData({ ...userData, [name]: value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    const payload = { ...userData };
    if (password) {
      payload.password = password;
    }

    try {
      const response = await fetch("http://localhost:5000/api/profile/update", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json();
      if (response.ok) {
        showNotification(
          data.message || "Profile updated successfully!",
          "success"
        );
        setPassword("");
      } else {
        showNotification(data.msg || "Update failed", "error");
      }
    } catch (err) {
      showNotification("Error updating profile", "error");
    }
  };

  return (
    <div className="profile-container">
      <h2>Profile Settings</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="username">Username</label>
          <input
            type="text"
            id="username"
            name="username"
            className="form-input"
            value={userData.username}
            onChange={handleInputChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="email">Email</label>
          <input
            type="email"
            id="email"
            name="email"
            className="form-input"
            value={userData.email}
            onChange={handleInputChange}
          />
        </div>
        <div className="form-group">
          <label htmlFor="password">Change Password</label>
          <input
            type="password"
            id="password"
            name="password"
            className="form-input"
            placeholder="Leave blank to keep current password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>
        <button type="submit" className="submit-button">
          Save Changes
        </button>
      </form>
    </div>
  );
}
