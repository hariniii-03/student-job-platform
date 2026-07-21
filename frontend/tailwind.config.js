/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        // Primary brand color used across buttons, links, active states
        brand: {
          50: "#eef4ff",
          100: "#dbe7ff",
          500: "#3b5bdb",
          600: "#2f4bb3",
          700: "#243a8a",
        },
      },
    },
  },
  plugins: [],
};
