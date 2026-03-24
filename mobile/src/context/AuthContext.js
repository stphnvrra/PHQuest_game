import React, { createContext, useContext, useState, useEffect } from "react";
import AsyncStorage from "@react-native-async-storage/async-storage";

// Adjust this to match where your FastAPI server will run
export const API_BASE_URL = "http://172.20.10.3:8000";

const AuthContext = createContext(null);
const AUTH_KEY = "@phquest_auth";

export function AuthProvider({ children }) {
  const [token, setToken] = useState(null);
  const [player, setPlayer] = useState(null);
  const [loading, setLoading] = useState(true);

  // Load auth state on mount
  useEffect(() => {
    const loadAuth = async () => {
      try {
        const saved = await AsyncStorage.getItem(AUTH_KEY);
        if (saved) {
          const { token: savedToken, player: savedPlayer } = JSON.parse(saved);
          setToken(savedToken);
          setPlayer(savedPlayer);
        }
      } catch (err) {
        console.error("Failed to load auth:", err);
      } finally {
        setLoading(false);
      }
    };
    loadAuth();
  }, []);

  const authHeaders = token
    ? {
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json",
    }
    : { "Content-Type": "application/json" };

  const login = async (accessToken, username) => {
    setToken(accessToken);
    // Fetch player info including ID
    try {
      const response = await fetch(`${API_BASE_URL}/player/me`, {
        headers: {
          Authorization: `Bearer ${accessToken}`,
          "Content-Type": "application/json",
        },
      });
      let playerData = { username };
      if (response.ok) {
        const data = await response.json();
        playerData = { username, id: data.id };
      }
      setPlayer(playerData);

      // Save to storage
      await AsyncStorage.setItem(
        AUTH_KEY,
        JSON.stringify({ token: accessToken, player: playerData })
      );
    } catch (err) {
      setPlayer({ username });
    }
  };

  const logout = async () => {
    setToken(null);
    setPlayer(null);
    await AsyncStorage.removeItem(AUTH_KEY);
  };

  return (
    <AuthContext.Provider
      value={{
        token,
        player,
        login,
        logout,
        authHeaders,
        authLoading: loading,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth must be used within an AuthProvider");
  }
  return ctx;
}


