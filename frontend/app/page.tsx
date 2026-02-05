/**
 * Home page
 * 
 * ⚠️ Before making changes, read: ../../docs/workflow/BEST_PRACTICES.md
 * Always check with the user before modifying this file.
 */

'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { useAuth } from '@/contexts/AuthContext';

export default function HomePage() {
  const router = useRouter();
  const { isAuthenticated, isLoading } = useAuth();

  useEffect(() => {
    if (!isLoading && isAuthenticated) {
      router.push('/lobby');
    }
  }, [isLoading, isAuthenticated, router]);

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-900">
      <main className="max-w-4xl w-full px-4 sm:px-6 lg:px-8 py-8 text-center">
        <h1 className="text-5xl font-bold text-white mb-4">
          ♠️ Poker Online ♥️
        </h1>
        <p className="text-xl text-gray-400 mb-12">
          Play Texas Hold&apos;em with players around the world
        </p>
        
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link
            href="/login"
            className="px-8 py-4 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-xl text-lg transition-colors"
          >
            Login
          </Link>
          <Link
            href="/register"
            className="px-8 py-4 bg-gray-700 hover:bg-gray-600 text-white font-semibold rounded-xl text-lg transition-colors"
          >
            Create Account
          </Link>
        </div>

        <div className="mt-16 grid grid-cols-1 sm:grid-cols-3 gap-6 text-left">
          <div className="bg-gray-800 rounded-xl p-6">
            <div className="text-3xl mb-3">🎰</div>
            <h3 className="text-lg font-semibold text-white mb-2">Free Chips</h3>
            <p className="text-gray-400 text-sm">Start with 10,000 free chips when you sign up</p>
          </div>
          <div className="bg-gray-800 rounded-xl p-6">
            <div className="text-3xl mb-3">⚡</div>
            <h3 className="text-lg font-semibold text-white mb-2">Real-time</h3>
            <p className="text-gray-400 text-sm">Play in real-time with instant updates</p>
          </div>
          <div className="bg-gray-800 rounded-xl p-6">
            <div className="text-3xl mb-3">🏆</div>
            <h3 className="text-lg font-semibold text-white mb-2">Compete</h3>
            <p className="text-gray-400 text-sm">Join tables and compete against other players</p>
          </div>
        </div>
      </main>
    </div>
  );
}




