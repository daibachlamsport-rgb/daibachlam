const config = {
      theme: {
        extend: {
          fontFamily: { sans: ['"Be Vietnam Pro"', 'system-ui', 'sans-serif'], mono: ['"Be Vietnam Pro"', 'system-ui', 'sans-serif'] },
          borderRadius: { xl: '6px', '2xl': '8px', '3xl': '12px' },
          colors: {
            navy: '#170A0C',
            carbon: '#2B1518',
            brand: { DEFAULT: '#B4000C', dark: '#8E000A', light: '#F5CB66' },
            cyan: { 100: '#FBEBC2', 200: '#F9DE9A', 300: '#F5CB66', 400: '#EDB93A', 500: '#D99E16', 600: '#A87408' },
            paper: '#F6F5F5'
          },
          boxShadow: {
            glow: '0 14px 28px -16px rgba(180,0,12,0.6)',
            card: '0 20px 45px -20px rgba(23,10,12,0.35)'
          }
        }
      }
    };
config.content = ["./index.html"];
module.exports = config;
