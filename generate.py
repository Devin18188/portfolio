#!/usr/bin/env python3
"""
个人网站生成器
用法: python generate.py
会读取 config.json，自动生成四个 HTML 页面
"""
import json, os, re, shutil
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent

def load_config():
    with open(BASE / "config.json", encoding="utf-8") as f:
        return json.load(f)

def skill_tags_html(skills):
    return "".join(f'<span class="skill-tag">{s}</span>' for s in skills)

def project_tag_html(tags):
    return "".join(f'<span class="project-tag">{t}</span>' for t in tags)

def project_card_html(p):
    demo_btn = (
        f'<a href="{p["demo"]}" class="btn btn-primary btn-sm" target="_blank" rel="noopener">'
        '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
        '<path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'
        '<polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>'
        '在线演示</a>'
    ) if p.get("demo") else ""

    github_btn = (
        f'<a href="{p["github"]}" class="btn btn-outline btn-sm" target="_blank" rel="noopener">'
        '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
        '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 '
        '6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 '
        '2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 '
        '5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/></svg>'
        'GitHub</a>'
    ) if p.get("github") else ""

    return f"""
        <div class="card project-card animate-in" data-category="{p['category']}">
          <div class="project-img">
            <img src="{p['image']}" alt="{p['name']}" loading="lazy">
            <div class="project-img-overlay"></div>
            <span class="project-category-badge">{p['category']}</span>
          </div>
          <div class="project-body">
            <h3 class="project-name">{p['name']}</h3>
            <p class="project-desc">{p['description']}</p>
            <div class="project-tags">{project_tag_html(p['tags'])}</div>
            <div class="project-links">{demo_btn}{github_btn}</div>
          </div>
        </div>"""

def timeline_item_html(exp):
    return f"""
            <div class="timeline-item">
              <div class="timeline-dot"></div>
              <div class="timeline-period">{exp['period']}</div>
              <div class="timeline-title">{exp['role']}</div>
              <div class="timeline-company">{exp['company']}</div>
              <div class="timeline-desc">{exp['description']}</div>
            </div>"""

def generate_index(cfg):
    p = cfg["personal"]
    sk = cfg["skills"]
    st = cfg["stats"]
    seo = cfg["seo"]
    featured = [proj for proj in cfg["projects"] if proj.get("featured")][:3]

    featured_html = "".join(project_card_html(proj) for proj in featured)
    initials = p["name"][0] + (p["name"][1] if len(p["name"]) > 1 else "")

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{p['name']} - {p['title']}</title>
  <meta name="description" content="{seo['description']}">
  <meta name="keywords" content="{seo['keywords']}">
  <meta property="og:title" content="{p['name']} - {p['title']}">
  <meta property="og:description" content="{p['tagline']}">
  <meta property="og:type" content="website">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
  <style>
    .featured-projects {{ padding: 100px 0; background: var(--bg-secondary); }}
    .tech-marquee {{ padding: 60px 0; overflow: hidden; border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); background: var(--bg-secondary); }}
    .marquee-track {{ display: flex; gap: 48px; animation: marquee 25s linear infinite; white-space: nowrap; }}
    @keyframes marquee {{ to {{ transform: translateX(-50%); }} }}
    .marquee-item {{ display: flex; align-items: center; gap: 10px; color: var(--text-muted); font-size: 0.9rem; font-weight: 500; }}
    .cta-section {{ padding: 120px 0; text-align: center; position: relative; overflow: hidden; }}
    .cta-section::before {{ content: ''; position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 50%, rgba(99,102,241,0.12) 0%, transparent 70%); }}
    .cta-section .container {{ position: relative; }}
    .mini-project {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 24px; }}
    @media (max-width: 900px) {{ .mini-project {{ grid-template-columns: 1fr; }} }}
  </style>
