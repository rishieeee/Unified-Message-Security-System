FROM node:18-alpine as build

WORKDIR /app

COPY package*.json ./
# Install dependencies (ignoring scripts to speed up if possible, but safe to run)
RUN npm install

COPY . .

# Build for production
RUN npm run build

FROM nginx:alpine

# Copy build artifacts
COPY --from=build /app/dist /usr/share/nginx/html

# Copy nginx config
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
