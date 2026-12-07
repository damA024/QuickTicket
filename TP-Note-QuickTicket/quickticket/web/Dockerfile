FROM nginx:1.28-alpine
COPY default.conf.template /etc/nginx/templates/default.conf.template
COPY public/ /usr/share/nginx/html/
EXPOSE 80
COPY proxy-timeouts.conf /etc/nginx/conf.d/00-proxy-timeouts.conf
