import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { VitePWA } from 'vite-plugin-pwa'

export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['favicon.svg', 'mascot.svg', 'icons/*.png', 'sounds/*.wav', 'lottie/*.json'],
      manifest: {
        name: 'SETU — the language help that fades away',
        short_name: 'SETU',
        description: 'SETU removes the help one sentence at a time, until you can read and write it in English yourself.',
        start_url: '/',
        display: 'standalone',
        orientation: 'portrait',
        background_color: '#1b1240',
        theme_color: '#1b1240',
        icons: [
          { src: '/icons/192.png', sizes: '192x192', type: 'image/png' },
          { src: '/icons/512.png', sizes: '512x512', type: 'image/png' },
          { src: '/icons/maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,svg,png,woff2,wav,json}'],
        navigateFallback: '/index.html',
        maximumFileSizeToCacheInBytes: 4 * 1024 * 1024,
      },
    }),
  ],
  server: { host: true },
})
