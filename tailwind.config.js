/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./web/**/templates/**/*.html",
    "./apps/**/templates/**/*.html",
  ],
  theme: {
    extend: {
      colors: {
        navy: { DEFAULT: "#1E3A8A", 700: "#1E3A8A", 800: "#172B68", 900: "#101F4D" },
        teal: { DEFAULT: "#0D9488", 600: "#0D9488", 700: "#0B7A70" },
        amber: { DEFAULT: "#D97706", 600: "#D97706", 700: "#B45F05" },
      },
      fontFamily: {
        sans: ["Inter", "ui-sans-serif", "system-ui", "sans-serif"],
      },
    },
  },
  plugins: [],
};
