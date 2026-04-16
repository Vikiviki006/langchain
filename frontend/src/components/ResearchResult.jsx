import React from 'react';
import ReactMarkdown from 'react-markdown';
import { FileText, Link as LinkIcon, CheckCircle2 } from 'lucide-react';

const ResearchResult = ({ report, sources }) => {
  return (
    <div className="max-w-4xl mx-auto space-y-8 animate-in slide-in-from-bottom-8 fade-in duration-1000 fill-mode-both">
      <div className="bg-neutral-900/80 backdrop-blur-md border border-neutral-800 rounded-2xl p-8 md:p-12 shadow-2xl overflow-hidden relative">
        <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-blue-500 via-indigo-500 to-purple-500"></div>
        <div className="flex items-center gap-4 mb-8 pb-8 border-b border-neutral-800">
          <div className="p-3 bg-indigo-500/10 rounded-xl">
            <FileText className="h-7 w-7 text-indigo-400" />
          </div>
          <h2 className="text-3xl font-bold tracking-tight text-white">Research Report</h2>
        </div>
        <div className="prose prose-invert prose-indigo prose-lg max-w-none text-neutral-300 prose-headings:text-white prose-a:text-indigo-400 hover:prose-a:text-indigo-300 prose-strong:text-white prose-code:text-indigo-300">
          <ReactMarkdown>{report}</ReactMarkdown>
        </div>
      </div>

      {sources && sources.length > 0 && (
        <div className="bg-neutral-900/80 backdrop-blur-md border border-neutral-800 rounded-2xl p-8 md:p-12 shadow-2xl">
          <div className="flex items-center gap-4 mb-8 pb-8 border-b border-neutral-800">
            <div className="p-3 bg-purple-500/10 rounded-xl">
              <LinkIcon className="h-7 w-7 text-purple-400" />
            </div>
            <h2 className="text-2xl font-bold tracking-tight text-white">Verified Sources</h2>
          </div>
          <ul className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {sources.map((url, idx) => (
              <li key={idx} className="group h-full">
                <a 
                  href={url} 
                  target="_blank" 
                  rel="noopener noreferrer"
                  className="flex items-start gap-4 p-5 rounded-xl bg-neutral-950/50 border border-neutral-800 hover:border-indigo-500/50 hover:bg-neutral-900 transition-all duration-300 h-full shadow-sm hover:shadow-indigo-500/10"
                >
                  <CheckCircle2 className="h-6 w-6 text-emerald-500 shrink-0 mt-0.5" />
                  <span className="text-neutral-400 group-hover:text-indigo-300 transition-colors break-all leading-relaxed">
                    {url}
                  </span>
                </a>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default ResearchResult;
