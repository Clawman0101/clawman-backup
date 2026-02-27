#!/usr/bin/env python3
"""
Website Generator - Generate static sites from config dictionaries
Usage: python generate.py
"""

import os
import json
from datetime import datetime

# ============================================================
# SITE CONFIGURATION - Edit this to generate your sites
# ============================================================

SITES = {
    "savvy-beard": {
        "name": "SAVVY BEARD CO.",
        "tagline": "Premium Beard Care",
        "subtitle": "ELEVATE YOUR LOOK",
        "description": "Crafted with the finest ingredients to nourish, condition, and style your beard.",
        "theme": {
            "primary": "#0a0a0a",
            "secondary": "#1a1a1a",
            "accent": "#c9a962",  # Gold
            "text": "#ffffff",
            "text_muted": "#a0a0a0"
        },
        "products": [
            {"name": "Premium Beard Oil", "price": 24.99, "emoji": "🧴", "category": "Oils", "desc": "Argan & jojoba blend"},
            {"name": "Beard Balm", "price": 29.99, "emoji": "🫙", "category": "Balms", "desc": "Hold & moisture"},
            {"name": "Beard Wash", "price": 18.99, "emoji": "🧼", "category": "Care", "desc": "Gentle cleansing"},
            {"name": "Complete Kit", "price": 59.99, "emoji": "🎁", "category": "Kits", "desc": "Oil + Balm + Comb"},
            {"name": "Beard Butter", "price": 34.99, "emoji": "🧈", "category": "Balms", "desc": "Deep conditioning"},
            {"name": "Beard Oil - Cedar", "price": 27.99, "emoji": "🌲", "category": "Oils", "desc": "Woody scent"}
        ],
        "features": [
            {"icon": "🌿", "title": "Natural Ingredients", "desc": "Premium oils without harsh chemicals"},
            {"icon": "⚡", "title": "Fast Acting", "desc": "Soft, hydrated beard in minutes"},
            {"icon": "🐰", "title": "Cruelty Free", "desc": "Never tested on animals"},
            {"icon": "🚚", "title": "Fast Shipping", "desc": "Free shipping on orders over $50"}
        ],
        "cta_text": "Shop Now",
        "footer_text": "© 2026 SAVVY BEARD CO. All rights reserved."
    },
    
    "crypto-bot": {
        "name": "Crypto Trading Bot",
        "tagline": "Automated Trading",
        "subtitle": "SMART STRATEGIES",
        "description": "Automated crypto trading bot with multiple strategies. Paper trade risk-free.",
        "theme": {
            "primary": "#0d1117",
            "secondary": "#161b22",
            "accent": "#58a6ff",  # Blue
            "text": "#ffffff",
            "text_muted": "#8b949e"
        },
        "products": [
            {"name": "Grid Strategy", "price": 0, "emoji": "📊", "category": "Strategy", "desc": "Buy low, sell high in ranges"},
            {"name": "Trend Following", "price": 0, "emoji": "📈", "category": "Strategy", "desc": "Follow the trend"},
            {"name": "Mean Reversion", "price": 0, "emoji": "⚖️", "category": "Strategy", "desc": "Trade back to average"},
            {"name": "Full Access", "price": 49.99, "emoji": "🚀", "category": "Bundle", "desc": "All strategies + signals"}
        ],
        "features": [
            {"icon": "🎮", "title": "Paper Trading", "desc": "Test strategies with $10k virtual"},
            {"icon": "📊", "title": "Backtesting", "desc": "Test on historical data"},
            {"icon": "🔒", "title": "Secure", "desc": "API keys stay on your machine"},
            {"icon": "⚡", "title": "Fast", "desc": "Real-time execution"}
        ],
        "cta_text": "Get Started",
        "footer_text": "© 2026 Crypto Bot. Trade responsibly."
    },
    
    "portfolio": {
        "name": "John Doe",
        "tagline": "Full Stack Developer",
        "subtitle": "BUILDING THINGS",
        "description": "I build beautiful, functional websites and applications.",
        "theme": {
            "primary": "#1a1a2e",
            "secondary": "#16213e",
            "accent": "#e94560",  # Pink/Red
            "text": "#ffffff",
            "text_muted": "#a0a0a0"
        },
        "products": [
            {"name": "E-Commerce Sites", "price": 0, "emoji": "🛒", "category": "Service", "desc": "Online stores that sell"},
            {"name": "Web Apps", "price": 0, "emoji": "🌐", "category": "Service", "desc": "Custom web applications"},
            {"name": "API Development", "price": 0, "emoji": "🔌", "category": "Service", "desc": "Backend integrations"},
            {"name": "Consulting", "price": 100, "emoji": "💬", "category": "Service", "desc": "1-hour session"}
        ],
        "features": [
            {"icon": "⚛️", "title": "React", "desc": "Modern frontend"},
            {"icon": "🐍", "title": "Python", "desc": "Backend & automation"},
            {"icon": "🗄️", "title": "Databases", "desc": "SQL & NoSQL"},
            {"icon": "☁️", "title": "Cloud", "desc": "AWS & deployment"}
        ],
        "cta_text": "Contact Me",
        "footer_text": "© 2026 John Doe. Built with code."
    }
}


