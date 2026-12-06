FROM alpine:latest
RUN apk add bind-tools curl
CMD ["sleep", "infinity"]