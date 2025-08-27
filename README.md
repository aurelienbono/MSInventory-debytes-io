
# MSInventory – Backend 

Django microservice to manage products, locations, stock moves, and inventory levels.
API secured with JWT.

---

## Run with Docker Compose

```bash
git clone https:github.com/aurelienbono/msinventory-debytes-io.git
cd msinventory-debytes-io
docker-compose up --build
```

* PostgreSQL: `dima/dima@db:5432` (pre-configured in Docker Compose)
* Django backend available at: `http://127.0.0.1:8000`
* Swagger / Docs: `http://127.0.0.1:8000/api/schema/swagger/`
* redoc / Docs: `http://127.0.0.1:8000/api/schema/redoc/`

