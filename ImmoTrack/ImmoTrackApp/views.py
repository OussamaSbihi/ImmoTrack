from django.shortcuts import render
from django.http import JsonResponse
from ImmoTrackApp.neo4j_driver import Neo4jDriver


def test_neo4j(request):
    driver = Neo4jDriver.get_driver()
    with driver.session() as session:
        result = session.run("RETURN 'ImmoTrack connected to Neo4j' AS msg")
        return JsonResponse({"message": result.single()["msg"]})

