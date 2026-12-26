const config = {
      theme: { extend: {
        fontFamily: { sans: ['"Be Vietnam Pro"', 'system-ui', 'sans-serif'] },
        colors: { navy: '#170A0C', carbon: '#2B1518', brand: { DEFAULT: '#B4000C', dark: '#8E000A', light: '#F5CB66' }, paper: '#F6F5F5' },
        boxShadow: { glow: '0 14px 28px -16px rgba(180,0,12,0.6)', card: '0 20px 45px -20px rgba(23,10,12,0.35)' }
      } }
    };
config.content = ["./tin-tuc/*.html"];
module.exports = config;