</head>
<body>
  <nav class="nav">
    <div class="nav-inner">
      <a href="index.html" class="nav-logo">{initials}</a>
      <div class="nav-links">
        <a href="index.html" class="nav-link active">首页</a>
        <a href="about.html" class="nav-link">关于我</a>
        <a href="projects.html" class="nav-link">项目</a>
        <a href="contact.html" class="nav-link nav-cta">联系我</a>
      </div>
      <div class="nav-hamburger" role="button" aria-label="菜单"><span></span><span></span><span></span></div>
    </div>
  </nav>

  <section class="hero">
    <div class="hero-bg">
      <div class="hero-orb hero-orb-1"></div>
      <div class="hero-orb hero-orb-2"></div>
      <div class="hero-orb hero-orb-3"></div>
      <div class="hero-grid"></div>
    </div>
    <div class="hero-inner">
      <div class="hero-text">
        <div class="hero-badge"><span class="hero-badge-dot"></span>可接受新项目合作</div>
        <h1 class="hero-title">你好，我是<br><span class="name">{p['name']}</span></h1>
        <p class="hero-subtitle">{p['title']}</p>
        <p class="hero-desc">{p['tagline']}。专注于高性能 Web 应用、优美的用户界面和可扩展的后端架构。</p>
        <div class="hero-actions">
          <a href="projects.html" class="btn btn-primary">查看我的项目</a>
          <a href="contact.html" class="btn btn-outline">联系我</a>
        </div>
      </div>
      <div class="hero-visual">
        <div class="hero-avatar-wrap">
          <div class="hero-avatar-ring"></div>
          <img src="{p['avatar']}" alt="{p['name']}" class="hero-avatar-img">
          <div class="hero-stats left">
            <div class="stat-pill">
              <div class="stat-pill-num counter" data-target="{st['yearsExperience']}" data-suffix="+">{st['yearsExperience']}+</div>
              <div class="stat-pill-label">年经验</div>
            </div>
            <div class="stat-pill">
              <div class="stat-pill-num counter" data-target="{st['projectsCompleted']}" data-suffix="+">{st['projectsCompleted']}+</div>
              <div class="stat-pill-label">完成项目</div>
            </div>
          </div>
          <div class="hero-stats right">
            <div class="stat-pill">
              <div class="stat-pill-num counter" data-target="{st['githubStars']}" data-suffix="★">{st['githubStars']}★</div>
              <div class="stat-pill-label">GitHub Stars</div>
            </div>
            <div class="stat-pill">
              <div class="stat-pill-num counter" data-target="{st['coffeePerDay']}" data-suffix="☕">{st['coffeePerDay']}☕</div>
              <div class="stat-pill-label">日均咖啡</div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="hero-scroll"><div class="scroll-indicator"></div>向下滚动</div>
  </section>

  <div class="tech-marquee">
    <div class="marquee-track">
      {"".join(f'<span class="marquee-item">🔹 {s}</span>' for s in sk['frontend'] + sk['backend'] + sk['devops'])}
      {"".join(f'<span class="marquee-item">🔹 {s}</span>' for s in sk['frontend'] + sk['backend'] + sk['devops'])}
    </div>
  </div>

  <section class="section" id="skills">
    <div class="container">
      <div class="section-header">
        <div class="section-tag animate-in">我的专长</div>
        <h2 class="section-title animate-in">用工具<span class="highlight">打造价值</span></h2>
      </div>
      <div class="skills-grid">
        <div class="card skill-card animate-in">
          <div class="skill-icon purple">🎨</div>
          <h3>前端开发</h3>
          <div class="skill-tags">{skill_tags_html(sk['frontend'])}</div>
        </div>
        <div class="card skill-card animate-in">
          <div class="skill-icon cyan">⚙️</div>
          <h3>后端开发</h3>
          <div class="skill-tags">{skill_tags_html(sk['backend'])}</div>
        </div>
        <div class="card skill-card animate-in">
          <div class="skill-icon green">🚀</div>
          <h3>DevOps & 云</h3>
          <div class="skill-tags">{skill_tags_html(sk['devops'])}</div>
        </div>
        <div class="card skill-card animate-in">
          <div class="skill-icon pink">🛠️</div>
          <h3>工具与协作</h3>
          <div class="skill-tags">{skill_tags_html(sk['tools'])}</div>
        </div>
      </div>
    </div>
  </section>

  <section class="featured-projects">
    <div class="container">
      <div class="section-header">
        <div class="section-tag animate-in">精选作品</div>
        <h2 class="section-title animate-in">我的<span class="highlight">代表项目</span></h2>
      </div>
      <div class="mini-project">{featured_html}</div>
      <div style="text-align:center;margin-top:48px;">
        <a href="projects.html" class="btn btn-outline">查看全部项目</a>
      </div>
    </div>
  </section>

  <section class="cta-section">
    <div class="container">
      <div class="section-tag animate-in">开始合作</div>
      <h2 style="font-size:clamp(2rem,4vw,3.5rem);font-weight:900;letter-spacing:-0.03em;margin-bottom:20px;" class="animate-in">
        有好点子？让我们一起<span style="background:var(--gradient-text);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">把它变成现实</span>
      </h2>
      <p style="color:var(--text-secondary);font-size:1.1rem;max-width:500px;margin:0 auto 40px;" class="animate-in">{p['bio'][:80]}...</p>
      <div style="display:flex;gap:16px;justify-content:center;flex-wrap:wrap;" class="animate-in">
        <a href="contact.html" class="btn btn-primary">发送消息</a>
        <a href="about.html" class="btn btn-outline">了解更多</a>
      </div>
    </div>
  </section>

  <footer class="footer">
    <div class="container">
      <div class="footer-inner">
        <span class="footer-logo">{initials}</span>
        <span class="footer-text">© {datetime.now().year} {p['name']}. 用 ❤️ 构建</span>
        <div class="footer-links">
          <a href="about.html" class="footer-link">关于</a>
          <a href="projects.html" class="footer-link">项目</a>
          <a href="contact.html" class="footer-link">联系</a>
        </div>
      </div>
    </div>
  </footer>
  <script src="js/main.js"></script>
