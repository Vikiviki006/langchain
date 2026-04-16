import React from 'react';
import { Search } from 'lucide-react';

const SearchBar = ({ topic, setTopic, isProcessing, handleSearch }) => {
  return (
    <form onSubmit={handleSearch} className="relative group max-w-3xl mx-auto">
      <div className="absolute inset-y-0 left-0 pl-5 flex items-center pointer-events-none">
        <Search className="h-6 w-6 text-neutral-500 group-focus-within:text-indigo-400 transition-colors duration-300" />
      </div>
      <input
        type="text"
        className="w-full bg-neutral-900/80 backdrop-blur-sm border border-neutral-800 focus:border-indigo-500/50 rounded-2xl py-5 pl-14 pr-36 text-white placeholder-neutral-500 shadow-2xl focus:ring-4 focus:ring-indigo-500/10 focus:outline-none transition-all duration-300 text-lg"
        placeholder="E.g., The latest advancements in Solid State Batteries..."
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
        disabled={isProcessing}
      />
      <button
        type="submit"
        disabled={isProcessing || !topic.trim()}
        className="absolute right-3 top-3 bottom-3 bg-indigo-600 hover:bg-indigo-500 text-white px-6 rounded-xl font-medium transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 shadow-lg shadow-indigo-500/20"
      >
        {isProcessing ? 'Processing...' : 'Research'}
      </button>
    </form>
  );
};

export default SearchBar;
