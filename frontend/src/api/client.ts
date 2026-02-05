/**
 * API Client for Frontend
 * 
 * ⚠️ Before making changes, read: ../../docs/workflow/BEST_PRACTICES.md
 * Always check with the user before modifying this file.
 * 
 * Handles all communication with the backend API
 */

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8001';

// Token storage
const TOKEN_KEY = 'poker_access_token';

export function getToken(): string | null {
  if (typeof window === 'undefined') return null;
  return localStorage.getItem(TOKEN_KEY);
}

export function setToken(token: string): void {
  localStorage.setItem(TOKEN_KEY, token);
}

export function removeToken(): void {
  localStorage.removeItem(TOKEN_KEY);
}

/**
 * Generic fetch wrapper with error handling
 */
async function fetchAPI<T>(
  endpoint: string,
  options?: RequestInit,
  authenticated: boolean = false
): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;
  
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
    ...options?.headers,
  };

  if (authenticated) {
    const token = getToken();
    if (token) {
      (headers as Record<string, string>)['Authorization'] = `Bearer ${token}`;
    }
  }

  try {
    const response = await fetch(url, {
      ...options,
      headers,
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
      throw new Error(error.detail || `HTTP error! status: ${response.status}`);
    }

    if (response.status === 204) {
      return {} as T;
    }

    return await response.json();
  } catch (error) {
    console.error(`API Error (${endpoint}):`, error);
    throw error;
  }
}

/**
 * Health check API
 */
export const healthAPI = {
  check: async (): Promise<{ status: string }> => {
    return fetchAPI<{ status: string }>('/health');
  },
};

// Types
export interface User {
  id: string;
  email: string;
  username: string;
  avatar_url: string | null;
  chips_balance: number;
  created_at: string;
}

export interface Token {
  access_token: string;
  token_type: string;
}

/**
 * Auth API
 */
export const authAPI = {
  register: async (email: string, username: string, password: string): Promise<Token> => {
    const response = await fetchAPI<Token>('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, username, password }),
    });
    setToken(response.access_token);
    return response;
  },

  login: async (email: string, password: string): Promise<Token> => {
    const response = await fetchAPI<Token>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });
    setToken(response.access_token);
    return response;
  },

  logout: (): void => {
    removeToken();
  },

  getMe: async (): Promise<User> => {
    return fetchAPI<User>('/api/auth/me', {}, true);
  },

  updateMe: async (data: { username?: string; avatar_url?: string }): Promise<User> => {
    return fetchAPI<User>('/api/auth/me', {
      method: 'PATCH',
      body: JSON.stringify(data),
    }, true);
  },
};




