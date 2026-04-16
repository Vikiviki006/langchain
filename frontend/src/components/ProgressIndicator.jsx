import React from 'react';
import { Loader2 } from 'lucide-react';

const ProgressIndicator = ({ progressStatus }) => {
  return (
    <div className="max-w-3xl mx-auto bg-neutral-900/50 rounded-2xl p-10 flex flex-col items-center justify-center space-y-6 shadow-2xl border border-neutral-800/50 backdrop-blur-sm animate-pulse">
      <div className="relative">
        <div className="absolute -inset-1 bg-gradient-to-r from-blue-500 to-indigo-500 rounded-full blur opacity-40 animate-spin"></div>
        <Loader2 className="relative h-12 w-12 text-indigo-400 animate-spin" />
      </div>
      <div className="text-2xl font-semibold text-neutral-200 tracking-tight">Agents at Work</div>
      <div className="flex items-center gap-3 bg-neutral-950/50 px-6 py-3 rounded-full border border-neutral-800">
        <span className="relative flex h-3 w-3">
          <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-indigo-400 opacity-75"></span>
          <span className="relative inline-flex rounded-full h-3 w-3 bg-indigo-500"></span>
        </span>
        <p className="text-neutral-300 font-medium">{progressStatus}</p>
      </div>
    </div>
  );
};

export default ProgressIndicator;
