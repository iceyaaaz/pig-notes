from fastapi.testclient import TestClient
import pytest
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker

from database import Base
from deps import get_db
from main import app


test_engine = create_engine('sqlite://',connect_args={'check_same_thread': False},
                            poolclass=StaticPool)
TestSession = sessionmaker(bind = test_engine)

@pytest.fixture
def client():
    Base.metadata.create_all(test_engine)

    def override_get_db():
        db = TestSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    Base.metadata.drop_all(test_engine)

def test_create_and_get_pen(client):
    r = client.post('/pens',json={'name':'A1','pig_count':20})
    assert r.status_code ==201
    pid = r.json()['id']
    assert client.get(f'/pens/{pid}').json()['name'] == 'A1'

def test_duplicate_name(client):
    client.post('/pens',json={'name':'A1'})
    assert client.post('/pens',json={'name':'A1'}).status_code == 409

def test_pen_not_found(client):
    assert client.get('/pens/999').status_code ==404

def test_stats(client):
    pid = client.post('/pens',json={'name':'A1','pig_count':10}).json()['id']
    client.post(f'/pens/{pid}/feeds',json={'feed_kg':30})
    client.post(f'/pens/{pid}/feeds',json={'feed_kg':20})    
    assert client.get(f'/pens/{pid}/stats').json()['total_kg']== 50      
    