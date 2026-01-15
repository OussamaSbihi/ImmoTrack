from neo4j import GraphDatabase
from django.conf import settings

class Neo4jDriver:
    _driver = None

    @classmethod
    def get_driver(cls):
        if cls._driver is None:
            cls._driver = GraphDatabase.driver(
                settings.NEO4J_CONFIG["URI"],
                auth=(
                    settings.NEO4J_CONFIG["USER"],
                    settings.NEO4J_CONFIG["PASSWORD"],
                )
            )
        return cls._driver

    @classmethod
    def close(cls):
        if cls._driver:
            cls._driver.close()
            cls._driver = None
