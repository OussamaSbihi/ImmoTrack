from ImmoTrackApp.neo4j_driver import Neo4jDriver
import bcrypt


def create_user(email, password, role, entreprise=None, domaine=None, full_name=""):
    driver = Neo4jDriver.get_driver()
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    with driver.session() as session:
        session.run("""
        CREATE (u:User {
            id: randomUUID(),
            email: $email,
            password: $password,
            role: $role,
            is_active: false,
            full_name: $full_name,
            entreprise: $entreprise,
            domaine_travail: $domaine,
            created_at: datetime()
        })
        """,
        email=email,
        password=hashed,
        role=(role or "").upper(),
        entreprise=entreprise or "",
        domaine=domaine or "",
        full_name=full_name or ""
        )


def get_user_by_email(email):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        res = session.run("""
        MATCH (u:User {email:$email})
        RETURN u
        """, email=email)

        record = res.single()
        return record["u"] if record else None


def get_user_role(user_id):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        res = session.run("""
        MATCH (u:User {id:$uid})
        RETURN u.role AS role
        """, uid=user_id)

        record = res.single()
        return record["role"] if record and "role" in record else None
