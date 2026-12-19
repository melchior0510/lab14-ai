# Ажил 3
AI: Claude (Claude Sonnet 5.5) · 2026-12-17
Тайлбар: Бодит хүсэлт нь бүтэн лабын файл + starter zip өгч "даалгаврыг гүйцэтг" гэсэн нэг мессеж байсан. Доорх prompt-ыг AI ажиллаж дууссаны дараа нөхөж томьёолсон.

Тайлбар: бүтэн лабын файл + starter zip өгч "даалгаврын дагуу жишээ гарга"
гэсэн нэг мессеж илгээн дууссаны дараа харж өөрчилсөн

## Prompt
> demo-v2.html-ийн DOM-д эвдэрсэн #loginBtn локаторын оронд шинэ локатор санал болго, итгэлцлийн үндэслэлээ тайлбарла.

```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```

## Хариултын гол хэсэг
Санал: `form.auth-form button[type="submit"]`
Үндэслэл: form дотор submit товч ганц; type="submit" нь товчны үүрэгтэй холбоотой тул btn-primary гэсэн загварын class-аас тогтвортой.
Эрсдэл: auth-form class солигдох эсвэл хоёр дахь submit товч нэмэгдвэл эвдэрнэ. Тиймээс товчны текстийг давхар шалгана.
