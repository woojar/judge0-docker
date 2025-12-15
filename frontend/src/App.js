import React, { useState } from 'react';
import { Box, Container, Typography, Select, MenuItem, FormControl, InputLabel, Button, Paper, CircularProgress, Alert } from '@mui/material';
import { PlayArrow, Code, Storage } from '@mui/icons-material';
import Editor from '@monaco-editor/react';
import axios from 'axios';

function App() {
  const [code, setCode] = useState('// Write your code here\nconsole.log("Hello, World!");');
  const [language, setLanguage] = useState(6); // JavaScript by default
  const [output, setOutput] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const languageOptions = [
    { id: 3, name: 'Python', monaco: 'python' },
    { id: 4, name: 'Java', monaco: 'java' },
    { id: 5, name: 'C++', monaco: 'cpp' },
    { id: 6, name: 'JavaScript', monaco: 'javascript' }
  ];

  const handleRunCode = async () => {
    setLoading(true);
    setError('');
    setOutput('');

    try {
      // Submit code to the API
      const submitResponse = await axios.post('/submit', {
        source_code: code,
        language_id: language
      });

      const submissionId = submitResponse.data.submission_id;

      // Poll for results
      let attempts = 0;
      const maxAttempts = 30;
      const delay = 2000;

      while (attempts < maxAttempts) {
        attempts++;
        const statusResponse = await axios.get(`/status/${submissionId}`);
        const status = statusResponse.data.status;

        if (status === 'completed') {
          setOutput(statusResponse.data.stdout || statusResponse.data.stderr || 'No output');
          break;
        } else if (status === 'error') {
          setError('An error occurred while executing your code.');
          break;
        }

        // Wait before next attempt
        await new Promise(resolve => setTimeout(resolve, delay));
      }

      if (attempts >= maxAttempts) {
        setError('Timeout: The code is taking too long to execute.');
      }
    } catch (err) {
      setError('Failed to submit code: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container maxWidth="lg">
      <Box sx={{ flexGrow: 1, py: 4 }}>
        <Typography variant="h3" component="h1" gutterBottom align="center" color="primary">
          <Code sx={{ fontSize: 40, verticalAlign: 'middle', mr: 1 }} />
          Judge0 Online Compiler
        </Typography>
        
        <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 2 }}>
            <FormControl fullWidth>
              <InputLabel id="language-select-label">Language</InputLabel>
              <Select
                labelId="language-select-label"
                id="language-select"
                value={language}
                label="Language"
                onChange={(e) => setLanguage(e.target.value)}
              >
                {languageOptions.map((lang) => (
                  <MenuItem key={lang.id} value={lang.id}>
                    {lang.name}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>
            
            <Button
              variant="contained"
              size="large"
              startIcon={loading ? <CircularProgress size={20} /> : <PlayArrow />}
              onClick={handleRunCode}
              disabled={loading}
              sx={{ minWidth: 150 }}
            >
              {loading ? 'Running...' : 'Run Code'}
            </Button>
          </Box>
          
          <Box sx={{ height: 400, mb: 2 }}>
            <Editor
              height="100%"
              language={languageOptions.find(l => l.id === language)?.monaco || 'javascript'}
              value={code}
              onChange={(value) => setCode(value)}
              theme="vs-dark"
              options={{
                minimap: { enabled: false },
                fontSize: 14,
                scrollBeyondLastLine: false,
                automaticLayout: true
              }}
            />
          </Box>
        </Paper>
        
        {error && (
          <Alert severity="error" sx={{ mb: 2 }}>
            {error}
          </Alert>
        )}
        
        <Paper elevation={3} sx={{ p: 3 }}>
          <Typography variant="h5" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
            <Storage sx={{ mr: 1 }} />
            Output
          </Typography>
          <Box
            sx={{
              minHeight: 200,
              maxHeight: 400,
              overflow: 'auto',
              p: 2,
              bgcolor: 'grey.100',
              borderRadius: 1,
              fontFamily: 'Monospace',
              whiteSpace: 'pre-wrap',
              border: '1px solid',
              borderColor: 'grey.300'
            }}
          >
            {output || (loading ? 'Running your code...' : 'Click "Run Code" to see the output here')}
          </Box>
        </Paper>
      </Box>
    </Container>
  );
}

export default App;
