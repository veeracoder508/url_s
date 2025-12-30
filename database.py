from config import db
from config import Column, Integer, String

class URL(db.Model):
    id = Column(Integer, primary_key=True)
    url = Column(String(500), nullable=False)
    s_url = Column(String(32), unique=True, nullable=False)

    def __repr__(self):
        return f"{self.url} -> {self.s_url}"

def get_url(target_hash):
    u = URL.query.filter_by(s_url=target_hash).first()
    return u.url if u else None