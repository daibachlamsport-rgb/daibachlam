"""Dựng các bài viết, trang danh sách bài, thẻ tin ở trang chủ và sitemap.
Thêm bài mới: thêm một mục vào đầu BAI rồi chạy  python build/bai_viet.py  và  sh build/css.sh
Mỗi khối nội dung: '## tiêu đề' là mục, '- a | b' là danh sách, '> câu' là câu nhấn, còn lại là đoạn văn."""
import html, json, os, re

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
WEB = 'https://daibachlam.com.vn/'
MENU = [('trang-chu', 'Trang chủ'), ('giai-phap', 'Giải pháp'), ('cong-nghe-ai', 'Công nghệ AI'), ('ung-dung', 'Ứng dụng'),
        ('ve-chung-toi', 'Về chúng tôi'), ('he-sinh-thai', 'Hệ sinh thái'), ('tin-tuc', 'Tin tức'), ('tuyen-dung', 'Tuyển dụng')]

BAI = [
    dict(slug='c-cut-dung-video-tren-dien-thoai', ngay='2026-12-26', nhom='Ứng dụng', app='c-cut', tenapp='C-Cut',
         anh='../assets/ung-dung/bia-c-cut.jpg',
         tieude='C-Cut: nhân viên cửa hàng tự dựng video ngay trên điện thoại',
         mota='Clip quay thô 37,7 giây còn 29,7 giây sau khi C-Cut bỏ đoạn thừa. Xem công cụ dựng video do Đại Bách Lâm tự phát triển.',
         video='../assets/ung-dung/c-cut-34s.mp4', poster='../assets/ung-dung/c-cut-poster.jpg',
         noidung=['Bán giày, vợt trên mạng cần video mỗi ngày. Người hiểu sản phẩm nhất lại là nhân viên cửa hàng, không phải người dựng phim. C-Cut ra đời để họ quay xong là tự dựng được, ngay trên điện thoại.',
                  '## Việc khó nằm ở khâu dựng',
                  'Một clip nói trước máy quay thường có chỗ ngập ngừng, câu nói lại, vài giây im lặng. Cắt tay từng đoạn rồi gõ phụ đề từng chữ mới là phần mất thời gian.',
                  '## C-Cut làm gì',
                  '- Cắt thông minh: chuyển lời nói thành chữ, chia thành từng câu. Gạt công tắc để giữ hoặc bỏ. | Cảnh phụ: thả ảnh cận sản phẩm vào đúng lúc đang nói tới. | Phụ đề: chữ khớp lời, có sẵn kho phông tiếng Việt, sửa chính tả tại chỗ. | Ảnh bìa: chọn một khung hình, gõ tiêu đề, bấm một lần là xong.',
                  '## Một ví dụ thật',
                  'Trong video ở đầu bài, clip quay thô dài 37,7 giây. Sau khi C-Cut bỏ khoảng lặng và câu nói lại, bản đăng kênh còn 29,7 giây mà vẫn đủ ý.',
                  '> Mỗi nhân viên là một nhà sáng tạo. Máy lo phần dựng, người lo phần hiểu sản phẩm.',
                  '## Hợp với ai',
                  'Cửa hàng, chuỗi bán lẻ và đội LIVE cần nhiều video ngắn mà không muốn phụ thuộc vào một người dựng. C-Cut mở trên trình duyệt nên cả đội dùng chung, không phải cài phần mềm nặng.']),
    dict(slug='robot-ghim-live', ngay='2026-12-26', nhom='Ứng dụng', app='robot-ghim-live', tenapp='Robot ghim LIVE',
         anh='../assets/ung-dung/bia-robot.jpg',
         tieude='Robot ghim LIVE: khách vừa hỏi, sản phẩm đã hiện trên màn hình',
         mota='Tiện ích đọc bình luận và nghe host nói trong phiên LIVE TikTok để ghim đúng sản phẩm. Đại Bách Lâm đang thử nghiệm tại phòng LIVE của mình.',
         noidung=['Phiên LIVE đông khách thì bình luận trôi rất nhanh. Host vừa giới thiệu sản phẩm, vừa đọc câu hỏi, vừa tìm món trong giỏ để ghim. Chậm vài giây là khách đã lướt đi.',
                  '## Robot hiểu câu hỏi của khách',
                  'Robot chạy ngay trên trình duyệt Chrome, đọc bình luận trong bảng điều khiển LIVE rồi tìm món phù hợp trong giỏ.',
                  '- “Giày nào dưới 1 triệu”: lọc theo loại hàng và tầm giá, bỏ qua món đã hết. | “Hết size 42 rồi à”: hiện mẫu cùng loại, giá gần nhất để host giới thiệu thay. | “Ghim mã 17” do host nói: ghim đúng món số 17, không cần chạm chuột.',
                  '## Biết lúc nào nên im lặng',
                  'Robot chỉ ghim khi chắc chắn. Câu không rõ hỏi món nào thì chuyển vào hàng chờ cho host. Robot không trả lời thay người, không gửi tin nhắn cho khách và không ghi âm. Host tự ghim món nào thì robot giữ nguyên món đó.',
                  '> Host tập trung nói chuyện với khách. Việc tìm và ghim để robot lo.',
                  '## Đang ở giai đoạn nào',
                  'Robot đang được thử nghiệm trong các phiên LIVE TikTok của chính Đại Bách Lâm. Mỗi lần host sửa một lần ghim chưa đúng, robot ghi lại để người quản lý duyệt và bổ sung cho bản sau.']),
    dict(slug='quan-ly-live-tiktok-shop', ngay='2026-12-26', nhom='Ứng dụng', app='quan-ly-live', tenapp='Quản lý LIVE',
         anh='../assets/ung-dung/bia-live.jpg',
         tieude='Xếp ca LIVE không còn trùng người: cách đội TikTok Shop làm việc',
         mota='Lịch ca, kết quả từng phiên và đánh giá host nằm chung một ứng dụng. Trùng giờ hay thiếu người là báo ngay khi xếp lịch.',
         noidung=['Đội LIVE nhiều kênh, nhiều ca, nhiều host. Xếp lịch bằng bảng tính thì dễ trùng người, còn muốn biết ca nào hiệu quả lại phải cộng tay từ nhiều nguồn.',
                  '## Xếp lịch là thấy lỗi',
                  'Lịch tuần hiện thành bảng ngày và khung giờ của từng kênh. Chọn host vào ô, ứng dụng báo ngay nếu một người bị xếp hai nơi cùng giờ, ca nào chưa có người và ai chưa có ca trong tuần.',
                  '## Biết ca nào thật sự hiệu quả',
                  'Lịch được ghép với phiên LIVE đã diễn ra. Doanh số dùng để đánh giá là số còn lại sau khi trừ đơn huỷ, giao không thành và trả hàng, nên ca nhiều đơn huỷ không còn trông đẹp hơn thực tế.',
                  '- Xem kết quả theo kênh, khung giờ, ngày trong tuần và từng host. | Hai host nối ca trong một phiên thì kết quả được tách cho từng người. | Tra tồn kho theo mã và size ngay khi đang LIVE.',
                  '## Ai thấy phần người đó',
                  'Host mở điện thoại là thấy ca của mình, kết quả của mình và mẫu bán chạy. Quản lý thấy toàn đội. Quyền xem được kiểm tra ở máy chủ, không chỉ ẩn nút trên màn hình.',
                  '> Lịch rõ ràng, số liệu công bằng thì cả đội dễ nói chuyện với nhau hơn.']),
    dict(slug='ton-kho-lech-giua-cac-kenh', ngay='2026-12-26', nhom='Đại lý', app='ton-kho', tenapp='Đồng bộ tồn kho',
         anh='../assets/ung-dung/bia-ton-kho.jpg',
         tieude='Tồn kho lệch giữa các kênh: vì sao và xử lý thế nào',
         mota='Bán trên website, TikTok Shop, Shopee và cửa hàng cùng lúc rất dễ bán vượt tồn. Kinh nghiệm xử lý từ hệ thống của Đại Bách Lâm.',
         noidung=['Đôi giày cuối cùng vừa bán ở cửa hàng, vài phút sau có khách đặt đúng đôi đó trên mạng. Shop phải huỷ đơn, khách mất lòng tin, gian hàng bị ảnh hưởng. Chuyện này xảy ra với hầu hết shop bán nhiều kênh.',
                  '## Nguyên nhân thường gặp',
                  '- Mỗi kênh giữ một con số tồn riêng, sửa bằng tay. | Cùng một sản phẩm nhưng mã đặt khác nhau ở từng nơi. | Tồn của nhà cung cấp gửi bằng file, tới lúc cập nhật thì đã cũ.',
                  '## Cách chúng tôi làm',
                  'Trước hết là một nguồn tồn kho duy nhất. Các kênh chỉ nhận số từ nguồn đó, không ai sửa riêng trên từng kênh nữa.',
                  'Tiếp theo là một mã duy nhất cho từng size, từng màu, giống nhau ở mọi nơi. Bước này tốn công nhất nhưng thiếu nó thì phần sau không chạy được.',
                  'Cuối cùng là để máy tính lại và cập nhật tự động trong ngày. Máy so với số đang hiện trên kênh rồi chỉ sửa chỗ lệch, luôn giữ lại một phần tồn an toàn cho cửa hàng.',
                  '> Thiếu dữ liệu mới thì không vội đổi số. Quy tắc nhỏ này tránh được nhiều lần báo hết hàng oan.',
                  '## Bắt đầu từ đâu',
                  'Hãy lấy 20 mã bán chạy nhất, đối chiếu mã và tồn trên mọi kênh. Nếu đã lệch ở 20 mã này, nên làm lại nguồn tồn kho trước khi mở thêm kênh mới.']),
    dict(slug='tro-ly-ai-theo-phong-ban', ngay='2026-12-26', nhom='Ứng dụng', app='tro-ly-ai', tenapp='Trợ lý AI theo phòng ban',
         anh='../assets/ung-dung/bia-ai.jpg',
         tieude='Trợ lý AI theo phòng ban: việc nào giao cho AI, việc nào không',
         mota='Đại Bách Lâm giao cho AI phần việc lặp lại như tổng hợp số liệu, soạn nháp và nhắc việc. Con người giữ quyền quyết định.',
         noidung=['Nhiều doanh nghiệp bắt đầu với AI bằng một ô chat rồi dừng lại ở đó. Chúng tôi đi hướng khác: mỗi phòng ban có một trợ lý riêng, làm đúng quy trình của phòng đó và có lịch làm việc hằng ngày.',
                  '## Việc giao cho AI',
                  '- Tổng hợp số liệu các kênh mỗi sáng, trước giờ họp. | Soát đơn trễ, đơn huỷ và mẫu sắp hết hàng. | Theo dõi chiến dịch quảng cáo và báo khi có dấu hiệu bất thường. | Soạn nháp kịch bản, bài viết và câu trả lời khách theo mẫu đã duyệt.',
                  '## Việc con người giữ lại',
                  'Tăng ngân sách, đổi giá, chốt chương trình khuyến mại hay xử lý khiếu nại khó đều phải có người duyệt. Trợ lý trình phương án kèm lý do, người phụ trách bấm đồng ý hoặc yêu cầu làm lại.',
                  '> AI làm nhanh phần lặp lại. Trách nhiệm vẫn thuộc về con người.',
                  '## Bài học khi triển khai',
                  'Viết quy trình trước, giao AI sau. Việc chưa có quy trình rõ thì AI cũng làm lộn xộn.',
                  'Thống nhất một bộ chỉ số. Hai phòng tính doanh số theo hai cách thì trợ lý nào cũng trả lời khác nhau.',
                  'Bắt đầu từ một việc nhỏ, lặp lại mỗi ngày và dễ kiểm tra. Báo cáo buổi sáng là điểm khởi đầu tốt.']),
    dict(slug='dai-ly-xuat-sac-nhat-2026-li-ning', ngay='2026-12-26', nhom='Thành tựu', san=True,
         anh='assets/pq2026-vinh-danh-dai-ly-xuat-sac.jpg',
         tieude='Đại Bách Lâm là một trong hai Đại lý xuất sắc nhất năm 2026 ngành hàng cầu lông Li-Ning Việt Nam',
         mota='Khoảnh khắc vinh danh tại Gala Dinner “Bứt tốc – Thành công”, Phú Quốc 20–22/12/2026.'),
]

