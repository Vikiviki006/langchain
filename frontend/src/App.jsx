import React, { useState } from 'react';
import axios from 'axios';
import SearchBar from './components/SearchBar';
import ProgressIndicator from './components/ProgressIndicator';
import ResearchResult from './components/ResearchResult';

function App() {
  const [topic, setTopic] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [report, setReport] = useState(null);
  const [sources, setSources] = useState([]);
  const [progressStatus, setProgressStatus] = useState('');

  const progressMessages = [
    'Researcher is gathering data from the web...',
    'Reviewer is verifying the extracted information...',
    'Reviewer detected gaps, Researcher is doing a deep dive...',
    'Reviewer is finalizing verification...',
    'Writer is compiling the final markdown report...'
  ];

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!topic.trim()) return;

    setIsProcessing(true);
    setReport(null);
    setSources([]);
    setProgressStatus(progressMessages[0]);

    let step = 0;
    const progressInterval = setInterval(() => {
      step++;
      if (step < progressMessages.length) {
        setProgressStatus(progressMessages[step]);
      }
    }, 10000);

    try {
      const response = await axios.post('http://localhost:8000/api/research/', { topic });
      setReport(response.data.report);
      setSources(response.data.sources);
    } catch (error) {
      console.error('Error fetching research:', error);
      setReport('An error occurred while generating the report. Please ensure the backend is running and valid API keys are provided.');
    } finally {
      clearInterval(progressInterval);
      setIsProcessing(false);
      setProgressStatus('');
    }
  };

  return (
    <div className="min-h-screen p-8 font-sans transition-colors duration-300">
      <div className="max-w-4xl mx-auto space-y-8">
        
        <div className="text-center space-y-4 pt-12 pb-8">
          <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight bg-gradient-to-r from-blue-400 via-indigo-400 to-purple-500 bg-clip-text text-transparent drop-shadow-sm">
            Autonomous Research Engine
          </h1>
          <p className="text-neutral-400 text-lg md:text-xl max-w-2xl mx-auto font-light">
            Enter a topic, and our multi-agent system will gather, review, and synthesize a comprehensive report for you.
          </p>
        </div>

        <SearchBar 
          topic={topic} 
          setTopic={setTopic} 
          isProcessing={isProcessing} 
          handleSearch={handleSearch} 
        />

        {isProcessing && <ProgressIndicator progressStatus={progressStatus} />}

        {report && !isProcessing && (
          <ResearchResult report={report} sources={sources} />
        )}
      </div>
    </div>
  );
}

export default App;