</body>
</html>"""
    return html

def generate_projects(cfg):
    p = cfg["personal"]
    initials = p["name"][0] + (p["name"][1] if len(p["name"]) > 1 else "")
    categories = list(dict.fromkeys(proj["category"] for proj in cfg["projects"]))
    filter_btns = '<button class="filter-btn active" data-filter="all">全部</button>\n'
    filter_btns += "\n".join(
        f'        <button class="filter-btn" data-filter="{c}">{c}</button>'
        for c in categories
    )
    all_cards = "".join(project_card_html(proj) for proj in cfg["projects"])
    year = datetime.now().year
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>项目展示 - {p['name']}</title>
  <meta name="description" content="{p['name']}的项目作品集">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <nav class="nav">
    <div class="nav-inner">
      <a href="index.html" class="nav-logo">{initials}</a>
      <div class="nav-links">
        <a href="index.html" class="nav-link">首页</a>
        <a href="about.html" class="nav-link">关于我</a>
        <a href="projects.html" class="nav-link active">项目</a>
        <a href="contact.html" class="nav-link nav-cta">联系我</a>
      </div>
      <div class="nav-hamburger" role="button" aria-label="菜单"><span></span><span></span><span></span></div>
    </div>
  </nav>
  <div class="page-hero">
    <div class="container">
      <div class="section-tag animate-in">作品集</div>
      <h1 class="page-hero-title animate-in">我的<span style="background:var(--gradient-text);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">项目</span></h1>
      <p class="page-hero-desc animate-in">每个项目背后都有一个故事，每段代码都承载着解决真实问题的思考</p>
    </div>
  </div>
  <section class="section">
    <div class="container">
      <div class="projects-filter animate-in">{filter_btns}</div>
      <div class="projects-grid">{all_cards}</div>
    </div>
  </section>
  <footer class="footer">
    <div class="container">
      <div class="footer-inner">
        <span class="footer-logo">{initials}</span>
        <span class="footer-text">© {year} {p['name']}. 用 ❤️ 构建</span>
        <div class="footer-links">
          <a href="index.html" class="footer-link">首页</a>
          <a href="about.html" class="footer-link">关于</a>
          <a href="contact.html" class="footer-link">联系</a>
        </div>
      </div>
    </div>
  </footer>
  <script src="js/main.js"></script>
</body>
</html>"""

def main():
    print("🚀 正在读取配置文件...")
    cfg = load_config()
    p = cfg["personal"]
    print(f"   姓名: {p['name']} | 职位: {p['title']}")
    print(f"   项目数: {len(cfg['projects'])} | 技能分类: {len(cfg['skills'])}")

    pages = {
        "index.html": generate_index(cfg),
        "projects.html": generate_projects(cfg),
    }

    for filename, content in pages.items():
        path = BASE / filename
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ 生成 {filename}")

    print("\n✨ 完成！about.html 和 contact.html 请手动更新个人信息。")
    print("   用浏览器打开 index.html 即可预览网站。")
    print(f"\n   网站文件位于: {BASE}")

if __name__ == "__main__":
    main()
