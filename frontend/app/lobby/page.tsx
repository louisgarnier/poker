'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';

export default function LobbyPage() {
  const router = useRouter();
  const { user, isLoading, isAuthenticated, logout } = useAuth();

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push('/login');
    }
  }, [isLoading, isAuthenticated, router]);

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-900">
        <div className="text-white text-xl">Loading...</div>
      </div>
    );
  }

  if (!user) {
    return null;
  }

  return (
    <div className="min-h-screen bg-gray-900">
      <header className="bg-gray-800 border-b border-gray-700">
        <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-2xl font-bold text-white">Poker Lobby</h1>
          <div className="flex items-center gap-4">
            <div className="text-right">
              <p className="text-white font-medium">{user.username}</p>
              <p className="text-green-400 text-sm">{user.chips_balance.toLocaleString()} chips</p>
            </div>
            <button
              onClick={logout}
              className="px-4 py-2 bg-red-600 hover:bg-red-700 text-white rounded-lg transition-colors"
            >
              Logout
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        <div className="bg-gray-800 rounded-xl p-8 text-center">
          <h2 className="text-xl font-semibold text-white mb-4">Welcome to the Lobby!</h2>
          <p className="text-gray-400 mb-6">
            Tables will be displayed here. This feature is coming soon.
          </p>
          <div className="inline-block px-6 py-3 bg-green-600/20 border border-green-600 rounded-lg text-green-400">
            LOBBY feature - Coming in next sprint
          </div>
        </div>
      </main>
    </div>
  );
}
