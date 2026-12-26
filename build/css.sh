#!/bin/sh
# Dựng lại CSS sau khi đổi class trong HTML: sh build/css.sh
cd "$(dirname "$0")/.." || exit 1
printf '@tailwind base;\n@tailwind components;\n@tailwind utilities;\n' > build/in.css
npx -y tailwindcss@3.4.17 -c build/site.config.js -i build/in.css -o assets/css/site.css --minify
npx -y tailwindcss@3.4.17 -c build/bai-viet.config.js -i build/in.css -o assets/css/bai-viet.css --minify
rm build/in.css
