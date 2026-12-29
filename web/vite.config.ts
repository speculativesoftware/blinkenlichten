import { defineConfig, loadEnv } from 'vite'

export default defineConfig(({ mode }) => {
  const target = loadEnv(mode, '.', 'CONTROLLER_').CONTROLLER_URL || 'http://blinkenlichten.local'
  return {
    server: {
      proxy: {
        '/api': { target, changeOrigin: true, proxyTimeout: 3000 },
      },
    },
  }
})
