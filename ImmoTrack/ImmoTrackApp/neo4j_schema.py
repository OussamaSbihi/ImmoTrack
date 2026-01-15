from ImmoTrackApp.neo4j_driver import Neo4jDriver
from datetime import datetime
import bcrypt

def create_admin():
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:

        # Vérifier si admin existe
        res = session.run("""
        MATCH (u:User {role:'ADMIN'})
        RETURN u
        """)
        if res.single():
            print("Admin already exists")
            return

        password = "admin123"
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

        session.run("""
        CREATE (u:User {
            id: randomUUID(),
            email: 'admin@immotrack.com',
            password: $password,
            role: 'ADMIN',
            is_active: true,
            created_at: datetime()
        })
        """, password=hashed)

        print("Admin created: admin@immotrack.com / admin123")
