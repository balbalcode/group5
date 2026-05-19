module.exports = {
  apps: [
    {
      name: "group5-api",
      script: "/home/ubuntu/pnj/group5/venv/bin/uvicorn",
      args: "app.main:app --host 0.0.0.0 --port 8085",
      cwd: "/home/ubuntu/pnj/group5",
      interpreter: "none",
      env: {
        DATABASE_URL: process.env.DATABASE_URL,
      },
      watch: false,
      autorestart: true,
    },
  ],
};