STYLE = '''    .display, h1, .prose-vn h2 { font-family: 'Saira', 'Be Vietnam Pro', sans-serif; font-style: italic; font-weight: 800; text-wrap: balance; }
    h1 { line-height: 1.25 !important; }
    :focus-visible { outline: 3px solid #F0BC3F; outline-offset: 2px; }
    .prose-vn p { margin-top: 1.1rem; line-height: 1.85; color: #3F3336; font-size: 1.0625rem; max-width: 70ch; }
    .prose-vn h2 { margin-top: 2.4rem; font-size: 1.5rem; line-height: 1.3; color: #170A0C; }
    .prose-vn ul { margin-top: 1rem; padding-left: 1.25rem; list-style: disc; color: #3F3336; line-height: 1.75; max-width: 70ch; } .prose-vn li { margin-top: .5rem; } .prose-vn li::marker { color: #B4000C; }
    .prose-vn blockquote { margin: 1.8rem 0; padding-left: 1.2rem; border-left: 5px solid #F0BC3F; font: italic 700 1.3rem/1.5 'Saira', sans-serif; color: #170A0C; max-width: 34ch; text-wrap: balance; }
    h3 { text-wrap: balance; } p, li { text-wrap: pretty; }'''

NAV_CSS = '''    /* menu bài viết */
    .mn { display: flex; overflow-x: auto; scrollbar-width: none; } .mn::-webkit-scrollbar { display: none; }
    .mn a { flex: none; padding: .75rem .85rem; font-size: .9rem; font-weight: 600; color: #3B2A2D; white-space: nowrap; } .mn a:hover { color: #B4000C; } .mn a[aria-current] { color: #B4000C; box-shadow: inset 0 -3px #B4000C; }
    .bai { display: flex; flex-direction: column; background: #fff; border: 1px solid #E6DDDE; border-radius: 8px; overflow: hidden; transition: border-color .2s; } .bai:hover { border-color: #B4000C; }
    .bai img { width: 100%; aspect-ratio: 16/9; object-fit: cover; } .bai > div { padding: 1.1rem 1.2rem 1.3rem; } .bai small { color: #B4000C; font-weight: 700; font-size: .82rem; } .bai h3 { margin-top: .3rem; font-weight: 700; font-size: 1.08rem; line-height: 1.45; color: #170A0C; } .bai:hover h3 { color: #B4000C; } .bai p { margin-top: .5rem; font-size: .93rem; line-height: 1.6; color: #5B4B4E; }'''

