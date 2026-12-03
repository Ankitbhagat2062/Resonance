import random
from flask import g, abort
from app.controllers.base_controller import BaseController
from app.models.activity import ActivityModel
from app.services.blog_data import BLOG_ARTICLES, BLOG_MAP
from app.services.calculators import CALCULATOR_CATALOG


class BlogController(BaseController):
    """Protected controller for /blog index and /blog/<articleid> detail pages."""

    @classmethod
    def index(cls):
        featured = BLOG_ARTICLES[0]
        random_calculators = random.sample(CALCULATOR_CATALOG, k=min(3, len(CALCULATOR_CATALOG)))
        blog_faqs = [
            {
                "q": "Who authors the Resonance Care Journal?",
                "a": "Articles are curated around veterinary nutrition, canine orthopedic development, and longevity research.",
            },
            {
                "q": "Do my most-read articles appear in my profile?",
                "a": "Yes. Reading any article logs your interest so your Profile tracks your top reading topics.",
            },
        ]
        return cls.render(
            "blog/index.html",
            featured_article=featured,
            articles=BLOG_ARTICLES,
            random_calculators=random_calculators,
            page_faqs=blog_faqs,
            active_nav="blog",
        )

    @classmethod
    def article(cls, article_id: str):
        article = BLOG_MAP.get(article_id)
        if not article:
            abort(404)

        ActivityModel.record(g.current_user["id"], "blog", article["id"], article["title"])
        related_articles = [a for a in BLOG_ARTICLES if a["id"] != article["id"]][:2]
        random_calculators = random.sample(CALCULATOR_CATALOG, k=min(3, len(CALCULATOR_CATALOG)))

        return cls.render(
            "blog/article.html",
            article=article,
            related_articles=related_articles,
            random_calculators=random_calculators,
            page_faqs=article["faqs"],
            active_nav="blog",
        )
