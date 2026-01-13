<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<title>موقع رومانسي</title>
<link rel="stylesheet" href="style.css">
</head>
<body>

<!-- شاشة البداية -->
<div id="startScreen" class="screen">
  <h1>اكتب حرف حسب اختيارك</h1>
  <input type="text" id="letterInput" maxlength="1" placeholder="حرف واحد">
  <button onclick="startSite()">تشغيل</button>
</div>

<!-- الموقع الرئيسي -->
<div id="mainContent" class="hidden">
  
  <audio id="music" src="music.mp3" loop></audio>

  <div class="hero">
    <div class="background-letter" id="bgLetter"></div>

    <h1 class="text3d">حبي الك كبر الأرض</h1>
    <h2 class="text3d">وأكثر أهواك</h2>

    <p class="scroll">⬇ اسحب للأسفل ⬇</p>
  </div>

  <div class="lyrics">
    <p>حبي الك كبر الأرض</p>
    <p>وأكثر أهواك</p>
    <p>عشگ عراقي ما ينمل</p>
    <p>والروح وياك</p>
    <p>لو غبت لحظة اشتاق</p>
    <p>وإن جيت يطيب الجرح</p>
  </div>

</div>

<script src="script.js"></script>
</body>
</html>
body {
  margin: 0;
  font-family: 'Arial', sans-serif;
  background: black;
  color: white;
  overflow-x: hidden;
}

.screen {
  height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background: linear-gradient(135deg, #000, #400);
}

input {
  padding: 10px;
  font-size: 20px;
  text-align: center;
  width: 60px;
  margin: 10px;
}

button {
  padding: 10px 25px;
  font-size: 18px;
  cursor: pointer;
}

.hidden {
  display: none;
}

.hero {
  position: relative;
  height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}
function startSite() {
  const letter = document.getElementById("letterInput").value;
  if (!letter) {
    alert("يرجى كتابة حرف");
    return;
  }

  document.getElementById("startScreen").style.display = "none";
  document.getElementById("mainContent").classList.remove("hidden");

  document.getElementById("bgLetter").innerText = letter;

  const music = document.getElementById("music");
  music.play();
}

.background-letter {
  position: absolute;
  font-size: 300px;
  opacity: 0.1;
  font-weight: bold;
}

.text3d {
  font-size: 50px;
  text-shadow:
    2px 2px 0 #f00,
    4px 4px 0 #800;
}

.scroll {
  margin-top: 30px;
  font-size: 20px;
}

.lyrics {
  padding: 50px;
  background: linear-gradient(180deg, #000, #200);
  text-align: center;
}

.lyrics p {
  font-size: 30px;
  margin: 20px 0;
}