e = html.escape
ngayvn = lambda d: '/'.join(reversed(d.split('-')))


def header(goc='../'):
    m = ''.join(f'<a href="{goc}#{i}"{" aria-current=page" if i == "tin-tuc" else ""}>{n}</a>' for i, n in MENU)
    return f'''<header class="sticky top-0 z-50 bg-white border-b border-slate-200">
    <div class="max-w-6xl mx-auto px-4 sm:px-6">
      <div class="h-16 flex items-center justify-between gap-4">
        <a href="{goc}" class="flex items-center gap-3" aria-label="Đại Bách Lâm - Trang chủ"><img src="{goc}assets/brand/dbl-logo.png" alt="Logo DBL - Đại Bách Lâm" class="h-10 sm:h-11 w-auto" width="480" height="197" /><span class="display text-navy text-xl hidden sm:block">ĐẠI BÁCH LÂM</span></a>
        <a href="{goc}#hop-tac" class="bg-brand hover:bg-brand-dark text-white font-bold px-5 py-2.5 text-sm">Liên hệ báo giá</a>
      </div>
      <nav class="mn -mx-4 px-1 sm:mx-0 sm:px-0" aria-label="Menu chính">{m}</nav>
      <script>{{ const m = document.querySelector(".mn"), a = m.querySelector("[aria-current]"); m.scrollLeft = a.offsetLeft - (m.clientWidth - a.offsetWidth) / 2; }}</script>
    </div>
  </header>'''