# ============================================================
# TEMPLATE GENERATOR
# ============================================================

def generate_site(slug, config):
    """Generate a complete HTML site from config."""
    
    theme = config["theme"]
    products = config["products"]
    features = config["features"]
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{config['name']} | {config['tagline']}</title>
    <meta name="description" content="{config['description']}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: {theme['primary']};
            --secondary: {theme['secondary']};
            --surface: #252525;
            --accent: {theme['accent']};
            --text: {theme['text']};
            --text-secondary: {theme['text_muted']};
        }}
        
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        html {{ scroll-behavior: smooth; }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--primary);
            color: var(--text);
            line-height: 1.6;
        }}
        
        .bg-pattern {{
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            pointer-events: none;
            z-index: 0;
            opacity: 0.5;
            background: 
                radial-gradient(ellipse at 20% 80%, {theme['accent']}22 0%, transparent 50%),
                radial-gradient(ellipse at 80% 20%, {theme['accent']}18 0%, transparent 50%);
        }}
        
        header {{
            position: fixed;
            top: 0; left: 0; right: 0;
            z-index: 1000;
            background: rgba(10, 10, 10, 0.9);
            backdrop-filter: blur(20px);
            border-bottom: 1px solid {theme['accent']}33;
            padding: 1rem 2rem;
        }}
        
        .header-inner {{
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .logo {{
            font-family: 'Bebas Neue', sans-serif;
            font-size: 1.8rem;
            letter-spacing: 3px;
            color: {theme['accent']};
        }}
        
        .logo span {{
            display: block;
            font-size: 0.65rem;
            letter-spacing: 5px;
            color: var(--text-secondary);
            font-family: 'Inter', sans-serif;
            font-weight: 400;
        }}
        
        nav {{ display: flex; gap: 2rem; align-items: center; }}
        nav a {{
            color: var(--text-secondary);
            text-decoration: none;
            font-size: 0.9rem;
            font-weight: 500;
            transition: color 0.3s;
        }}
        nav a:hover {{ color: var(--accent); }}
        
        .cta-btn {{
            background: var(--accent);
            color: var(--primary);
            padding: 0.75rem 1.5rem;
            border-radius: 4px;
            text-decoration: none;
            font-weight: 600;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            transition: all 0.3s;
        }}
        .cta-btn:hover {{
            background: {theme['accent']};
            filter: brightness(1.2);
            transform: translateY(-2px);
        }}
        
        .hero {{
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
            padding: 6rem 2rem 4rem;
        }}
        
        .hero-content {{
            text-align: center;
            max-width: 800px;
            position: relative;
            z-index: 1;
        }}
        
        .hero h1 {{
            font-family: 'Bebas Neue', sans-serif;
            font-size: clamp(3rem, 10vw, 6rem);
            letter-spacing: 8px;
            line-height: 1.1;
            margin-bottom: 1rem;
            color: {theme['accent']};
        }}
        
        .hero-subtitle {{
            font-size: 1.25rem;
            color: var(--text-secondary);
            margin-bottom: 2rem;
            letter-spacing: 2px;
            text-transform: uppercase;
        }}
        
        .hero-desc {{
            font-size: 1.1rem;
            color: var(--text-secondary);
            max-width: 500px;
            margin: 0 auto 2.5rem;
        }}
        
        .hero-buttons {{
            display: flex;
            gap: 1rem;
            justify-content: center;
            flex-wrap: wrap;
        }}
        
        .btn-primary {{
            background: var(--accent);
            color: var(--primary);
            padding: 1rem 2.5rem;
            border-radius: 4px;
            text-decoration: none;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1px;
            transition: all 0.3s;
            border: none;
            cursor: pointer;
            font-size: 0.9rem;
        }}
        
        .btn-primary:hover {{
            filter: brightness(1.2);
            transform: translateY(-3px);
            box-shadow: 0 10px 30px {theme['accent']}50;
        }}
        
        .btn-secondary {{
            background: transparent;
            color: var(--accent);
            padding: 1rem 2.5rem;
            border-radius: 4px;
            text-decoration: none;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1px;
            transition: all 0.3s;
            border: 2px solid var(--accent);
            cursor: pointer;
            font-size: 0.9rem;
        }}
        
        .btn-secondary:hover {{
            background: var(--accent);
            color: var(--primary);
        }}
        
        .section {{
            padding: 6rem 2rem;
            position: relative;
            z-index: 1;
        }}
        
        .container {{ max-width: 1200px; margin: 0 auto; }}
        
        .section-header {{
            text-align: center;
            margin-bottom: 4rem;
        }}
        
        .section-title {{
            font-family: 'Bebas Neue', sans-serif;
            font-size: 2.5rem;
            letter-spacing: 4px;
            color: var(--accent);
            margin-bottom: 0.5rem;
        }}
        
        .section-subtitle {{ color: var(--text-secondary); font-size: 1rem; }}
        
        .products-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 2rem;
        }}
        
        .product-card {{
            background: var(--secondary);
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid {theme['accent']}18;
            transition: all 0.4s;
        }}
        
        .product-card:hover {{
            transform: translateY(-8px);
            border-color: var(--accent);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3), 0 0 60px {theme['accent']}18;
        }}
        
        .product-image {{
            height: 180px;
            background: linear-gradient(135deg, var(--surface) 0%, var(--secondary) 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 4rem;
        }}
        
        .product-info {{ padding: 1.5rem; }}
        
        .product-category {{
            color: var(--accent);
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 2px;
            margin-bottom: 0.5rem;
        }}
        
        .product-name {{ font-size: 1.25rem; font-weight: 600; margin-bottom: 0.5rem; }}
        
        .product-desc {{ color: var(--text-secondary); font-size: 0.9rem; margin-bottom: 1rem; }}
        
        .product-footer {{
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .product-price {{ font-size: 1.5rem; font-weight: 700; color: var(--accent); }}
        
        .add-btn {{
            background: var(--accent);
            color: var(--primary);
            border: none;
            padding: 0.6rem 1.2rem;
            border-radius: 4px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }}
        .add-btn:hover {{ filter: brightness(1.2); }}
        
        .features {{ background: var(--secondary); }}
        
        .features-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
        }}
        
        .feature-card {{ text-align: center; padding: 2rem; }}
        
        .feature-icon {{
            width: 70px; height: 70px;
            background: linear-gradient(135deg, var(--accent) 0%, {theme['accent']}99 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 1.5rem;
            font-size: 1.8rem;
        }}
        
        .feature-title {{ font-size: 1.2rem; font-weight: 600; margin-bottom: 0.5rem; }}
        
        .feature-desc {{ color: var(--text-secondary); font-size: 0.9rem; }}
        
        footer {{
            background: var(--secondary);
            padding: 3rem 2rem;
            text-align: center;
            border-top: 1px solid {theme['accent']}33;
            position: relative;
            z-index: 1;
        }}
        
        .footer-text {{ color: var(--text-secondary); font-size: 0.85rem; }}
        
        .cart-badge {{
            position: fixed;
            top: 1.5rem;
            right: 1.5rem;
            background: var(--accent);
            color: var(--primary);
            width: 24px;
            height: 24px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.75rem;
            font-weight: 700;
            z-index: 999;
            cursor: pointer;
        }}
        
        @media (max-width: 768px) {{
            nav {{ display: none; }}
            .hero h1 {{ letter-spacing: 4px; }}
            .section {{ padding: 4rem 1rem; }}
        }}
        
        /* Cart Sidebar */
        .cart-overlay {{
            position: fixed; inset: 0;
            background: rgba(0, 0, 0, 0.7);
            z-index: 2000;
            opacity: 0; visibility: hidden;
            transition: all 0.3s;
        }}
        .cart-overlay.open {{ opacity: 1; visibility: visible; }}
        
        .cart-sidebar {{
            position: fixed;
            top: 0; right: -400px;
            width: 400px; max-width: 100%;
            height: 100%;
            background: var(--secondary);
            z-index: 2001;
            transition: right 0.3s;
            display: flex;
            flex-direction: column;
        }}
        .cart-sidebar.open {{ right: 0; }}
        
        .cart-header {{
            padding: 1.5rem;
            border-bottom: 1px solid {theme['accent']}33;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .cart-title {{
            font-family: 'Bebas Neue', sans-serif;
            font-size: 1.5rem;
            letter-spacing: 2px;
            color: var(--accent);
        }}
        
        .cart-close {{
            background: none; border: none;
            color: var(--text);
            font-size: 1.5rem;
            cursor: pointer;
        }}
        
        .cart-items {{ flex: 1; overflow-y: auto; padding: 1rem; }}
        
        .cart-item {{
            display: flex; gap: 1rem;
            padding: 1rem;
            background: var(--surface);
            border-radius: 8px;
            margin-bottom: 1rem;
        }}
        
        .cart-item-img {{
            width: 60px; height: 60px;
            background: var(--primary);
            border-radius: 6px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
        }}
        
        .cart-item-details {{ flex: 1; }}
        .cart-item-name {{ font-weight: 600; margin-bottom: 0.25rem; }}
        .cart-item-price {{ color: var(--accent); }}
        .cart-item-qty {{ display: flex; align-items: center; gap: 0.5rem; margin-top: 0.5rem; }}
        
        .qty-btn {{
            width: 28px; height: 28px;
            background: var(--primary);
            border: none; color: var(--text);
            border-radius: 4px;
            cursor: pointer;
            font-size: 1rem;
        }}
        
        .cart-footer {{
            padding: 1.5rem;
            border-top: 1px solid {theme['accent']}33;
        }}
        
        .cart-total {{
            display: flex;
            justify-content: space-between;
            font-size: 1.25rem;
            font-weight: 700;
            margin-bottom: 1rem;
        }}
        .cart-total span:last-child {{ color: var(--accent); }}
        
        .checkout-btn {{
            width: 100%; padding: 1rem;
            background: var(--accent);
            color: var(--primary);
            border: none;
            border-radius: 4px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1px;
            cursor: pointer;
            transition: all 0.3s;
        }}
        .checkout-btn:hover {{ filter: brightness(1.2); }}
    </style>
</head>
<body>
    <div class="bg-pattern"></div>
    
    <header>
        <div class="header-inner">
            <div class="logo">{config['name']}</div>
            <nav>
                <a href="#products">Products</a>
                <a href="#features">Features</a>
                <a href="#contact">Contact</a>
                <a href="#" class="cta-btn" onclick="toggleCart(event)">{config['cta_text']}</a>
            </nav>
        </div>
    </header>
    
    <div class="cart-badge" id="cartBadge" onclick="toggleCart(event)">0</div>
    
    <section class="hero">
        <div class="hero-content">
            <h1>{config['subtitle'].replace(' ', '<br>')}</h1>
            <p class="hero-subtitle">{config['tagline']}</p>
            <p class="hero-desc">{config['description']}</p>
            <div class="hero-buttons">
                <a href="#products" class="btn-primary">{config['cta_text']}</a>
                <a href="#features" class="btn-secondary">Learn More</a>
            </div>
        </div>
    </section>
    
    <section class="section" id="products">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">OUR PRODUCTS</h2>
                <p class="section-subtitle">{config['tagline']}</p>
            </div>
            <div class="products-grid" id="productsGrid"></div>
        </div>
    </section>
    
    <section class="section features" id="features">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">WHY CHOOSE US</h2>
            </div>
            <div class="features-grid">
                {''.join([f'''
                <div class="feature-card">
                    <div class="feature-icon">{f['icon']}</div>
                    <h3 class="feature-title">{f['title']}</h3>
                    <p class="feature-desc">{f['desc']}</p>
                </div>''' for f in features])}
            </div>
        </div>
    </section>
    
    <footer id="contact">
        <p class="footer-text">{config['footer_text']}</p>
    </footer>
    
    <div class="cart-overlay" id="cartOverlay" onclick="toggleCart(event)"></div>
    <div class="cart-sidebar" id="cartSidebar">
        <div class="cart-header">
            <h3 class="cart-title">YOUR CART</h3>
            <button class="cart-close" onclick="toggleCart(event)">✕</button>
        </div>
        <div class="cart-items" id="cartItems">
            <p style="color: var(--text-secondary); text-align: center; padding: 2rem;">Your cart is empty</p>
        </div>
        <div class="cart-footer">
            <div class="cart-total">
                <span>Total</span>
                <span id="cartTotal">$0.00</span>
            </div>
            <button class="checkout-btn" onclick="checkout()">Checkout</button>
        </div>
    </div>

    <script>
        const products = {json.dumps(products)};
        let cart = JSON.parse(localStorage.getItem('{slug}Cart')) || [];
        
        function renderProducts() {{
            const grid = document.getElementById('productsGrid');
            grid.innerHTML = products.map(p => `
                <div class="product-card">
                    <div class="product-image">${{p.emoji}}</div>
                    <div class="product-info">
                        <div class="product-category">${{p.category}}</div>
                        <div class="product-name">${{p.name}}</div>
                        <div class="product-desc">${{p.desc}}</div>
                        <div class="product-footer">
                            <div class="product-price">${{p.price > 0 ? '$' + p.price : 'Free'}}</div>
                            <button class="add-btn" onclick="addToCart(${{p.id}})">${{p.price > 0 ? 'Add' : 'Get'}}</button>
                        </div>
                    </div>
                </div>
            `).join('');
        }}
        
        function addToCart(id) {{
            const product = products.find(p => p.id === id);
            const existing = cart.find(i => i.id === id);
            if (existing) {{ existing.qty++; }}
            else {{ cart.push({{ ...product, qty: 1 }}); }}
            saveCart(); updateCartUI();
        }}
        
        function updateQty(id, delta) {{
            const item = cart.find(i => i.id === id);
            if (item) {{
                item.qty += delta;
                if (item.qty <= 0) {{ cart = cart.filter(i => i.id !== id); }}
                saveCart(); updateCartUI();
            }}
        }}
        
        function saveCart() {{ localStorage.setItem('{slug}Cart', JSON.stringify(cart)); }}
        
        function updateCartUI() {{
            const total = cart.reduce((sum, i) => sum + i.price * i.qty, 0);
            const count = cart.reduce((sum, i) => sum + i.qty, 0);
            document.getElementById('cartBadge').textContent = count;
            document.getElementById('cartTotal').textContent = '$' + total.toFixed(2);
            
            const itemsEl = document.getElementById('cartItems');
            if (cart.length === 0) {{
                itemsEl.innerHTML = '<p style="color: var(--text-secondary); text-align: center; padding: 2rem;">Your cart is empty</p>';
            }} else {{
                itemsEl.innerHTML = cart.map(i => `
                    <div class="cart-item">
                        <div class="cart-item-img">${{i.emoji}}</div>
                        <div class="cart-item-details">
                            <div class="cart-item-name">${{i.name}}</div>
                            <div class="cart-item-price">${{i.price > 0 ? '$' + i.price : 'Free'}}</div>
                            <div class="cart-item-qty">
                                <button class="qty-btn" onclick="updateQty(${{i.id}}, -1)">-</button>
                                <span>${{i.qty}}</span>
                                <button class="qty-btn" onclick="updateQty(${{i.id}}, 1)">+</button>
                            </div>
                        </div>
                    </div>
                `).join('');
            }}
        }}
        
        function toggleCart(e) {{
            if (e) e.preventDefault();
            document.getElementById('cartOverlay').classList.toggle('open');
            document.getElementById('cartSidebar').classList.toggle('open');
        }}
        
        function checkout() {{
            if (cart.length === 0) {{ alert('Your cart is empty!'); return; }}
            const total = cart.reduce((sum, i) => sum + i.price * i.qty, 0);
            alert(`Order placed! Total: $${{total.toFixed(2)}}\\n\\nThank you!`);
            cart = []; saveCart(); updateCartUI(); toggleCart();
        }}
        
        renderProducts(); updateCartUI();
    </script>
</body>
</html>'''
    
    return html


def main():
    """Generate all sites from config."""
    
    output_dir = "generated"
    os.makedirs(output_dir, exist_ok=True)
    
    print("🌐 Website Generator")
    print("=" * 40)
    
    for slug, config in SITES.items():
        print(f"\n📦 Generating: {slug}")
        
        html = generate_site(slug, config)
        
        filename = os.path.join(output_dir, f"{slug}.html")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html)
        
        print(f"   ✅ Created: {filename}")
    
    print("\n" + "=" * 40)
    print(f"🎉 Generated {len(SITES)} sites in /{output_dir}/")
    print("\nSites:")
    for slug in SITES:
        print(f"  • {slug}.html")


if __name__ == "__main__":
    main()
