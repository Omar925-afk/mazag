from http.server import HTTPServer, BaseHTTPRequestHandler
import webbrowser
import threading


HTML = r"""
<!DOCTYPE html>
<html lang="ar" dir="rtl">

<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>مزاج | MZAJ Cafe</title>

<style>

* {
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    margin: 0;
    font-family: Arial, Tahoma, sans-serif;
    background: #090705;
    color: white;
}

/* ================= NAVBAR ================= */

.navbar {
    position: fixed;
    top: 0;
    right: 0;
    left: 0;
    height: 75px;

    display: flex;
    align-items: center;
    justify-content: space-between;

    padding: 0 7%;

    background: rgba(10, 7, 5, 0.85);
    backdrop-filter: blur(15px);

    border-bottom: 1px solid rgba(255,255,255,.08);

    z-index: 1000;
}

.logo {
    display: flex;
    align-items: center;
    gap: 12px;
}

.logo-circle {
    width: 45px;
    height: 45px;

    border: 2px solid #d5a45e;
    border-radius: 50%;

    display: flex;
    align-items: center;
    justify-content: center;

    color: #d5a45e;
    font-size: 23px;
    font-weight: bold;
}

.logo-text {
    font-size: 22px;
    font-weight: bold;
}

.logo-small {
    display: block;
    color: #9c8976;
    font-size: 8px;
    letter-spacing: 3px;
}

.navbar a {
    color: #ddd;
    text-decoration: none;
    margin: 0 12px;
    transition: .3s;
}

.navbar a:hover {
    color: #d7ab6a;
}

.cart-btn {
    border: 0;
    background: #d5a45e;
    color: #1a1008;

    padding: 10px 17px;
    border-radius: 30px;

    font-weight: bold;
    cursor: pointer;
}

/* ================= HERO ================= */

.hero {
    min-height: 100vh;

    display: flex;
    align-items: center;

    padding: 120px 9%;

    position: relative;
    overflow: hidden;
}

.hero:before {
    content: "";

    position: absolute;

    width: 600px;
    height: 600px;

    border-radius: 50%;

    background: radial-gradient(
        circle,
        rgba(175,103,35,.5),
        transparent 65%
    );

    right: 0;
    top: 100px;

    filter: blur(20px);
}

.hero-content {
    position: relative;
    z-index: 5;

    max-width: 650px;
}

.small-title {
    color: #d5a45e;

    font-size: 13px;
    font-weight: bold;

    letter-spacing: 3px;
}

.hero h1 {
    font-size: clamp(55px, 8vw, 100px);

    line-height: 1;

    margin: 25px 0;

    font-weight: 900;
}

.hero h1 span {
    color: #d5a45e;
    font-family: Georgia, serif;
}

.hero p {
    color: #a99c90;

    line-height: 2;

    max-width: 500px;
}

.hero-buttons {
    margin-top: 30px;

    display: flex;
    gap: 15px;
}

.hero-buttons a {
    text-decoration: none;

    padding: 14px 25px;

    border-radius: 5px;

    font-weight: bold;
}

.primary {
    background: #d5a45e;
    color: #1b1108;
}

.secondary {
    border: 1px solid #66503b;
    color: white;
}

/* ================= 3D COFFEE ================= */

.coffee-area {

    position: absolute;

    right: 10%;
    top: 50%;

    width: 400px;
    height: 400px;

    transform: translateY(-50%);

    perspective: 900px;
}

.coffee-3d {

    position: absolute;

    width: 220px;
    height: 220px;

    left: 50%;
    top: 50%;

    transform:
        translate(-50%, -50%)
        rotateX(55deg)
        rotateZ(-15deg);

    transform-style: preserve-3d;

    animation: floating 4s ease-in-out infinite;
}

.saucer {

    position: absolute;

    width: 280px;
    height: 55px;

    left: -30px;
    bottom: 0;

    border-radius: 50%;

    background:
        linear-gradient(
            #d8a45f,
            #633b1d
        );

    box-shadow:
        0 30px 50px black;
}

.cup {

    position: absolute;

    width: 180px;
    height: 150px;

    left: 20px;
    bottom: 30px;

    border-radius:
        15px 15px 55px 55px;

    background:
        linear-gradient(
            90deg,
            #542611,
            #c18447,
            #5c2c15
        );

    box-shadow:
        0 30px 50px black;
}

.cup-top {

    position: absolute;

    width: 175px;
    height: 45px;

    top: -10px;
    left: 3px;

    border-radius: 50%;

    background:
        radial-gradient(
            circle,
            #1a0803,
            #3d1608
        );

    border: 6px solid #b7793d;
}

.handle {

    position: absolute;

    width: 70px;
    height: 85px;

    right: -55px;
    top: 35px;

    border:
        18px solid #a66a35;

    border-left: 0;

    border-radius:
        0 50px 50px 0;
}

@keyframes floating {

    0%,100% {
        transform:
            translate(-50%, -50%)
            rotateX(55deg)
            rotateZ(-15deg)
            translateY(0);
    }

    50% {
        transform:
            translate(-50%, -50%)
            rotateX(55deg)
            rotateZ(15deg)
            translateY(-20px);
    }
}

/* ================= SECTION ================= */

.section {
    padding: 100px 7%;
}

.dark {
    background: #110e0b;
}

.section-title {
    margin-bottom: 45px;
}

.section-title small {
    color: #d5a45e;
    font-weight: bold;
}

.section-title h2 {
    font-size: 50px;
    margin: 10px 0;
}

/* ================= BEST SELLERS ================= */

.best-grid {

    display: grid;

    grid-template-columns:
        repeat(4, 1fr);

    gap: 20px;
}

.product {

    background: #18130f;

    border: 1px solid #30251d;

    padding: 15px;

    border-radius: 8px;

    transition: .4s;
}

.product:hover {

    transform:
        translateY(-12px)
        rotateX(2deg);

    border-color: #936a3d;

    box-shadow:
        0 25px 50px rgba(0,0,0,.5);
}

.product-image {

    height: 230px;

    border-radius: 7px;

    display: flex;

    align-items: center;

    justify-content: center;

    font-size: 90px;

    background:
        radial-gradient(
            circle,
            #73451f,
            #21150e 65%
        );

    box-shadow:
        inset 0 0 50px #000;
}

.badge {

    display: inline-block;

    margin-top: 15px;

    padding: 5px 9px;

    font-size: 9px;

    font-weight: bold;

    color: #24160b;

    background: #d5a45e;
}

.product h3 {
    font-size: 20px;
}

.product p {

    color: #918479;

    font-size: 12px;

    line-height: 1.8;
}

.price-row {

    display: flex;

    align-items: center;

    justify-content: space-between;

    margin-top: 18px;
}

.price {

    color: #e0b873;

    font-size: 19px;

    font-weight: bold;
}

.add {

    border: 1px solid #6a5542;

    background: transparent;

    color: white;

    padding: 8px 12px;

    border-radius: 5px;

    cursor: pointer;
}

.add:hover {

    background: #d5a45e;

    color: #1b1008;
}

/* ================= MENU ================= */

.menu-section {

    background: #f0e7dd;

    color: #211a15;
}

.filters {

    display: flex;

    gap: 8px;

    flex-wrap: wrap;

    margin-bottom: 35px;
}

.filter {

    border: 1px solid #cdbca9;

    background: transparent;

    padding: 9px 17px;

    border-radius: 30px;

    cursor: pointer;
}

.filter.active {

    background: #201812;

    color: white;
}

.menu-grid {

    display: grid;

    grid-template-columns:
        repeat(2, 1fr);

    gap: 17px;
}

.menu-item {

    background: #fffaf5;

    border: 1px solid #ddd0c2;

    padding: 15px;

    border-radius: 8px;

    display: flex;

    gap: 18px;

    transition: .3s;
}

.menu-item:hover {

    transform: translateY(-5px);

    box-shadow:
        0 15px 35px rgba(0,0,0,.12);
}

.menu-image {

    width: 145px;
    min-width: 145px;

    height: 145px;

    border-radius: 7px;

    display: flex;

    align-items: center;

    justify-content: center;

    font-size: 65px;

    overflow: hidden;

    background:
        linear-gradient(
            135deg,
            #3b2415,
            #bd8b51
        );
}

.menu-image img {

    width: 100%;
    height: 100%;

    object-fit: cover;

    display: block;
}

.menu-info {
    flex: 1;
}

.menu-info h3 {
    margin: 8px 0;
}

.menu-info p {

    color: #81756b;

    font-size: 12px;

    line-height: 1.7;
}

/* ================= ABOUT ================= */

.about {

    padding: 110px 10%;

    display: grid;

    grid-template-columns:
        1fr 1fr;

    gap: 80px;

    align-items: center;

    background: #0d0b09;
}

.about-circle {

    width: 220px;
    height: 220px;

    border-radius: 50%;

    display: flex;

    align-items: center;
    justify-content: center;

    margin: auto;

    font-size: 90px;

    color: #1c1109;

    background:
        radial-gradient(
            circle at 30% 25%,
            #edc47d,
            #6b4525
        );

    box-shadow:
        0 40px 80px black;

    animation: rotate3d 7s linear infinite;
}

@keyframes rotate3d {

    from {
        transform:
            rotateY(0deg)
            rotateX(10deg);
    }

    to {
        transform:
            rotateY(360deg)
            rotateX(10deg);
    }
}

.about h2 {
    font-size: 48px;
}

.about p {

    color: #9b9086;

    line-height: 2;
}

/* ================= CART ================= */

.cart {

    position: fixed;

    inset: 0;

    background: rgba(0,0,0,.75);

    display: none;

    justify-content: flex-end;

    z-index: 5000;
}

.cart.show {
    display: flex;
}

.cart-box {

    width: min(450px,100%);

    height: 100%;

    background: #f5ede4;

    color: #211913;

    padding: 35px;

    overflow-y: auto;
}

.close {

    float: left;

    border: 0;

    background: transparent;

    font-size: 35px;

    cursor: pointer;
}

.cart-box h2 {

    font-size: 40px;
}

.cart-item {

    padding: 15px 0;

    border-bottom: 1px solid #daccc0;

    display: flex;

    justify-content: space-between;

    align-items: center;
}

.quantity {

    display: flex;

    align-items: center;

    gap: 8px;
}

.quantity button {

    width: 28px;
    height: 28px;

    border: 0;

    border-radius: 50%;

    background: #201812;

    color: white;

    cursor: pointer;
}

.total {

    display: flex;

    justify-content: space-between;

    margin: 30px 0;

    font-size: 22px;
}

.checkout {

    width: 100%;

    padding: 15px;

    background: #201812;

    color: white;

    border: 0;

    border-radius: 5px;

    cursor: pointer;
}

/* ================= TOAST ================= */

#toast {

    position: fixed;

    bottom: 25px;
    right: 25px;

    background: #d5a45e;

    color: #1c1108;

    padding: 14px 22px;

    border-radius: 5px;

    font-weight: bold;

    transform: translateY(100px);

    opacity: 0;

    transition: .3s;

    z-index: 9999;
}

#toast.show {

    transform: translateY(0);

    opacity: 1;
}

/* ================= RESPONSIVE ================= */

@media(max-width:1000px) {

    .best-grid {
        grid-template-columns: repeat(2,1fr);
    }

    .coffee-area {
        opacity: .35;
        right: -100px;
    }

    .about {
        grid-template-columns: 1fr;
    }
}

@media(max-width:700px) {

    .navbar nav {
        display: none;
    }

    .best-grid {
        grid-template-columns: 1fr;
    }

    .menu-grid {
        grid-template-columns: 1fr;
    }

    .menu-item {
        flex-direction: column;
    }

    .menu-image {
        width: 100%;
    }

    .hero {
        padding: 120px 7%;
    }

    .hero h1 {
        font-size: 55px;
    }
}

</style>
</head>


<body>


<!-- NAVBAR -->

<header class="navbar">

<div class="logo">

<div class="logo-circle">
م
</div>

<div class="logo-text">

مزاج

<span class="logo-small">
MZAJ CAFE
</span>

</div>

</div>


<nav>

<a href="#home">
الرئيسية
</a>

<a href="#best">
بيست سيلز
</a>

<a href="#menu">
المنيو
</a>

<a href="#about">
عن مزاج
</a>

</nav>


<button
class="cart-btn"
onclick="openCart()"
>

السلة 🛒

<span id="cartCount">
0
</span>

</button>

</header>


<!-- HERO -->

<section
id="home"
class="hero"
>

<div class="hero-content">

<div class="small-title">
COFFEE • MOOD • MOMENTS
</div>

<h1>

خلي مزاجك

<br>

<span>
على مزاجك.
</span>

</h1>

<p>

قهوة معمولة بحب، أجواء مختلفة،
وتجربة تخليك ترجع تاني.

</p>


<div class="hero-buttons">

<a
class="primary"
href="#menu"
>
شوف المنيو
</a>

<a
class="secondary"
href="#best"
>
الأكثر مبيعاً
</a>

</div>

</div>


<!-- 3D COFFEE -->

<div class="coffee-area">

<div class="coffee-3d">

<div class="saucer"></div>

<div class="cup">

<div class="cup-top"></div>

<div class="handle"></div>

</div>

</div>

</div>

</section>


<!-- BEST SELLERS -->

<section
id="best"
class="section dark"
>

<div class="section-title">

<small>
CUSTOMER FAVORITES
</small>

<h2>
بيست سيلز 🔥
</h2>

</div>


<div class="best-grid">


<div class="product">

<div class="product-image">
☕
</div>

<span class="badge">
BEST SELLER
</span>

<h3>
Spanish Latte
</h3>

<p>
إسبريسو مع الحليب والحليب المكثف.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button
class="add"
onclick="add(7)"
>
أضف +
</button>

</div>

</div>


<div class="product">

<div class="product-image">
🧊
</div>

<span class="badge">
الأكثر طلباً
</span>

<h3>
Iced Latte
</h3>

<p>
لاتيه بارد مع الثلج.
</p>

<div class="price-row">

<span class="price">
95 ج.م
</span>

<button
class="add"
onclick="add(13)"
>
أضف +
</button>

</div>

</div>


<div class="product">

<div class="product-image">
💚
</div>

<span class="badge">
PREMIUM
</span>

<h3>
Pistachio Latte
</h3>

<p>
لاتيه غني بنكهة الفستق.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button
class="add"
onclick="add(9)"
>
أضف +
</button>

</div>

</div>


<div class="product">

<div class="product-image">
🍰
</div>

<span class="badge">
BEST SELLER
</span>

<h3>
Cheesecake
</h3>

<p>
تشيز كيك كريمي بقوام ناعم.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button
class="add"
onclick="add(27)"
>
أضف +
</button>

</div>

</div>


</div>

</section>


<!-- MENU -->

<section
id="menu"
class="section menu-section"
>

<div class="section-title">

<small>
OUR MENU
</small>

<h2>
المنيو ☕
</h2>

</div>


<div class="filters">

<button
class="filter active"
onclick="filterMenu('all',this)"
>
الكل
</button>

<button
class="filter"
onclick="filterMenu('hot',this)"
>
ساخن
</button>

<button
class="filter"
onclick="filterMenu('cold',this)"
>
بارد
</button>

<button
class="filter"
onclick="filterMenu('frappe',this)"
>
فرابيه
</button>

<button
class="filter"
onclick="filterMenu('matcha',this)"
>
ماتشا
</button>

<button
class="filter"
onclick="filterMenu('dessert',this)"
>
حلويات
</button>

</div>


<div class="menu-grid">


<!-- 1 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
☕
</div>

<div class="menu-info">

<h3>
Espresso
</h3>

<p>
إسبريسو غني ومركز.
</p>

<div class="price-row">

<span class="price">
70 ج.م
</span>

<button class="add" onclick="add(1)">
+
</button>

</div>

</div>

</div>


<!-- 2 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
☕
</div>

<div class="menu-info">

<h3>
Americano
</h3>

<p>
إسبريسو مع الماء الساخن.
</p>

<div class="price-row">

<span class="price">
80 ج.م
</span>

<button class="add" onclick="add(2)">
+
</button>

</div>

</div>

</div>


<!-- 3 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
☕
</div>

<div class="menu-info">

<h3>
Cappuccino
</h3>

<p>
إسبريسو مع الحليب والرغوة.
</p>

<div class="price-row">

<span class="price">
90 ج.م
</span>

<button class="add" onclick="add(3)">
+
</button>

</div>

</div>

</div>


<!-- 4 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
☕
</div>

<div class="menu-info">

<h3>
Latte
</h3>

<p>
قهوة بالحليب الكريمي.
</p>

<div class="price-row">

<span class="price">
90 ج.م
</span>

<button class="add" onclick="add(4)">
+
</button>

</div>

</div>

</div>


<!-- 5 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
☕
</div>

<div class="menu-info">

<h3>
Flat White
</h3>

<p>
إسبريسو مع حليب ناعم.
</p>

<div class="price-row">

<span class="price">
95 ج.م
</span>

<button class="add" onclick="add(5)">
+
</button>

</div>

</div>

</div>


<!-- 6 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
☕
</div>

<div class="menu-info">

<h3>
Cortado
</h3>

<p>
إسبريسو مع كمية صغيرة من الحليب.
</p>

<div class="price-row">

<span class="price">
85 ج.م
</span>

<button class="add" onclick="add(6)">
+
</button>

</div>

</div>

</div>


<!-- 7 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
🥛
</div>

<div class="menu-info">

<h3>
Spanish Latte
</h3>

<p>
إسبريسو مع الحليب المكثف.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button class="add" onclick="add(7)">
+
</button>

</div>

</div>

</div>


<!-- 8 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
🍮
</div>

<div class="menu-info">

<h3>
Salted Caramel Latte
</h3>

<p>
لاتيه مع الكراميل ولمسة ملح.
</p>

<div class="price-row">

<span class="price">
110 ج.م
</span>

<button class="add" onclick="add(8)">
+
</button>

</div>

</div>

</div>


<!-- 9 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
💚
</div>

<div class="menu-info">

<h3>
Pistachio Latte
</h3>

<p>
لاتيه بنكهة الفستق.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button class="add" onclick="add(9)">
+
</button>

</div>

</div>

</div>


<!-- 10 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
🍫
</div>

<div class="menu-info">

<h3>
Mocha
</h3>

<p>
إسبريسو مع الشوكولاتة.
</p>

<div class="price-row">

<span class="price">
105 ج.م
</span>

<button class="add" onclick="add(10)">
+
</button>

</div>

</div>

</div>


<!-- 11 -->

<div class="menu-item" data-cat="hot">

<div class="menu-image">
🍯
</div>

<div class="menu-info">

<h3>
Caramel Macchiato
</h3>

<p>
قهوة وحليب مع الكراميل.
</p>

<div class="price-row">

<span class="price">
105 ج.م
</span>

<button class="add" onclick="add(11)">
+
</button>

</div>

</div>

</div>


<!-- 12 -->

<div class="menu-item" data-cat="cold">

<div class="menu-image">
🧊
</div>

<div class="menu-info">

<h3>
Iced Americano
</h3>

<p>
إسبريسو بارد مع الثلج.
</p>

<div class="price-row">

<span class="price">
80 ج.م
</span>

<button class="add" onclick="add(12)">
+
</button>

</div>

</div>

</div>


<!-- 13 -->

<div class="menu-item" data-cat="cold">

<div class="menu-image">
🧊
</div>

<div class="menu-info">

<h3>
Iced Latte
</h3>

<p>
لاتيه بارد وكريمي.
</p>

<div class="price-row">

<span class="price">
95 ج.م
</span>

<button class="add" onclick="add(13)">
+
</button>

</div>

</div>

</div>


<!-- 14 -->

<div class="menu-item" data-cat="cold">

<div class="menu-image">
🥛
</div>

<div class="menu-info">

<h3>
Iced Spanish Latte
</h3>

<p>
سبانيش لاتيه بارد.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button class="add" onclick="add(14)">
+
</button>

</div>

</div>

</div>


<!-- 15 -->

<div class="menu-item" data-cat="cold">

<div class="menu-image">
🍫
</div>

<div class="menu-info">

<h3>
Iced Mocha
</h3>

<p>
قهوة باردة مع الشوكولاتة.
</p>

<div class="price-row">

<span class="price">
115 ج.م
</span>

<button class="add" onclick="add(15)">
+
</button>

</div>

</div>

</div>


<!-- 16 -->

<div class="menu-item" data-cat="cold">

<div class="menu-image">
🍮
</div>

<div class="menu-info">

<h3>
Iced Salted Caramel
</h3>

<p>
قهوة مثلجة مع الكراميل.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button class="add" onclick="add(16)">
+
</button>

</div>

</div>

</div>


<!-- 17 -->

<div class="menu-item" data-cat="cold">

<div class="menu-image">
💚
</div>

<div class="menu-info">

<h3>
Iced Pistachio
</h3>

<p>
قهوة باردة بنكهة الفستق.
</p>

<div class="price-row">

<span class="price">
130 ج.م
</span>

<button class="add" onclick="add(17)">
+
</button>

</div>

</div>

</div>


<!-- 18 -->

<div class="menu-item" data-cat="cold">

<div class="menu-image">
🧊
</div>

<div class="menu-info">

<h3>
Iced Caramel Macchiato
</h3>

<p>
ماكياتو بارد بالكراميل.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button class="add" onclick="add(18)">
+
</button>

</div>

</div>

</div>


<!-- 19 -->

<div class="menu-item" data-cat="frappe">

<div class="menu-image">
🥤
</div>

<div class="menu-info">

<h3>
Classic Frappe
</h3>

<p>
فرابيه بارد وكريمي.
</p>

<div class="price-row">

<span class="price">
95 ج.م
</span>

<button class="add" onclick="add(19)">
+
</button>

</div>

</div>

</div>


<!-- 20 -->

<div class="menu-item" data-cat="frappe">

<div class="menu-image">
🥤
</div>

<div class="menu-info">

<h3>
Caramel Frappe
</h3>

<p>
فرابيه بالكراميل.
</p>

<div class="price-row">

<span class="price">
110 ج.م
</span>

<button class="add" onclick="add(20)">
+
</button>

</div>

</div>

</div>


<!-- 21 -->

<div class="menu-item" data-cat="frappe">

<div class="menu-image">
🍫
</div>

<div class="menu-info">

<h3>
Chocolate Frappe
</h3>

<p>
فرابيه شوكولاتة.
</p>

<div class="price-row">

<span class="price">
115 ج.م
</span>

<button class="add" onclick="add(21)">
+
</button>

</div>

</div>

</div>


<!-- 22 -->

<div class="menu-item" data-cat="frappe">

<div class="menu-image">
🥤
</div>

<div class="menu-info">

<h3>
Mocha Frappe
</h3>

<p>
قهوة وشوكولاتة.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button class="add" onclick="add(22)">
+
</button>

</div>

</div>

</div>


<!-- 23 -->

<div class="menu-item" data-cat="frappe">

<div class="menu-image">
🍪
</div>

<div class="menu-info">

<h3>
Oreo Frappe
</h3>

<p>
فرابيه مع بسكويت أوريو.
</p>

<div class="price-row">

<span class="price">
125 ج.م
</span>

<button class="add" onclick="add(23)">
+
</button>

</div>

</div>

</div>


<!-- 24 -->

<div class="menu-item" data-cat="matcha">

<div class="menu-image">
🍵
</div>

<div class="menu-info">

<h3>
Hot Matcha Latte
</h3>

<p>
ماتشا ساخنة مع الحليب.
</p>

<div class="price-row">

<span class="price">
125 ج.م
</span>

<button class="add" onclick="add(24)">
+
</button>

</div>

</div>

</div>


<!-- 25 -->

<div class="menu-item" data-cat="matcha">

<div class="menu-image">
🍵
</div>

<div class="menu-info">

<h3>
Iced Matcha Latte
</h3>

<p>
ماتشا باردة مع الحليب.
</p>

<div class="price-row">

<span class="price">
140 ج.م
</span>

<button class="add" onclick="add(25)">
+
</button>

</div>

</div>

</div>


<!-- 26 -->

<div class="menu-item" data-cat="matcha">

<div class="menu-image">
🍓
</div>

<div class="menu-info">

<h3>
Strawberry Matcha
</h3>

<p>
ماتشا مع الفراولة والحليب.
</p>

<div class="price-row">

<span class="price">
150 ج.م
</span>

<button class="add" onclick="add(26)">
+
</button>

</div>

</div>

</div>


<!-- 27 -->

<div class="menu-item" data-cat="dessert">

<div class="menu-image">
🍰
</div>

<div class="menu-info">

<h3>
San Sebastian Cheesecake
</h3>

<p>
تشيز كيك كريمي ناعم.
</p>

<div class="price-row">

<span class="price">
120 ج.م
</span>

<button class="add" onclick="add(27)">
+
</button>

</div>

</div>

</div>


<!-- 28 -->

<div class="menu-item" data-cat="dessert">

<div class="menu-image">
🍫
</div>

<div class="menu-info">

<h3>
Brownie
</h3>

<p>
براونيز شوكولاتة غني.
</p>

<div class="price-row">

<span class="price">
85 ج.م
</span>

<button class="add" onclick="add(28)">
+
</button>

</div>

</div>

</div>


<!-- 29 -->

<div class="menu-item" data-cat="dessert">

<div class="menu-image">
🍰
</div>

<div class="menu-info">

<h3>
Chocolate Cake
</h3>

<p>
كيكة شوكولاتة كريمية.
</p>

<div class="price-row">

<span class="price">
100 ج.م
</span>

<button class="add" onclick="add(29)">
+
</button>

</div>

</div>

</div>


<!-- 30 -->

<div class="menu-item" data-cat="dessert">

<div class="menu-image">
🥐
</div>

<div class="menu-info">

<h3>
Croissant
</h3>

<p>
كرواسون طازج وهش.
</p>

<div class="price-row">

<span class="price">
70 ج.م
</span>

<button class="add" onclick="add(30)">
+
</button>

</div>

</div>

</div>


</div>

</section>


<!-- ABOUT -->

<section
id="about"
class="about"
>

<div>

<div class="about-circle">
م
</div>

</div>


<div>

<div class="small-title">
MORE THAN COFFEE
</div>

<h2>
مزاج مش مجرد كافيه.
</h2>

<p>

مكان معمول عشان تستمتع بوقتك،
قهوة، تفاصيل، وأجواء مختلفة.

</p>

</div>

</section>


<!-- CART -->

<div
id="cart"
class="cart"
>

<div class="cart-box">

<button
class="close"
onclick="closeCart()"
>
×
</button>

<div class="small-title">
YOUR ORDER
</div>

<h2>
سلة الطلب
</h2>

<div id="cartItems">
</div>

<div class="total">

<span>
الإجمالي
</span>

<strong id="total">
0 ج.م
</strong>

</div>

<button
class="checkout"
onclick="checkout()"
>
تأكيد الطلب
</button>

</div>

</div>


<div id="toast">
تمت الإضافة للسلة ☕
</div>


<script>

/* ================= MENU DATA ================= */

const products = {

1:  {name:"Espresso", price:70},
2:  {name:"Americano", price:80},
3:  {name:"Cappuccino", price:90},
4:  {name:"Latte", price:90},
5:  {name:"Flat White", price:95},
6:  {name:"Cortado", price:85},
7:  {name:"Spanish Latte", price:120},
8:  {name:"Salted Caramel Latte", price:110},
9:  {name:"Pistachio Latte", price:120},
10: {name:"Mocha", price:105},
11: {name:"Caramel Macchiato", price:105},
12: {name:"Iced Americano", price:80},
13: {name:"Iced Latte", price:95},
14: {name:"Iced Spanish Latte", price:120},
15: {name:"Iced Mocha", price:115},
16: {name:"Iced Salted Caramel", price:120},
17: {name:"Iced Pistachio", price:130},
18: {name:"Iced Caramel Macchiato", price:120},
19: {name:"Classic Frappe", price:95},
20: {name:"Caramel Frappe", price:110},
21: {name:"Chocolate Frappe", price:115},
22: {name:"Mocha Frappe", price:120},
23: {name:"Oreo Frappe", price:125},
24: {name:"Hot Matcha Latte", price:125},
25: {name:"Iced Matcha Latte", price:140},
26: {name:"Strawberry Matcha", price:150},
27: {name:"San Sebastian Cheesecake", price:120},
28: {name:"Brownie", price:85},
29: {name:"Chocolate Cake", price:100},
30: {name:"Croissant", price:70}

};


let cart = [];


/* ================= ADD ================= */

function add(id) {

    let item = cart.find(
        x => x.id === id
    );

    if(item) {

        item.qty++;

    } else {

        cart.push({
            id:id,
            qty:1
        });

    }

    updateCart();

    showToast();

}


/* ================= CART ================= */

function updateCart() {

    let count = 0;

    let total = 0;

    let html = "";


    cart.forEach(item => {

        let product =
            products[item.id];

        count += item.qty;

        total +=
            product.price *
            item.qty;


        html += `

        <div class="cart-item">

            <div>

                <strong>
                    ${product.name}
                </strong>

                <br>

                <small>
                    ${product.price} ج.م
                </small>

            </div>

            <div class="quantity">

                <button
                    onclick="changeQty(${item.id},-1)"
                >
                    -
                </button>

                <strong>
                    ${item.qty}
                </strong>

                <button
                    onclick="changeQty(${item.id},1)"
                >
                    +
                </button>

            </div>

        </div>

        `;

    });


    document.getElementById(
        "cartCount"
    ).innerText = count;


    document.getElementById(
        "cartItems"
    ).innerHTML =
        html ||
        "<p>السلة فارغة ☕</p>";


    document.getElementById(
        "total"
    ).innerText =
        total + " ج.م";

}


/* ================= QUANTITY ================= */

function changeQty(id, amount) {

    let item =
        cart.find(
            x => x.id === id
        );

    if(!item) return;


    item.qty += amount;


    if(item.qty <= 0) {

        cart =
            cart.filter(
                x => x.id !== id
            );

    }


    updateCart();

}


/* ================= OPEN CART ================= */

function openCart() {

    document
        .getElementById("cart")
        .classList.add("show");

    updateCart();

}


function closeCart() {

    document
        .getElementById("cart")
        .classList.remove("show");

}


/* ================= CHECKOUT ================= */

function checkout() {

    if(cart.length === 0) {

        alert(
            "السلة فارغة!"
        );

        return;

    }


    alert(
        "تم استلام طلبك بنجاح ❤️"
    );


    cart = [];

    updateCart();

    closeCart();

}


/* ================= TOAST ================= */

function showToast() {

    let toast =
        document.getElementById(
            "toast"
        );

    toast.classList.add(
        "show"
    );


    setTimeout(
        function() {

            toast.classList.remove(
                "show"
            );

        },
        1800
    );

}


/* ================= MENU IMAGES ================= */

const menuImages = {

    hot: [
        "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1509042239860-f550ce710b93?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1572442388796-11668a67e53d?auto=format&fit=crop&w=600&q=85"
    ],

    cold: [
        "https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1551030173-122aabc4489c?auto=format&fit=crop&w=600&q=85"
    ],

    frappe: [
        "https://images.unsplash.com/photo-1572490122747-3968b75cc699?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1579954115545-a95591f28bfc?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1563805042-7684c019e1cb?auto=format&fit=crop&w=600&q=85"
    ],

    matcha: [
        "https://images.unsplash.com/photo-1515823064-d6e0c04616a7?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1536256263959-770b48d82b0a?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1556679343-c7306c1976bc?auto=format&fit=crop&w=600&q=85"
    ],

    dessert: [
        "https://images.unsplash.com/photo-1578985545062-69928b1d9587?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?auto=format&fit=crop&w=600&q=85",
        "https://images.unsplash.com/photo-1555507036-ab1c407e1c80?auto=format&fit=crop&w=600&q=85"
    ]

};

document
    .querySelectorAll(".menu-item")
    .forEach(
        function(item, index) {

            const category = item.dataset.cat;
            const images = menuImages[category];
            const imageBox = item.querySelector(".menu-image");
            const title = item.querySelector("h3").innerText.trim();
            const imageUrl = images[index % images.length];

            imageBox.innerHTML =
                `<img src="${imageUrl}" alt="${title}" loading="lazy">`;

        }
    );


/* ================= FILTER ================= */

function filterMenu(
    category,
    button
) {

    document
        .querySelectorAll(".filter")
        .forEach(
            b =>
                b.classList.remove(
                    "active"
                )
        );


    button.classList.add(
        "active"
    );


    document
        .querySelectorAll(
            ".menu-item"
        )
        .forEach(
            item => {

                if(
                    category === "all" ||
                    item.dataset.cat === category
                ) {

                    item.style.display =
                        "flex";

                } else {

                    item.style.display =
                        "none";

                }

            }
        );

}

</script>


</body>
</html>
"""


# ============================================================
# SERVER
# ============================================================

class MazajHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":

            data = HTML.encode(
                "utf-8"
            )

            self.send_response(200)

            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )

            self.send_header(
                "Content-Length",
                str(len(data))
            )

            self.end_headers()

            self.wfile.write(data)

        else:

            self.send_response(404)

            self.end_headers()


# ============================================================
# START
# ============================================================

def open_browser():

    webbrowser.open(
        "http://127.0.0.1:8000"
    )


server = HTTPServer(
    ("127.0.0.1", 8000),
    MazajHandler
)


print("")
print("=" * 55)
print("             MZAJ CAFE")
print("=" * 55)
print("")
print("الموقع يعمل الآن:")
print("")
print("http://127.0.0.1:8000")
print("")
print("اضغط CTRL + C لإيقاف الموقع.")
print("")
print("=" * 55)


threading.Timer(
    1,
    open_browser
).start()


server.serve_forever()