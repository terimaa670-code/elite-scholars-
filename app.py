from flask import Flask, render_template_string

app = Flask(__name__)

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Elite Scholar Tuition | Learn • Achieve • Excel</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, Helvetica, sans-serif;
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            background: #070b16;
            color: white;
            overflow-x: hidden;
        }

        /* NAVBAR */
        nav {
            width: 100%;
            position: fixed;
            top: 0;
            z-index: 1000;
            padding: 18px 7%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: rgba(7,11,22,0.75);
            backdrop-filter: blur(15px);
            border-bottom: 1px solid rgba(255,255,255,0.08);
        }

        .logo {
            font-size: 24px;
            font-weight: 800;
            color: #fff;
        }

        .logo span {
            color: #5da9ff;
        }

        nav ul {
            list-style: none;
            display: flex;
            gap: 30px;
        }

        nav a {
            text-decoration: none;
            color: #d9e3f5;
            font-size: 15px;
            transition: .3s;
        }

        nav a:hover {
            color: #61aefc;
        }

        .nav-btn {
            background: linear-gradient(135deg,#358cff,#6c5cff);
            padding: 11px 20px;
            border-radius: 30px;
            color: white !important;
            font-weight: bold;
        }

        /* HERO */
        .hero {
            min-height: 100vh;
            display: flex;
            align-items: center;
            padding: 130px 7% 70px;
            position: relative;
            overflow: hidden;
        }

        .glow {
            position: absolute;
            width: 500px;
            height: 500px;
            background: #1769ff;
            filter: blur(180px);
            opacity: .18;
            border-radius: 50%;
            right: -100px;
            top: 100px;
        }

        .hero-content {
            max-width: 750px;
            position: relative;
            z-index: 2;
        }

        .badge {
            display: inline-block;
            padding: 9px 17px;
            border: 1px solid rgba(100,170,255,.3);
            background: rgba(60,130,255,.1);
            border-radius: 30px;
            color: #79b8ff;
            margin-bottom: 22px;
            font-size: 14px;
        }

        h1 {
            font-size: clamp(45px, 7vw, 85px);
            line-height: 1;
            margin-bottom: 25px;
        }

        h1 span {
            background: linear-gradient(90deg,#55a7ff,#8c73ff);
            -webkit-background-clip: text;
            color: transparent;
        }

        .hero p {
            color: #aab7ce;
            font-size: 18px;
            line-height: 1.7;
            max-width: 650px;
        }

        .buttons {
            margin-top: 35px;
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }

        .btn {
            text-decoration: none;
            padding: 15px 25px;
            border-radius: 10px;
            font-weight: bold;
            transition: .3s;
        }

        .primary {
            color: white;
            background: linear-gradient(135deg,#348cff,#725cff);
            box-shadow: 0 10px 35px rgba(60,120,255,.25);
        }

        .secondary {
            color: white;
            border: 1px solid #263653;
            background: #101728;
        }

        .btn:hover {
            transform: translateY(-3px);
        }

        /* SECTIONS */
        section {
            padding: 100px 7%;
        }

        .section-title {
            text-align: center;
            margin-bottom: 55px;
        }

        .section-title h2 {
            font-size: 42px;
            margin-bottom: 12px;
        }

        .section-title p {
            color: #8e9ab0;
        }

        /* COURSES */
        .courses {
            display: grid;
            grid-template-columns: repeat(3,1fr);
            gap: 22px;
        }

        .card {
            padding: 30px;
            background: linear-gradient(145deg,#10182b,#0b1120);
            border: 1px solid #1d2a42;
            border-radius: 18px;
            transition: .35s;
        }

        .card:hover {
            transform: translateY(-8px);
            border-color: #418eff;
            box-shadow: 0 20px 50px rgba(40,110,255,.12);
        }

        .icon {
            width: 55px;
            height: 55px;
            display: grid;
            place-items: center;
            border-radius: 14px;
            background: rgba(67,140,255,.13);
            font-size: 25px;
            margin-bottom: 20px;
        }

        .card h3 {
            margin-bottom: 12px;
            font-size: 22px;
        }

        .card p {
            color: #8f9db4;
            line-height: 1.6;
        }

        /* STATS */
        .stats {
            display: grid;
            grid-template-columns: repeat(4,1fr);
            gap: 20px;
        }

        .stat {
            text-align: center;
            padding: 35px 15px;
            border-radius: 18px;
            background: #0e1627;
            border: 1px solid #1b2941;
        }

        .stat h3 {
            font-size: 38px;
            color: #62aaff;
            margin-bottom: 8px;
        }

        .stat p {
            color: #8f9db4;
        }

        /* WHY US */
        .why {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 25px;
        }

        .why-box {
            padding: 30px;
            background: #0d1525;
            border: 1px solid #1c2a41;
            border-radius: 18px;
        }

        .why-box h3 {
            margin-bottom: 10px;
        }

        .why-box p {
            color: #909db2;
            line-height: 1.6;
        }

        /* REVIEWS */
        .reviews {
            display: grid;
            grid-template-columns: repeat(3,1fr);
            gap: 20px;
        }

        .review {
            padding: 28px;
            background: #0e1627;
            border: 1px solid #1b2941;
            border-radius: 18px;
        }

        .stars {
            color: #ffc94a;
            margin-bottom: 15px;
        }

        .review p {
            color: #a6b1c3;
            line-height: 1.7;
            margin-bottom: 20px;
        }

        .student {
            font-weight: bold;
        }

        /* CTA */
        .cta {
            text-align: center;
            padding: 80px 20px;
            border-radius: 25px;
            background:
                radial-gradient(circle at center,rgba(70,120,255,.22),transparent 60%),
                #0d1525;
            border: 1px solid #223452;
        }

        .cta h2 {
            font-size: 42px;
            margin-bottom: 15px;
        }

        .cta p {
            color: #98a6bc;
            margin-bottom: 30px;
        }

        /* FOOTER */
        footer {
            padding: 45px 7%;
            border-top: 1px solid #18243a;
            color: #78869c;
            text-align: center;
        }

        footer strong {
            color: white;
        }

        /* MOBILE */
        @media(max-width:900px) {

            nav ul {
                display: none;
            }

            .courses,
            .reviews {
                grid-template-columns: 1fr 1fr;
            }

            .stats {
                grid-template-columns: 1fr 1fr;
            }

            .why {
                grid-template-columns: 1fr;
            }
        }

        @media(max-width:600px) {

            nav {
                padding: 17px 5%;
            }

            .logo {
                font-size: 20px;
            }

            .hero {
                padding: 120px 5% 70px;
            }

            section {
                padding: 75px 5%;
            }

            .courses,
            .reviews,
            .stats {
                grid-template-columns: 1fr;
            }

            .section-title h2,
            .cta h2 {
                font-size: 32px;
            }

            .hero p {
                font-size: 16px;
            }
        }
    </style>
</head>

<body>

<!-- NAVBAR -->
<nav>
    <div class="logo">
        Elite <span>Scholar</span>
    </div>

    <ul>
        <li><a href="#home">Home</a></li>
        <li><a href="#courses">Courses</a></li>
        <li><a href="#why">Why Us</a></li>
        <li><a href="#results">Results</a></li>
        <li><a href="#contact">Contact</a></li>
    </ul>

    <a class="nav-btn" href="#contact">Join Now</a>
</nav>


<!-- HERO -->
<section class="hero" id="home">

    <div class="glow"></div>

    <div class="hero-content">

        <div class="badge">
            🚀 Learn Today • Lead Tomorrow
        </div>

        <h1>
            Build Your<br>
            <span>Bright Future.</span>
        </h1>

        <p>
            Welcome to Elite Scholar Tuition — where quality education,
            expert guidance and smart learning come together to help
            students achieve their academic goals.
        </p>

        <div class="buttons">
            <a href="#courses" class="btn primary">
                Explore Courses →
            </a>

            <a href="#contact" class="btn secondary">
                Book Free Demo
            </a>
        </div>

    </div>
</section>


<!-- COURSES -->
<section id="courses">

    <div class="section-title">
        <h2>Our Courses</h2>
        <p>Focused learning programs designed for better results.</p>
    </div>

    <div class="courses">

        <div class="card">
            <div class="icon">📘</div>
            <h3>Classes 6–8</h3>
            <p>
                Strong foundation, concept building and regular
                practice for young learners.
            </p>
        </div>

        <div class="card">
            <div class="icon">📚</div>
            <h3>Classes 9–10</h3>
            <p>
                Board-focused preparation with concepts,
                tests and personalised guidance.
            </p>
        </div>

        <div class="card">
            <div class="icon">🎓</div>
            <h3>Classes 11–12</h3>
            <p>
                Advanced subject preparation with strategic
                exam-oriented learning.
            </p>
        </div>

    </div>
</section>


<!-- RESULTS -->
<section id="results">

    <div class="section-title">
        <h2>Our Results</h2>
        <p>Performance that speaks for itself.</p>
    </div>

    <div class="stats">

        <div class="stat">
            <h3>95%+</h3>
            <p>Top Scores</p>
        </div>

        <div class="stat">
            <h3>500+</h3>
            <p>Students Guided</p>
        </div>

        <div class="stat">
            <h3>10+</h3>
            <p>Expert Teachers</p>
        </div>

        <div class="stat">
            <h3>5★</h3>
            <p>Student Experience</p>
        </div>

    </div>

</section>


<!-- WHY US -->
<section id="why">

    <div class="section-title">
        <h2>Why Elite Scholar?</h2>
        <p>Everything students need to learn better.</p>
    </div>

    <div class="why">

        <div class="why-box">
            <h3>👨‍🏫 Expert Faculty</h3>
            <p>
                Experienced teachers who focus on concepts,
                doubts and individual student progress.
            </p>
        </div>

        <div class="why-box">
            <h3>🧠 Smart Learning</h3>
            <p>
                Learn difficult concepts through simple,
                practical and easy-to-understand methods.
            </p>
        </div>

        <div class="why-box">
            <h3>📝 Regular Tests</h3>
            <p>
                Frequent tests and assessments help students
                track their preparation and improve.
            </p>
        </div>

        <div class="why-box">
            <h3>🎯 Personal Attention</h3>
            <p>
                Individual guidance to identify weak areas
                and build confidence.
            </p>
        </div>

    </div>
</section>


<!-- REVIEWS -->
<section>

    <div class="section-title">
        <h2>What Students Say</h2>
        <p>Real learning. Real confidence.</p>
    </div>

    <div class="reviews">

        <div class="review">
            <div class="stars">★★★★★</div>
            <p>
                "The teachers explain every concept very clearly.
                My confidence has improved a lot."
            </p>
            <div class="student">— Student</div>
        </div>

        <div class="review">
            <div class="stars">★★★★★</div>
            <p>
                "Regular tests and doubt sessions helped me
                prepare much better for exams."
            </p>
            <div class="student">— Student</div>
        </div>

        <div class="review">
            <div class="stars">★★★★★</div>
            <p>
                "A positive learning environment with teachers
                who actually care about students."
            </p>
            <div class="student">— Parent</div>
        </div>

    </div>

</section>


<!-- CTA -->
<section id="contact">

    <div class="cta">

        <h2>Ready to Start Learning?</h2>

        <p>
            Join Elite Scholar Tuition and take the next step
            towards your academic goals.
        </p>

        <div class="buttons" style="justify-content:center">

            <!-- APNA NUMBER YA WHATSAPP LINK YAHAN CHANGE KARNA -->
            <a href="tel:+919999999999" class="btn primary">
                📞 Call Now
            </a>

            <a href="https://wa.me/919999999999"
               target="_blank"
               class="btn secondary">
                💬 WhatsApp
            </a>

        </div>

    </div>

</section>


<footer>
    © 2026 <strong>Elite Scholar Tuition</strong>.
    All Rights Reserved.
</footer>


<script>

    // Simple scroll animation
    const cards = document.querySelectorAll(".card, .why-box, .review, .stat");

    const observer = new IntersectionObserver((entries) => {

        entries.forEach(entry => {

            if(entry.isIntersecting) {

                entry.target.style.opacity = "1";
                entry.target.style.transform = "translateY(0)";

            }

        });

    }, {threshold: 0.15});


    cards.forEach(card => {

        card.style.opacity = "0";
        card.style.transform = "translateY(25px)";
        card.style.transition = "all .7s ease";

        observer.observe(card);

    });

</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    print("\n======================================")
    print("   ELITE SCHOLAR TUITION WEBSITE")
    print("======================================")
    print("PC:      http://127.0.0.1:5000")
    print("Network: http://YOUR-PC-IP:5000")
    print("======================================\n")

    app.run(host="0.0.0.0", port=5000, debug=False)