def the(b, goc_tin='', goc_anh=''):
    """goc_tin: đường tới thư mục tin-tuc; goc_anh: tiền tố ảnh tính từ thư mục tin-tuc."""
    anh = os.path.normpath(os.path.join('tin-tuc', b['anh'])).replace('\\', '/') if goc_tin == 'tin-tuc/' else b['anh']
    return f'''<a class="bai" href="{goc_tin}{b['slug']}.html"><img src="{anh}" alt="" width="1200" height="675" loading="lazy" /><div><small>{b['nhom']}</small><h3>{e(b['tieude'])}</h3><p>{e(b['mota'])}</p></div></a>'''


def lienquan(b):
    khac = [x for x in BAI if x is not b][:3]
    return f'''<section class="mt-14">
      <div class="flex flex-wrap items-end justify-between gap-3"><h2 class="display text-2xl text-navy">Bài viết khác</h2><a href="./" class="font-bold text-brand underline underline-offset-4">Xem tất cả bài viết</a></div>
      <div class="mt-5 grid sm:grid-cols-2 lg:grid-cols-3 gap-4">{''.join(the(x) for x in khac)}</div>
    </section>'''


FOOT = '''<footer class="bg-navy text-slate-300 text-sm py-8 px-4 text-center leading-relaxed">
    © 2026 Công ty TNHH Đầu tư Thương mại Đại Bách Lâm · MST 0111577716 · <a href="../" class="underline underline-offset-4 hover:text-white">daibachlam.com.vn</a> · Hotline <a href="tel:0866556514" class="underline underline-offset-4 hover:text-white">0866.556.514</a>
  </footer>'''


