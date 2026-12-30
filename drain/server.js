// server.js — Railway: статика + /api прокси
const express = require('express');
const path = require('path');
const app = express();
const PORT = process.env.PORT || 8080;

app.use(express.json());
app.use(express.static(path.join(__dirname, 'web')));

// Если API отдельный сервис — проксируем
const API_UPSTREAM = process.env.API_UPSTREAM || '';
if (API_UPSTREAM) {
  const { createProxyMiddleware } = require('http-proxy-middleware');
  app.use('/api', createProxyMiddleware({
    target: API_UPSTREAM,
    changeOrigin: true
  }));
}

app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'web', 'index.html'));
});

app.listen(PORT, () => console.log('VO1D web on', PORT));
