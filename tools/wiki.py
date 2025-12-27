import wikipedia

def register(app):
    @app.tool()
    def wiki_search(topic: str):
        """Wikipedia summary"""
        return wikipedia.summary(topic, sentences=3)