def trang(tieude, mota, url, anh, than, ld=''):
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(tieude)} | Đại Bách Lâm</title>
  <meta name="description" content="{e(mota)}" />
  <meta name="theme-color" content="#B4000C" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="article" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{e(tieude)}" />
  <meta property="og:description" content="{e(mota)}" />
  <meta property="og:image" content="{anh}" />
  <meta property="og:locale" content="vi_VN" />
  <link rel="icon" type="image/png" href="../assets/brand/dbl-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Saira:ital,wdth,wght@1,112.5,600..900&display=swap" rel="stylesheet" />
{ld}  <style>
{STYLE}
{NAV_CSS}
  </style>
  <link rel="stylesheet" href="../assets/css/bai-viet.css" />
</head>
<body class="bg-paper text-slate-800 antialiased">
  {header()}
{than}
  {FOOT}
  <script src="../assets/js/tu-ghep.js"></script>
</body>
</html>
'''


def khoi(x):
    if x.startswith('## '): return f'<h2>{e(x[3:])}</h2>'
    if x.startswith('> '): return f'<blockquote>{e(x[2:])}</blockquote>'
    if x.startswith('- '):
        def li(s):
            m = re.match(r'([^:“”]{2,30}|“[^”]+”[^:]{0,20}): (.*)', s)
            return f'<li><strong>{e(m[1])}:</strong> {e(m[2])}</li>' if m else f'<li>{e(s)}</li>'
        return '<ul>' + ''.join(li(s.strip()) for s in x[2:].split(' | ')) + '</ul>'
    return f'<p>{e(x)}</p>'


def doc(p): return open(os.path.join(GOC, p), encoding='utf-8').read()
def ghi(p, s): open(os.path.join(GOC, p), 'w', encoding='utf-8', newline='\n').write(s)


def thay(s, ten, moi):
    a, b = f'<!-- {ten} -->', f'<!-- /{ten} -->'
    assert s.count(a) == 1 and s.count(b) == 1, ten
    return s[:s.index(a) + len(a)] + '\n' + moi + '\n' + s[s.index(b):]


for b in BAI:
    if b.get('san'): continue
    url = WEB + f"tin-tuc/{b['slug']}.html"
    anh = WEB + os.path.normpath(os.path.join('tin-tuc', b['anh'])).replace('\\', '/')
    ld = '  <script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'Article', 'headline': b['tieude'], 'image': [anh], 'datePublished': b['ngay'],
        'author': {'@type': 'Organization', 'name': 'Đại Bách Lâm', 'url': WEB}, 'publisher': {'@type': 'Organization', 'name': 'Công ty TNHH Đầu tư Thương mại Đại Bách Lâm', 'logo': {'@type': 'ImageObject', 'url': WEB + 'assets/brand/dbl-logo.png'}}}, ensure_ascii=False) + '</script>\n'
    if b.get('video'):
        media = f'<div class="mx-auto max-w-[320px]"><video controls playsinline preload="none" poster="{b["poster"]}" width="720" height="1280" class="w-full h-auto rounded-2xl bg-navy"><source src="{b["video"]}" type="video/mp4" /></video><p class="mt-2 text-sm text-slate-600 text-center">Video 34 giây, giao diện và clip thật.</p></div>'
    else:
        media = f'<img src="{b["anh"]}" alt="Bản dùng thử {e(b["tenapp"])} trên website Đại Bách Lâm, dữ liệu mẫu" width="1200" height="675" class="w-full h-auto rounded-2xl border border-slate-200" />'
    than = f'''  <section class="bg-navy text-white">
    <div class="max-w-4xl mx-auto px-4 sm:px-6 pt-10 pb-10">
      <nav class="text-sm text-slate-300" aria-label="Đường dẫn"><a href="../" class="underline underline-offset-4 hover:text-white">Trang chủ</a> / <a href="./" class="underline underline-offset-4 hover:text-white">Tin tức</a> / {b['nhom']}</nav>
      <h1 class="mt-5 font-extrabold text-3xl sm:text-4xl">{e(b['tieude'])}</h1>
      <p class="mt-4 text-slate-300 text-sm">Đại Bách Lâm, {ngayvn(b['ngay'])}</p>
    </div>
  </section>
  <main class="max-w-4xl mx-auto px-4 sm:px-6 py-10">
    {media}
    <article class="prose-vn mt-8">
      {(chr(10) + '      ').join(khoi(x) for x in b['noidung'])}
    </article>
    <section class="mt-12 bg-brand text-white p-7 sm:p-9 rounded-2xl">
      <h2 class="display text-2xl">Tự tay dùng thử {e(b['tenapp'])}</h2>
      <p class="mt-2 text-white/90 leading-relaxed">Mở bản dùng thử ngay trên website, hoặc kể cho chúng tôi việc doanh nghiệp bạn đang mất thời gian nhất.</p>
      <div class="mt-5 flex flex-wrap gap-3"><a href="../#{b['app']}" class="bg-white text-brand font-bold px-6 py-3">Mở bản dùng thử</a><a href="../#hop-tac" class="border-2 border-white/60 hover:bg-white/10 font-bold px-6 py-3">Đặt lịch tư vấn</a></div>
    </section>
    {lienquan(b)}
  </main>'''
    ghi(f"tin-tuc/{b['slug']}.html", trang(b['tieude'], b['mota'], url, anh, than, ld))

ghi('tin-tuc/index.html', trang('Tất cả bài viết', 'Tin tức, giới thiệu ứng dụng và kinh nghiệm bán hàng đa kênh từ Đại Bách Lâm.', WEB + 'tin-tuc/', WEB + 'assets/brand/og-image.jpg',
    f'''  <section class="bg-navy text-white"><div class="max-w-6xl mx-auto px-4 sm:px-6 py-10"><h1 class="font-extrabold text-3xl sm:text-4xl">Tất cả bài viết</h1><p class="mt-3 text-slate-300">Thành tựu, ứng dụng tự phát triển và kinh nghiệm bán hàng đa kênh.</p></div></section>
  <main class="max-w-6xl mx-auto px-4 sm:px-6 py-10"><div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-5">{''.join(the(b) for b in [BAI[-1]] + BAI[:-1])}</div></main>'''))

