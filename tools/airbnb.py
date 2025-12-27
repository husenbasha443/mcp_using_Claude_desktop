def register(app):
    """Airbnb register"""
    @app.tool()
    def airbnb_search(city: str, guests: int):
        """Simulated Airbnb search"""
        return [
            {"city": city, "guests": guests, "price": 4500, "rating": 4.7},
            {"city": city, "guests": guests, "price": 6200, "rating": 4.9},
        ]
