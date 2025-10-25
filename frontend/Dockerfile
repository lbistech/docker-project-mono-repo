# ---------- Builder Stage ----------
FROM node:20-alpine AS builder
WORKDIR /app

# Copy dependencies and install
COPY package*.json ./
RUN npm install

# Copy source
COPY src ./src

# Build React app using automatic JSX runtime
RUN mkdir -p dist && \
    echo '<!doctype html><html><head><meta charset="UTF-8"><title>Mini-Shop</title></head><body><div id="root"></div><script src="/bundle.js"></script></body></html>' > dist/index.html && \
    npx esbuild src/index.jsx \
      --bundle \
      --outfile=dist/bundle.js \
      --loader:.jsx=jsx \
      --jsx=automatic

# ---------- Runtime Stage ----------
FROM nginx:alpine
COPY nginx.conf /etc/nginx/nginx.conf
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
