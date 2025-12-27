import arxiv

def register(app):
    @app.tool()
    def arxiv_search(query: str, max_results: int = 5):
        """Search arXiv papers"""
        search = arxiv.Search(query=query, max_results=max_results)
        return [
            {
                "title": p.title,
                "authors": [a.name for a in p.authors],
                "pdf_url": p.pdf_url,
            }
            for p in search.results()
        ]