san = next(b for b in BAI if b.get('san'))
p = f"tin-tuc/{san['slug']}.html"
s = doc(p)
s = thay(s, 'MENU', '  ' + header())
s = thay(s, 'BAI-KHAC', '    ' + lienquan(san))
s = re.sub(r'/\* MENU-CSS \*/.*?/\* /MENU-CSS \*/', lambda m: '/* MENU-CSS */\n' + NAV_CSS + '\n    /* /MENU-CSS */', s, flags=re.S)
ghi(p, s)

s = doc('index.html')
s = thay(s, 'TIN-MOI', f'''        <div class="mt-6 grid sm:grid-cols-2 lg:grid-cols-3 gap-4">{''.join(the(b, 'tin-tuc/') for b in BAI if not b.get('san'))}
          <a class="bai justify-center bg-brand !border-brand" style="background:#B4000C" href="tin-tuc/"><div><h3 class="display !text-2xl" style="color:#fff">Xem tất cả bài viết →</h3><p style="color:rgba(255,255,255,.88)">Thành tựu, ứng dụng và kinh nghiệm bán hàng đa kênh.</p></div></a></div>''')
s = re.sub(r'/\* MENU-CSS \*/.*?/\* /MENU-CSS \*/', lambda m: '/* MENU-CSS */\n' + NAV_CSS + '\n    /* /MENU-CSS */', s, flags=re.S)
ghi('index.html', s)

ghi('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{WEB}{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in [('', BAI[0]['ngay']), ('tin-tuc/', BAI[0]['ngay'])] + [(f"tin-tuc/{b['slug']}.html", b['ngay']) for b in BAI]) + '</urlset>\n')
print('Đã dựng', len(BAI), 'bài')
