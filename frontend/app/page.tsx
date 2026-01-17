'use client';

import React from 'react';
import Chatbot from '@/components/Chatbot';
import ToolList from '@/components/ToolList';

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg flex items-center justify-center text-white font-bold text-xl">
                C
              </div>
              <div>
                <h1 className="text-2xl font-bold text-gray-800">CamAssist</h1>
                <p className="text-sm text-gray-500">AI-Powered Tool Platform</p>
              </div>
            </div>
            <div className="text-sm text-gray-600">
              <span className="inline-block w-2 h-2 bg-green-500 rounded-full mr-2"></span>
              Online
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div className="container mx-auto px-4 py-6">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 h-[calc(100vh-140px)]">
          {/* Tools Section - Left Side */}
          <div className="lg:col-span-2 h-full">
            <ToolList />
          </div>

          {/* Chatbot Section - Right Side */}
          <div className="lg:col-span-1 h-full">
            <Chatbot />
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="fixed bottom-0 left-0 right-0 bg-white border-t border-gray-200 py-2 text-center text-xs text-gray-500">
        Powered by Anthropic Agents SDK | CamAssist © 2024
      </footer>
    </main>
  );
}
