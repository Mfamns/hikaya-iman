/* ============================================================
   حكاية إيمان — ملف الإعدادات الوحيد
   كل حاجة في المعاينة بتتظبط من هنا. عدّل الرقم وحدّث الصفحة.
   ============================================================ */
window.HIKAYA_EFFECTS = {

  /* تحكم عام */
  global: {
    speed: 1.0,          // سرعة كل الحركات (1 عادي، 1.5 أسرع، 0.7 أهدى)
    intensity: 1.0,      // قوة كل التأثيرات مرة واحدة (0.5 = نص القوة)
    motionOn: true       // لو false الصفحة بتبدأ والحركة واقفة
  },

  /* ===== موشن جرافيك (الأشكال اللي بتدخل وتخرج) ===== */
  motionGraphics: {
    enabled: true,
    rays: { on: true, opacity: 0.10, duration: 70, color1: '#ffd98a', color2: 'rgba(255,217,138,0)' },
    ribbon: { on: true, opacity: 0.14, duration: 13, width: 260 },
    shapes: { on: true, count: 14, sizeMin: 14, sizeMax: 58, durationMin: 9, durationMax: 20 },
    particles: { on: true, count: 26, sizeMin: 3, sizeMax: 8, durationMin: 8, durationMax: 18 },
    /* ألوان الصفحة: نبيتي / ذهبي / سماوي */
    palette: ['#8a2338', '#d9a441', '#7fc4e8', '#f3d79a']
  },

  /* صورة الكادر: زوم + بان + نبض النور + انعكاس */
  card: { zoom: 0.030, panX: 6, panY: 4, duration: 16 },
  clouds: { driftX: 30, driftY: 5, duration: 24, opacity: 0.95 },
  halo: { pulse: 0.30, duration: 7, color: 'rgba(255,214,140,0.55)' },
  reflect: { opacity: 0.16, duration: 11 },

  /* اللمعات */
  sparkles: { count: 12, sizeMin: 9, sizeMax: 20, durationMin: 5, durationMax: 11, opacity: 0.85 },

  /* الشخصية */
  character: { bob: 9, sway: 1.6, duration: 5 },

  /* العنوان */
  title: { sheen: true, sheenDuration: 2.4, delay: 0.3 },

  /* ===== النص الكينيتيك ===== */
  kinetic: {
    enabled: true,
    at: [4.53, 11.71, 18.76],   // بداية السطر ١، ٢، ٣ (ثانية على الصوت الأصلي)
    stagger: 0.07,              // المسافة بين كل كلمة واللي بعدها
    duration: 0.55,             // مدة دخول الكلمة
    rise: 16,                   // قد إيه بتطلع من تحت (بكسل)
    scale: 0.92,                // حجم البداية
    rotate: 1.6,                // ميلان خفيف بالدرجات
    highlight: true             // شريط ذهبي بيتحرك تحت السطر اللي بيتقال
  },

  /* فقاعة السؤال */
  bubble: { at: 24.83, popDuration: 0.55 },

  /* ===== الشخصية بتتفاعل مع الكلام ===== */
  charReact: {
    enabled: true,
    tilt: 4,          // ميلان ناحية السطر بالدرجات
    bounce: 10,       // نطة صغيرة بالبكسل
    duration: 0.8
  },

  /* ===== الانتقال بين الصفحات ===== */
  transition: {
    type: 'iris',     // iris | wipe | band
    duration: 1.1,
    color: '#fff6e0'
  },

  /* ===== الماسكوت (الشماس) ===== */
  mascot: {
    enabled: true,          // لما توصل طبقات المصمم بيتفعّل الـrig تلقائيًا
    mood: 'happy',          // مبتسم ضاحك مبسوط فرحان مرح — الوضع الافتراضي في كل صفحة
    breath: { scale: 0.02, duration: 4 },      // تنفس مستمر
    blink: { everyMin: 3, everyMax: 6, dur: 0.14 },  // رمش عشوائي
    headTilt: 2.2,          // ميل الراس بالدرجات
    talk: { enabled: true, sensitivity: 1.0, smooth: 0.55 }, // حركة البقّ مع مستوى الصوت
    pointOnQuestion: true   // إيد بتشاور على السؤال لما يوصل دوره
  },

  /* المقدمة */
  bumper: { enabled: true, duration: 5.0, chime: true },

  /* شريط الحلقات */
  episodes: { total: 6, current: 1 }
};
