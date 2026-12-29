import { defineConfig, loadEnv } from 'vite'

export default defineConfig(({ mode }) => {
  const { ESP_URL = 'http://blinkenlichten.local' } = loadEnv(mode, '.', 'ESP_')
  return {
    server: {
      proxy: {
        '/api': { target: ESP_URL, changeOrigin: true, proxyTimeout: 3000 },
      },
    },
  }
})
