# Updating index.html with the user's exact contact details:
# IG: 魔術師冠冠Julian | @ggjulian._.magic | https://www.instagram.com/ggjulian._.magic/
# Mail: s0225yee@gmail.com
# Phone: 0989131225
# Line ID: guan_yu520 -> https://line.me/ti/p/~guan_yu520

updated_html_with_contacts = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>魔術師冠冠 Julian (卓冠宇) | 文化資產・青銀共創魔術師 | 專注長輩陪伴與世代歡笑</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        primary: {
                            50: '#fffbeb',
                            100: '#fef3c7',
                            400: '#fbbf24',
                            500: '#f59e0b',
                            600: '#d97706',
                        },
                        warmorange: '#ff6b35',
                        warmcream: '#fffdfa',
                    },
                    fontFamily: {
                        sans: ['"Noto Sans TC"', 'system-ui', '-apple-system', 'sans-serif']
                    }
                }
            }
        }
    </script>
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
    <style>
        html { scroll-behavior: smooth; }
        .gradient-warm {
            background: linear-gradient(135deg, #ff8c42 0%, #f59e0b 100%);
        }
        .gradient-soft {
            background: linear-gradient(180deg, #fffdf8 0%, #fff7ed 100%);
        }
        .text-gradient {
            background: linear-gradient(135deg, #ea580c 0%, #d97706 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
    </style>
</head>
<body class="bg-warmcream text-neutral-800 font-sans antialiased selection:bg-amber-200">

    <!-- 頂部導航 -->
    <nav class="fixed top-0 left-0 w-full z-50 bg-white/90 backdrop-blur-md border-b border-amber-100 shadow-sm transition">
        <div class="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
            <a href="#" class="flex items-center gap-2">
                <span class="text-2xl">✨</span>
                <span class="font-black text-xl tracking-tight text-neutral-800">冠冠 <span class="text-amber-600 font-bold text-base">Julian</span></span>
            </a>
            <div class="hidden md:flex space-x-8 text-sm font-semibold text-neutral-600">
                <a href="#about" class="hover:text-amber-600 transition">關於我</a>
                <a href="#elderly" class="hover:text-amber-600 transition">長輩陪伴主題</a>
                <a href="#services" class="hover:text-amber-600 transition">服務方案</a>
                <a href="#highlights" class="hover:text-amber-600 transition">實績與特色</a>
                <a href="#contact" class="hover:text-amber-600 transition">檔期邀約</a>
            </div>
            <a href="#contact" class="px-5 py-2 text-xs md:text-sm font-bold rounded-full gradient-warm text-white hover:brightness-105 transition shadow-md shadow-amber-500/25">
                立即洽詢
            </a>
        </div>
    </nav>

    <!-- Hero 焦點區 -->
    <header class="pt-32 pb-20 px-6 gradient-soft relative overflow-hidden">
        <div class="max-w-4xl mx-auto text-center space-y-6 relative z-10">
            <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-amber-100/80 border border-amber-200 text-amber-800 text-xs md:text-sm font-bold shadow-sm">
                <i data-lucide="sparkles" class="w-4 h-4 text-amber-600"></i>
                文化資產創意獎入圍 ｜ 官方街頭藝人認證 ｜ 專注長輩陪伴與青銀共創
            </div>
            
            <h1 class="text-3xl sm:text-5xl md:text-6xl font-black text-neutral-900 leading-tight tracking-tight">
                用魔術走進長輩心坎<br>
                把<span class="text-gradient">歡笑、記憶與活力</span>帶回社區日常
            </h1>
            
            <p class="text-neutral-600 text-base sm:text-lg max-w-2xl mx-auto leading-relaxed font-normal">
                我是 <strong>魔術師冠冠 Julian (卓冠宇)</strong>。以長者為核心主題，結合在地文化記憶與活潑互動的青年魔術師。深耕長照機構陪伴、文創街頭展演與校園魔術教育，用奇蹟拉近人與人最真摯的距離。
            </p>

            <div class="pt-4 flex flex-col sm:flex-row gap-4 justify-center items-center">
                <a href="#contact" class="w-full sm:w-auto px-8 py-3.5 font-bold rounded-xl gradient-warm text-white hover:brightness-110 transition shadow-lg shadow-amber-500/30 flex items-center justify-center gap-2 text-sm sm:text-base">
                    <i data-lucide="calendar" class="w-4 h-4"></i> 邀約演出 / 課程諮詢
                </a>
                <a href="#elderly" class="w-full sm:w-auto px-8 py-3.5 font-bold rounded-xl bg-white border border-neutral-200 text-neutral-700 hover:bg-neutral-50 transition flex items-center justify-center gap-2 text-sm sm:text-base shadow-sm">
                    <i data-lucide="heart" class="w-4 h-4 text-rose-500"></i> 認識長輩主題魔術
                </a>
            </div>
        </div>

        <div class="absolute -top-24 -left-24 w-96 h-96 bg-amber-200/30 rounded-full blur-3xl pointer-events-none"></div>
        <div class="absolute -bottom-24 -right-24 w-96 h-96 bg-orange-200/30 rounded-full blur-3xl pointer-events-none"></div>
    </header>

    <!-- 實績背書 -->
    <section id="highlights" class="py-12 bg-white border-y border-amber-100">
        <div class="max-w-6xl mx-auto px-6 grid grid-cols-2 md:grid-cols-4 gap-6 text-center">
            <div class="p-4 rounded-2xl bg-amber-50/50 border border-amber-100">
                <div class="text-3xl sm:text-4xl font-black text-amber-600">近千場</div>
                <div class="text-xs sm:text-sm font-semibold text-neutral-600 mt-1">街頭與各類實戰演出經驗</div>
            </div>
            <div class="p-4 rounded-2xl bg-orange-50/50 border border-orange-100">
                <div class="text-3xl sm:text-4xl font-black text-orange-600">200萬+</div>
                <div class="text-xs sm:text-sm font-semibold text-neutral-600 mt-1">自媒體單支短影音爆款流量</div>
            </div>
            <div class="p-4 rounded-2xl bg-amber-50/50 border border-amber-100">
                <div class="text-3xl sm:text-4xl font-black text-amber-600">數百小時</div>
                <div class="text-xs sm:text-sm font-semibold text-neutral-600 mt-1">校園與補習班魔術教學實務</div>
            </div>
            <div class="p-4 rounded-2xl bg-orange-50/50 border border-orange-100">
                <div class="text-3xl sm:text-4xl font-black text-orange-600">A+ 肯定</div>
                <div class="text-xs sm:text-sm font-semibold text-neutral-600 mt-1">文化部文資創意獎入圍</div>
            </div>
        </div>
    </section>

    <!-- 長照與長輩專屬主題區 -->
    <section id="elderly" class="py-20 px-6 bg-amber-50/40 border-b border-amber-100">
        <div class="max-w-5xl mx-auto space-y-10">
            <div class="text-center space-y-3">
                <div class="inline-block px-3 py-1 bg-rose-100 text-rose-800 text-xs font-bold rounded-md">CORE THEME</div>
                <h2 class="text-3xl sm:text-4xl font-black text-neutral-900">為長輩量身設計的「溫度魔術」</h2>
                <p class="text-neutral-600 text-sm max-w-xl mx-auto">不只是單向觀看，而是透過手眼互動、懷舊故事與尊重陪伴，讓長者成為舞台上的主角。</p>
            </div>

            <div class="grid md:grid-cols-3 gap-6">
                <div class="p-6 rounded-2xl bg-white border border-amber-100 shadow-sm space-y-3">
                    <div class="w-10 h-10 rounded-lg bg-amber-100 text-amber-600 flex items-center justify-center font-bold">
                        <i data-lucide="sparkles" class="w-5 h-5"></i>
                    </div>
                    <h3 class="font-bold text-neutral-900 text-lg">懷舊文化連結</h3>
                    <p class="text-xs sm:text-sm text-neutral-600 leading-relaxed">
                        將傳統文化資產與長輩熟悉的時代記憶融入魔術道具與說話情境，自然打開話題，引導長者侃侃而談。
                    </p>
                </div>

                <div class="p-6 rounded-2xl bg-white border border-amber-100 shadow-sm space-y-3">
                    <div class="w-10 h-10 rounded-lg bg-rose-100 text-rose-600 flex items-center justify-center font-bold">
                        <i data-lucide="hand" class="w-5 h-5"></i>
                    </div>
                    <h3 class="font-bold text-neutral-900 text-lg">活化互動與復能感</h3>
                    <p class="text-xs sm:text-sm text-neutral-600 leading-relaxed">
                        低壓力、溫和且好上手的桌邊手指魔術，引導長輩動手參與、刺激認知與手眼協調，在驚奇中獲得滿滿成就感。
                    </p>
                </div>

                <div class="p-6 rounded-2xl bg-white border border-amber-100 shadow-sm space-y-3">
                    <div class="w-10 h-10 rounded-lg bg-emerald-100 text-emerald-600 flex items-center justify-center font-bold">
                        <i data-lucide="users" class="w-5 h-5"></i>
                    </div>
                    <h3 class="font-bold text-neutral-900 text-lg">青銀共創跨代同樂</h3>
                    <p class="text-xs sm:text-sm text-neutral-600 leading-relaxed">
                        以年輕人的滿滿活力感染全場，打破世代溝通鴻溝，讓照護者、志工與長輩一同笑聲不斷。
                    </p>
                </div>
            </div>
        </div>
    </section>

    <!-- 關於我 / 核心故事 -->
    <section id="about" class="py-20 px-6 bg-warmcream">
        <div class="max-w-5xl mx-auto grid md:grid-cols-2 gap-12 items-center">
            <div class="space-y-6">
                <div class="inline-block px-3 py-1 bg-amber-100 text-amber-800 text-xs font-bold rounded-md">ABOUT JULIAN</div>
                <h2 class="text-3xl sm:text-4xl font-black text-neutral-900 leading-tight">
                    具備雙社團視野的<br>
                    <span class="text-gradient">新世代活動型魔術師</span>
                </h2>
                <p class="text-neutral-600 leading-relaxed text-sm sm:text-base">
                    曾任<strong>魔術社與自媒體研究社社長</strong>，並經營擁有 <strong>200 萬次觀看</strong>的短影音創作。這讓我除了具備紮實的魔術手法與教學功力外，更深諳「如何抓住全年齡層觀眾注意力」與「如何企劃具擴散力的活動」。
                </p>
                <p class="text-neutral-600 leading-relaxed text-sm sm:text-base">
                    從假日在街頭面對數百位陌生群眾的即興控場，到平日走進長照中心握著阿公阿嬤的手變出驚喜——我深信魔術的真正價值在於<strong>拉近人心、傳遞溫暖</strong>。
                </p>
                
                <div class="pt-2 flex flex-wrap gap-2 text-xs font-semibold text-neutral-700">
                    <span class="px-3 py-1.5 bg-white border border-neutral-200 rounded-lg shadow-sm flex items-center gap-1">
                        <i data-lucide="award" class="w-3.5 h-3.5 text-amber-600"></i> 文化部文資創意獎入圍
                    </span>
                    <span class="px-3 py-1.5 bg-white border border-neutral-200 rounded-lg shadow-sm flex items-center gap-1">
                        <i data-lucide="badge-check" class="w-3.5 h-3.5 text-amber-600"></i> 合格街頭藝人認證
                    </span>
                    <span class="px-3 py-1.5 bg-white border border-neutral-200 rounded-lg shadow-sm flex items-center gap-1">
                        <i data-lucide="book-open" class="w-3.5 h-3.5 text-amber-600"></i> 豐富校園/補習班魔術教學資歷
                    </span>
                </div>
            </div>

            <!-- 個人品牌小檔案卡片 -->
            <div class="relative">
                <div class="p-6 rounded-3xl bg-white border border-amber-100 shadow-xl space-y-4">
                    <div class="aspect-[4/3] rounded-2xl bg-gradient-to-tr from-amber-400 to-orange-400 flex flex-col items-center justify-center text-white p-6 text-center shadow-inner">
                        <i data-lucide="sparkles" class="w-14 h-14 mb-2"></i>
                        <span class="font-black text-2xl">魔術師冠冠 Julian</span>
                        <span class="text-xs opacity-90 mt-1">卓冠宇 ｜ 文化資產・青銀共創魔術師</span>
                        <a href="https://www.instagram.com/ggjulian._.magic/" target="_blank" class="mt-3 px-3 py-1 bg-white/20 hover:bg-white/30 backdrop-blur-sm rounded-full text-[11px] font-semibold transition flex items-center gap-1">
                            <i data-lucide="instagram" class="w-3 h-3"></i> @ggjulian._.magic
                        </a>
                    </div>
                    <div class="bg-amber-50/70 p-4 rounded-xl text-xs text-neutral-600 leading-relaxed">
                        💡 <strong>活動企劃與教學優勢：</strong> 具備豐富課程編排與大中小型活動主持能力，能靈活配合長照機構、市集或主辦方需求調整節目節奏。
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- 服務項目 -->
    <section id="services" class="py-20 px-6 bg-white border-t border-amber-100">
        <div class="max-w-6xl mx-auto space-y-12">
            <div class="text-center space-y-3">
                <div class="inline-block px-3 py-1 bg-amber-100 text-amber-800 text-xs font-bold rounded-md">SERVICES</div>
                <h2 class="text-3xl font-black text-neutral-900">三大主力合作方案</h2>
                <p class="text-neutral-500 text-sm max-w-lg mx-auto">針對長照機構、文創市集展演、校園營隊教學提供客製化內容</p>
            </div>

            <div class="grid md:grid-cols-3 gap-8">
                <!-- 方案 1 -->
                <div class="p-8 rounded-2xl bg-warmcream border border-amber-200/60 hover:shadow-xl transition-all duration-300 space-y-4 flex flex-col justify-between">
                    <div class="space-y-4">
                        <div class="w-12 h-12 rounded-xl bg-amber-500/10 text-amber-600 flex items-center justify-center">
                            <i data-lucide="heart-handshake" class="w-6 h-6"></i>
                        </div>
                        <h3 class="text-xl font-bold text-neutral-900">長照機構 / 長輩主題專屬魔術</h3>
                        <p class="text-neutral-600 text-sm leading-relaxed">
                            專為日照中心、養護機構、樂齡據點量身打造。強調近距離互動與懷舊對話，讓長者在輕鬆無負擔的氛圍中感受滿滿溫暖。
                        </p>
                        <ul class="text-xs text-neutral-500 space-y-1.5 pt-2">
                            <li class="flex items-center gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-amber-600"></i> 桌邊近景魔術 / 互動舞台演出</li>
                            <li class="flex items-center gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-amber-600"></i> 長輩簡易健腦魔術手作體驗</li>
                        </ul>
                    </div>
                    <a href="#contact" class="pt-4 text-xs font-bold text-amber-600 hover:text-amber-700 flex items-center gap-1">諮詢此方案 →</a>
                </div>

                <!-- 方案 2 -->
                <div class="p-8 rounded-2xl bg-warmcream border border-amber-200/60 hover:shadow-xl transition-all duration-300 space-y-4 flex flex-col justify-between">
                    <div class="space-y-4">
                        <div class="w-12 h-12 rounded-xl bg-orange-500/10 text-orange-600 flex items-center justify-center">
                            <i data-lucide="compass" class="w-6 h-6"></i>
                        </div>
                        <h3 class="text-xl font-bold text-neutral-900">文創市集 / 街頭藝術展演</h3>
                        <p class="text-neutral-600 text-sm leading-relaxed">
                            擁有官方街頭藝人認證與豐富實戰控場經驗。結合幽默對話與高節奏手法，能迅速聚集人潮，帶動活動現場熱度與社群討論。
                        </p>
                        <ul class="text-xs text-neutral-500 space-y-1.5 pt-2">
                            <li class="flex items-center gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-orange-600"></i> 地方創生展演 / 文創園區市集</li>
                            <li class="flex items-center gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-orange-600"></i> 節慶慶典 / 品牌快閃活動</li>
                        </ul>
                    </div>
                    <a href="#contact" class="pt-4 text-xs font-bold text-amber-600 hover:text-amber-700 flex items-center gap-1">諮詢此方案 →</a>
                </div>

                <!-- 方案 3 -->
                <div class="p-8 rounded-2xl bg-warmcream border border-amber-200/60 hover:shadow-xl transition-all duration-300 space-y-4 flex flex-col justify-between">
                    <div class="space-y-4">
                        <div class="w-12 h-12 rounded-xl bg-amber-500/10 text-amber-600 flex items-center justify-center">
                            <i data-lucide="graduation-cap" class="w-6 h-6"></i>
                        </div>
                        <h3 class="text-xl font-bold text-neutral-900">校園營隊 / 補習班魔術工作坊</h3>
                        <p class="text-neutral-600 text-sm leading-relaxed">
                            深耕兒童與青少年魔術教學，累積數百小時實務授課經驗。引導孩子從魔術中培養自信表達、舞台台風與科學邏輯思考。
                        </p>
                        <ul class="text-xs text-neutral-500 space-y-1.5 pt-2">
                            <li class="flex items-center gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-amber-600"></i> 寒暑假魔術專題營隊 / 補習班特色課</li>
                            <li class="flex items-center gap-1.5"><i data-lucide="check" class="w-3.5 h-3.5 text-amber-600"></i> 國小課後社團 / 親子日互動講座</li>
                        </ul>
                    </div>
                    <a href="#contact" class="pt-4 text-xs font-bold text-amber-600 hover:text-amber-700 flex items-center gap-1">諮詢此方案 →</a>
                </div>
            </div>
        </div>
    </section>

    <!-- 合作與預約洽詢 -->
    <section id="contact" class="py-20 px-6 gradient-soft border-t border-amber-100">
        <div class="max-w-4xl mx-auto space-y-12">
            <div class="text-center space-y-3">
                <div class="inline-block px-3 py-1 bg-amber-100 text-amber-800 text-xs font-bold rounded-md">CONTACT & BOOKING</div>
                <h2 class="text-3xl sm:text-4xl font-black text-neutral-900">邀請 冠冠 為活動注入溫暖與驚喜</h2>
                <p class="text-neutral-600 text-sm">歡迎直接點擊下方社群/電話直接聯繫，或填寫需求單！</p>
            </div>

            <!-- 真實個人聯絡管道按鈕 -->
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-4">
                <!-- LINE -->
                <a href="https://line.me/ti/p/~guan_yu520" target="_blank" class="p-5 rounded-2xl bg-white border border-amber-100 shadow-sm flex flex-col items-center justify-center gap-2 hover:border-emerald-400 hover:shadow-md transition text-neutral-700 group">
                    <i data-lucide="message-circle" class="w-7 h-7 text-emerald-500 group-hover:scale-110 transition"></i>
                    <span class="text-sm font-bold text-neutral-900">官方 LINE</span>
                    <span class="text-xs text-neutral-500">ID: guan_yu520</span>
                </a>
                <!-- Instagram -->
                <a href="https://www.instagram.com/ggjulian._.magic/" target="_blank" class="p-5 rounded-2xl bg-white border border-amber-100 shadow-sm flex flex-col items-center justify-center gap-2 hover:border-pink-400 hover:shadow-md transition text-neutral-700 group">
                    <i data-lucide="instagram" class="w-7 h-7 text-pink-500 group-hover:scale-110 transition"></i>
                    <span class="text-sm font-bold text-neutral-900">Instagram</span>
                    <span class="text-xs text-neutral-500">@ggjulian._.magic</span>
                </a>
                <!-- Email -->
                <a href="mailto:s0225yee@gmail.com" class="p-5 rounded-2xl bg-white border border-amber-100 shadow-sm flex flex-col items-center justify-center gap-2 hover:border-amber-400 hover:shadow-md transition text-neutral-700 group">
                    <i data-lucide="mail" class="w-7 h-7 text-amber-500 group-hover:scale-110 transition"></i>
                    <span class="text-sm font-bold text-neutral-900">電子信箱</span>
                    <span class="text-xs text-neutral-500">s0225yee@gmail.com</span>
                </a>
                <!-- Phone -->
                <a href="tel:0989131225" class="p-5 rounded-2xl bg-white border border-amber-100 shadow-sm flex flex-col items-center justify-center gap-2 hover:border-blue-400 hover:shadow-md transition text-neutral-700 group">
                    <i data-lucide="phone" class="w-7 h-7 text-blue-500 group-hover:scale-110 transition"></i>
                    <span class="text-sm font-bold text-neutral-900">電話預約</span>
                    <span class="text-xs text-neutral-500">0989-131-225</span>
                </a>
            </div>

            <!-- 預約需求表單 -->
            <form action="mailto:s0225yee@gmail.com" method="post" enctype="text/plain" class="p-8 sm:p-10 rounded-3xl bg-white border border-amber-100 shadow-xl space-y-6">
                <h3 class="text-lg font-bold text-neutral-900 border-b border-neutral-100 pb-3">演出與合作需求單</h3>
                
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-bold text-neutral-600 mb-2">單位 / 聯絡人姓名 *</label>
                        <input type="text" name="聯絡人" required placeholder="例如：某某基金會 / 陳小姐" class="w-full px-4 py-3 rounded-xl bg-neutral-50 border border-neutral-200 text-sm focus:border-amber-500 focus:bg-white focus:outline-none transition">
                    </div>
                    <div>
                        <label class="block text-xs font-bold text-neutral-600 mb-2">聯絡電話 / LINE ID *</label>
                        <input type="text" name="電話或LINE" required placeholder="例如：0912-345-678" class="w-full px-4 py-3 rounded-xl bg-neutral-50 border border-neutral-200 text-sm focus:border-amber-500 focus:bg-white focus:outline-none transition">
                    </div>
                </div>

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-bold text-neutral-600 mb-2">預計活動日期</label>
                        <input type="date" name="活動日期" class="w-full px-4 py-3 rounded-xl bg-neutral-50 border border-neutral-200 text-sm focus:border-amber-500 focus:bg-white focus:outline-none transition">
                    </div>
                    <div>
                        <label class="block text-xs font-bold text-neutral-600 mb-2">活動性質</label>
                        <select name="活動性質" class="w-full px-4 py-3 rounded-xl bg-neutral-50 border border-neutral-200 text-sm focus:border-amber-500 focus:bg-white focus:outline-none transition">
                            <option>長照機構 / 樂齡據點演出與互動</option>
                            <option>文創市集 / 街頭藝術 / 節慶展演</option>
                            <option>寒暑期魔術營 / 補習班課程講座</option>
                            <option>文化資產推廣 / 社區青銀專案合作</option>
                            <option>其他客製活動需求</option>
                        </select>
                    </div>
                </div>

                <div>
                    <label class="block text-xs font-bold text-neutral-600 mb-2">活動地點與需求備註</label>
                    <textarea name="需求備註" rows="4" placeholder="請填寫活動預計地點、對象（如長輩人數、學童年齡）、預算範圍或特殊需求..." class="w-full px-4 py-3 rounded-xl bg-neutral-50 border border-neutral-200 text-sm focus:border-amber-500 focus:bg-white focus:outline-none transition"></textarea>
                </div>

                <button type="submit" class="w-full py-4 rounded-xl gradient-warm text-white font-bold text-base hover:brightness-105 transition shadow-lg shadow-amber-500/25">
                    確認送出需求 🚀
                </button>
            </form>
        </div>
    </section>

    <!-- 頁尾 -->
    <footer class="py-8 px-6 bg-neutral-900 text-neutral-400 text-center text-xs space-y-2">
        <p class="font-bold text-neutral-200">魔術師冠冠 Julian (卓冠宇) ｜ 文化資產・青銀共創魔術師</p>
        <p>LINE: guan_yu520 ｜ Email: s0225yee@gmail.com ｜ 電話: 0989-131-225</p>
        <p class="text-neutral-500 pt-2">© 2026 魔術師冠冠 Julian. All rights reserved. 堅持用魔術點亮世代歡笑。</p>
    </footer>

    <script>
        lucide.createIcons();
    </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(updated_html_with_contacts)

print("index.html with user contact info created successfully.")