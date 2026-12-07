import { defineConfig } from "vite";
import { resolve } from "path";

export default defineConfig({
  base: "./",
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, "index.html"),
        lookbook: resolve(__dirname, "lookbook/index.html"),
        custom: resolve(__dirname, "custom/index.html"),
        story: resolve(__dirname, "story/index.html"),
        enquire: resolve(__dirname, "enquire/index.html"),
        services: resolve(__dirname, "services.html"),
        contact: resolve(__dirname, "contact.html"),
        missing: resolve(__dirname, "404.html"),
      },
    },
  },
});
