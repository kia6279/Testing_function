FROM nginx:alpine


## optional this overides the default nginx config
COPY nginx.conf /etc/nginx/conf.d/default.conf

COPY  static /usr/share/nginx/html

EXPOSE 80

