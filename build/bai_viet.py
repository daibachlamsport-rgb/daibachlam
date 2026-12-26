"""Dựng các bài viết, trang danh sách bài, thẻ tin ở trang chủ và sitemap.
Nội dung bài nằm ở build/bai_noi_dung.py, thông tin bài (tiêu đề, ảnh, logo) ở danh sách BAI bên dưới.
Sửa xong chạy  python build/bai_viet.py  rồi  sh build/css.sh"""
import html, json, os, re, unicodedata
import bai_noi_dung as ND
import bai_mo_shop as MS

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
WEB = 'https://daibachlam.com.vn/'
MENU = [('trang-chu', 'Trang chủ'), ('giai-phap', 'Giải pháp'), ('cong-nghe-ai', 'Công nghệ AI'), ('ung-dung', 'Ứng dụng'),
        ('ve-chung-toi', 'Về chúng tôi'), ('he-sinh-thai', 'Hệ sinh thái'), ('tin-tuc', 'Tin tức'), ('tuyen-dung', 'Tuyển dụng')]

BAI = [
    dict(slug='thong-bao-nghi-tet-duong-lich-2027', ngay='2026-12-26', nhom='Thông báo', anh='assets/thong-bao-nghi-tet-duong-lich-2027.jpg',
         tieude='Thông báo lịch nghỉ Tết Dương lịch năm 2027',
         mota='Đại Bách Lâm nghỉ Thứ Sáu 01/01/2027 và làm việc trở lại từ Thứ Bảy 02/01/2027.', noidung=ND.NGHI_TET),
    dict(slug='mo-shop-the-thao-chinh-hang', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-cam-nang.jpg',
         tieude='Cẩm nang mở shop thể thao chính hãng: 10 việc nên làm theo thứ tự',
         mota='Từ chọn khách, tính vốn, thủ tục, đơn hàng đầu tiên tới giữ shop có lãi, kèm bảng tự kiểm trước ngày khai trương.', noidung=MS.CAM_NANG),
    dict(slug='dong-hanh-cung-dai-ly-dai-bach-lam', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-dong-hanh.jpg',
         tieude='Mở shop cùng Đại Bách Lâm: nguồn hàng, kinh nghiệm bán lẻ và AI trong 90 ngày đầu',
         mota='Mô hình của chúng tôi, lộ trình đồng hành từng tuần và ba hình thức hợp tác dành cho đại lý.', noidung=MS.DONG_HANH),
    dict(slug='shop-the-thao-ung-dung-ai', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-ai.jpg',
         tieude='Shop thể thao nhỏ dùng AI được việc gì? Kinh nghiệm từ Đại Bách Lâm',
         mota='Việc nào giao cho AI, việc nào chủ shop giữ, bốn công cụ chúng tôi tự phát triển và lộ trình ba tháng.', noidung=MS.SHOP_AI),
    dict(slug='von-mo-shop-giay-the-thao', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-von.jpg',
         tieude='Mở shop giày thể thao cần bao nhiêu vốn? Cách tính theo năm khoản',
         mota='Công thức, ví dụ minh hoạ, điểm hoà vốn và những khoản người mới hay quên.', noidung=MS.VON),
    dict(slug='chon-thuong-hieu-the-thao-de-ban', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-thuong-hieu.jpg',
         tieude='Bán adidas, Nike, ASICS hay Li-Ning? Chọn thương hiệu theo khách của shop',
         mota='Bảng gợi ý thương hiệu theo từng nhóm khách và ba cách phối danh mục cho shop mới.', noidung=MS.THUONG_HIEU),
    dict(slug='don-hang-giay-dau-tien-chia-size', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-size.jpg',
         tieude='Đơn hàng giày đầu tiên: chọn mấy mẫu, chia size thế nào',
         mota='Bảng chia size gợi ý, năm bước lên đơn và những điều cần ghi lại trong bốn tuần đầu.', noidung=MS.CHIA_SIZE),
    dict(slug='ban-giay-the-thao-tiktok-shop-shopee', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-online.jpg',
         tieude='Bán giày hàng hiệu trên TikTok Shop, Shopee: chuẩn bị gì trước khi đăng',
         mota='Giấy tờ, chọn sàn, trang sản phẩm và kế hoạch bảy ngày đầu tiên.', noidung=MS.ONLINE),
    dict(slug='thu-tuc-thue-mo-shop-the-thao', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-thu-tuc.jpg',
         tieude='Thủ tục và thuế khi mở shop thể thao năm 2026: những điều cần biết',
         mota='Hộ kinh doanh hay công ty, ngưỡng doanh thu 1 tỷ đồng, hoá đơn đầu vào và thứ tự làm thủ tục.', noidung=MS.THU_TUC),
    dict(slug='tinh-gia-ban-lai-that-shop-giay', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-gia.jpg',
         tieude='Nhập 100 bán 140, lãi bao nhiêu? Cách tính lãi thật cho shop giày',
         mota='So sánh cửa hàng với sàn, phép tính trước khi giảm giá và bảng tính tối thiểu mỗi shop nên có.', noidung=MS.GIA_BAN),
    dict(slug='ton-kho-giay-the-thao-cach-xu-ly', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-ton-kho.jpg',
         tieude='Tồn kho giày thể thao: phát hiện sớm, xử lý theo số ngày',
         mota='Năm nguyên nhân thường gặp, bảng xử lý theo mốc 30, 60, 90 ngày và 30 phút soát kho mỗi tuần.', noidung=MS.TON_KHO),
    dict(slug='them-hang-the-thao-vao-cua-hang-san-co', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-them-hang.jpg',
         tieude='Đang có cửa hàng, sân cầu lông hay kênh TikTok? Cách thêm hàng thể thao chính hãng',
         mota='Nên thử nhóm hàng nào, kế hoạch 60 ngày và các hình thức liên kết.', noidung=MS.THEM_HANG),
    dict(slug='sai-lam-khi-mo-shop-the-thao', ngay='2026-12-26', nhom='Mở shop', anh='assets/ms-sai-lam.jpg',
         tieude='8 sai lầm khi mới mở shop thể thao hàng hiệu và cách tránh',
         mota='Sai lầm trước khi mở, khi bắt đầu bán và khi đã có khách, kèm cách sửa từng bước.', noidung=MS.SAI_LAM),
    dict(slug='toi-uu-quang-cao-tiktok-shop-bang-ai', ngay='2026-12-26', nhom='Công nghệ AI', anh='assets/bia-quang-cao-ai.jpg',
         tieude='Tối ưu quảng cáo TikTok Shop bằng AI: tiết kiệm hàng trăm triệu đồng mỗi năm',
         mota='Số liệu thật từ gian hàng Li-Ning Đông Anh sau 49 ngày: doanh thu từ quảng cáo tăng 18%, chi phí mỗi ngày giảm 7%, chi phí mỗi đơn giảm 20%.', noidung=ND.QUANG_CAO_AI),
    dict(slug='dao-tao-cang-vot-li-ning-trung-quoc-2026', ngay='2026-12-26', nhom='Doanh nghiệp', anh='assets/bia-hamon.jpg',
         tieude='Sang Trung Quốc học căng vợt tại trung tâm R&D Li-Ning',
         mota='Sáu ngày học kỹ thuật căng vợt, kiến thức sản phẩm và thi thực hành cùng các đại lý Li-Ning Việt Nam, tháng 11/2026.', noidung=ND.CANG_VOT),
    dict(slug='nhap-si-the-thao-chinh-hang', ngay='2026-12-26', nhom='Nhập sỉ', anh='assets/bia-nhap-si.jpg',
         tieude='Nhập sỉ đồ thể thao chính hãng: 7 ưu điểm khi hợp tác với Đại Bách Lâm',
         mota='Nguồn hàng Li-Ning, adidas, Nike, ASICS và nhiều thương hiệu khác, đủ hoá đơn, chiết khấu theo sản lượng, hỗ trợ bán đa kênh.', noidung=ND.NHAP_SI),
    dict(slug='doi-tac-nhap-si-vua-hang-hieu-vanauthentic', ngay='2026-12-26', nhom='Nhập sỉ', anh='assets/bia-doi-tac.jpg',
         tieude='Ai đang nhập hàng từ Đại Bách Lâm: Vua Hàng Hiệu, VanAuthentic và các đối tác',
         mota='Ba mô hình bán lẻ đang hợp tác, nhu cầu của từng mô hình và cách bắt đầu phù hợp với anh chị.', noidung=ND.DOI_TAC_SI),
    dict(slug='kinh-doanh-ai-quan-ly-doanh-nghiep', ngay='2026-12-26', nhom='Ứng dụng', app='kinh-doanh-ai', tenapp='Kinh doanh AI',
         anh='../assets/ung-dung/bia-kinh-doanh.jpg',
         tieude='Kinh doanh AI: quản lý cả doanh nghiệp trên một ứng dụng',
         mota='Doanh số, dòng tiền, kho, khuyến mại, khiếu nại và kế toán về một nơi. AI phân tích, cảnh báo và chuẩn bị việc, giám đốc duyệt trên điện thoại.',
         logo='../assets/ung-dung/logo-bao-cao.svg', trangthai='Đang sử dụng', noidung=ND.KINH_DOANH),
    dict(slug='nhap-si-cau-long-li-ning', ngay='2026-12-26', nhom='Nhập sỉ', anh='assets/bia-cau-long.jpg',
         tieude='Nhập sỉ cầu lông Li-Ning chính hãng: nên bắt đầu với nhóm hàng nào',
         mota='Vai trò của vợt, giày, quần áo, phụ kiện và cách lên đơn đầu tiên ít rủi ro tồn kho.', noidung=ND.SI_CAU_LONG),
    dict(slug='chon-nguon-hang-the-thao-chinh-hang', ngay='2026-12-26', nhom='Nhập sỉ', anh='assets/bia-chon-nguon.jpg',
         tieude='Chọn nguồn hàng thể thao chính hãng: 8 câu cần hỏi trước khi nhập',
         mota='Tám câu hỏi, các dấu hiệu nên dừng lại và câu trả lời của Đại Bách Lâm.', noidung=ND.CHON_NGUON),
    dict(slug='dinh-huong-phat-trien-2027', ngay='2026-12-26', nhom='Doanh nghiệp', anh='assets/bia-2027.jpg',
         tieude='Định hướng 2027 của Đại Bách Lâm: đi sâu vào những việc đang làm tốt',
         mota='Bốn trọng tâm năm 2027: đồng hành với đại lý, phục vụ doanh nghiệp, ứng dụng AI vào việc thật và phát triển con người.', noidung=ND.DINH_HUONG_2027),
    dict(slug='dong-phuc-qua-tang-the-thao-doanh-nghiep', ngay='2026-12-26', nhom='Doanh nghiệp', anh='assets/bia-dong-phuc.jpg',
         tieude='Đồng phục và quà tặng thể thao cho doanh nghiệp: chọn thế nào, đặt ra sao',
         mota='Ba nhu cầu thường gặp, quy trình năm bước và mẹo chốt size cho phòng nhân sự, mua sắm.', noidung=ND.DONG_PHUC),
    dict(slug='c-cut-dung-video-tren-dien-thoai', ngay='2026-12-26', nhom='Ứng dụng', app='c-cut', tenapp='C-Cut',
         anh='../assets/ung-dung/bia-c-cut-2.jpg',
         tieude='C-Cut: đưa việc dựng video về tay người hiểu sản phẩm nhất',
         mota='Cắt đoạn thừa, chèn cảnh phụ, làm phụ đề và ảnh bìa ngay trên điện thoại với công cụ do Đại Bách Lâm phát triển.',
         video='../assets/ung-dung/c-cut-34s.mp4', poster='../assets/ung-dung/c-cut-poster.jpg',
         logo='../assets/ung-dung/logo-c-cut.png', trangthai='Đang sử dụng', noidung=ND.C_CUT),
    dict(slug='robot-ghim-live', ngay='2026-12-26', nhom='Ứng dụng', app='robot-ghim-live', tenapp='Robot ghim LIVE',
         anh='../assets/ung-dung/bia-robot-2.jpg',
         tieude='Robot ghim LIVE: hiểu câu hỏi của khách, ghim đúng sản phẩm',
         mota='Cách robot đọc bình luận, nghe giọng người dẫn và gợi ý mẫu thay thế trong phiên LIVE TikTok, kèm giao diện thật và những giới hạn cần biết.',
         logo='../assets/ung-dung/logo-robot.png', trangthai='Đang thử nghiệm', noidung=ND.ROBOT),
    dict(slug='quan-ly-live-tiktok-shop', ngay='2026-12-26', nhom='Ứng dụng', app='quan-ly-live', tenapp='Quản lý LIVE',
         anh='../assets/ung-dung/bia-live-2.jpg',
         tieude='Quản lý LIVE nhiều kênh: từ lịch ca đến doanh số thực tế',
         mota='Phát hiện lỗi ngay khi xếp lịch, đo kết quả sau huỷ và hoàn, phân quyền rõ cho từng vai trò.',
         logo='../assets/ung-dung/logo-live.svg', trangthai='Đang sử dụng', noidung=ND.LIVE),
    dict(slug='tro-ly-ai-theo-phong-ban', ngay='2026-12-26', nhom='Ứng dụng', app='tro-ly-ai', tenapp='Trợ lý AI theo phòng ban',
         anh='../assets/ung-dung/bia-ai-2.jpg',
         tieude='Trợ lý AI theo phòng ban: việc nào giao cho AI, việc nào con người giữ',
         mota='Ranh giới quyền hạn, bốn bài học và lộ trình triển khai từ kinh nghiệm thực tế tại Đại Bách Lâm.',
         logo='../assets/ung-dung/logo-ai.svg', trangthai='Đang sử dụng', noidung=ND.AI),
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
    h3 { text-wrap: balance; } p, li { text-wrap: pretty; }
    .prose-vn h2 { scroll-margin-top: 8rem; } .prose-vn h3 { margin-top: 1.6rem; font-weight: 700; font-size: 1.12rem; color: #170A0C; } .prose-vn h3 + p { margin-top: .4rem; }
    .prose-vn > p:first-child { margin-top: 0; font-size: 1.18rem; line-height: 1.8; color: #170A0C; }
    .nhanh { margin-top: 1.8rem; border-top: 3px solid #B4000C; background: #fff; } .nhanh div { display: grid; gap: .1rem 1.5rem; padding: .8rem 1.1rem; border-bottom: 1px solid #E6DDDE; } .nhanh dt { font-weight: 700; color: #B4000C; } .nhanh dd { color: #3F3336; line-height: 1.6; } @media (min-width: 640px) { .nhanh div { grid-template-columns: 9rem 1fr; } }
    .prose-vn .mucluc { margin-top: 1.6rem; padding: 1.1rem 1.2rem; background: #F4EEEE; } .mucluc ol { margin-top: .5rem; padding-left: 1.3rem; list-style: decimal; } @media (min-width: 640px) { .mucluc ol { columns: 2; column-gap: 2.5rem; } } .prose-vn .mucluc li { margin: 0; padding: .3rem 0; break-inside: avoid; line-height: 1.5; } .mucluc a:hover { color: #B4000C; text-decoration: underline; }
    .prose-vn figure { margin-top: 1.6rem; } .prose-vn figure img { width: 100%; height: auto; border-radius: 8px; border: 1px solid #E6DDDE; } figcaption { margin-top: .6rem; font-size: .9rem; line-height: 1.55; color: #6A595C; }
    .bang { margin-top: 1.4rem; overflow-x: auto; background: #fff; border: 1px solid #E6DDDE; border-radius: 8px; } .bang table { width: 100%; border-collapse: collapse; font-size: .97rem; line-height: 1.55; } .bang th, .bang td { padding: .75rem 1rem; text-align: left; vertical-align: top; border-bottom: 1px solid #EFE8E8; } .bang thead th { background: #170A0C; color: #fff; font-weight: 700; } .bang tbody th { font-weight: 600; color: #170A0C; width: 34%; } .bang tbody tr:last-child > * { border-bottom: 0; } .bang td { color: #3F3336; }
    @media (max-width: 639px) { .bang th, .bang td { padding: .65rem .75rem; } .rong thead { display: none; } .rong tr { display: block; padding: .8rem 1rem; border-bottom: 1px solid #E6DDDE; } .bang .rong tr > * { display: block; width: auto; padding: 0; border: 0; } .rong td { margin-top: .4rem; } .rong td::before { content: attr(data-cot) ': '; color: #B4000C; font-weight: 600; } }
    .buoc { margin-top: 1.4rem; counter-reset: b; max-width: 70ch; } .prose-vn .buoc li { counter-increment: b; position: relative; margin: 0; padding: 0 0 1.3rem 3.4rem; } .buoc li::before { content: counter(b); position: absolute; left: 0; top: 0; width: 2.2rem; height: 2.2rem; display: grid; place-items: center; background: #B4000C; color: #fff; font: italic 800 1.1rem 'Saira', sans-serif; } .buoc li:not(:last-child)::after { content: ''; position: absolute; left: 1.05rem; top: 2.5rem; bottom: .3rem; width: 2px; background: #E6DDDE; } .buoc strong { display: block; padding-top: .3rem; font-size: 1.08rem; color: #170A0C; } .prose-vn .buoc p { margin-top: .3rem; line-height: 1.75; }
    .anhs { margin-top: 1.4rem; display: grid; grid-auto-flow: column; grid-auto-columns: minmax(170px, 1fr); gap: 1rem; overflow-x: auto; padding-bottom: .5rem; } .prose-vn .anhs figure { margin: 0; }
    .hoidap { margin-top: 1rem; border-top: 1px solid #E6DDDE; } .hoidap details { border-bottom: 1px solid #E6DDDE; } .hoidap summary { padding: 1rem 0; font-weight: 700; color: #170A0C; cursor: pointer; } .hoidap summary:hover { color: #B4000C; } .prose-vn .hoidap p { margin: 0 0 1.1rem; }
    .prose-vn .lk { display: flex; flex-wrap: wrap; gap: .6rem; max-width: none; } .lk a { padding: .5rem .9rem; background: #fff; border: 1px solid #E6DDDE; border-left: 4px solid #B4000C; font-weight: 600; font-size: .97rem; line-height: 1.5; color: #170A0C; } .lk a:hover { color: #B4000C; border-color: #B4000C; }
    .dk { margin-top: 1.4rem; display: grid; gap: .9rem; } @media (min-width: 640px) { .dk { grid-template-columns: 1fr 1fr; } } .dk label { font-weight: 600; font-size: .95rem; } .dk input, .dk select { display: block; width: 100%; margin-top: .35rem; padding: .75rem .9rem; background: #fff; color: #170A0C; border: 0; border-radius: 6px; font: 400 1rem 'Be Vietnam Pro', sans-serif; } .dk .bay { position: absolute; left: -9999px; } .dk > div { grid-column: 1 / -1; display: flex; flex-wrap: wrap; align-items: center; gap: .8rem; } .dk button { background: #170A0C; color: #fff; font-weight: 700; padding: .85rem 1.6rem; } .dk button:hover { background: #3B2A2D; } .dk button:disabled { opacity: .6; } .dk [role=status] { grid-column: 1 / -1; font-weight: 600; } .dk [role=status]:not(:empty) { padding: .7rem .9rem; background: #fff; color: #170A0C; border-left: 5px solid #F0BC3F; }
    .nhom { scroll-margin-top: 7.5rem; } .nhom + .nhom { margin-top: 3.2rem; } .chuyen { display: flex; flex-wrap: wrap; gap: .6rem; margin-top: 1.4rem; } .chuyen a { padding: .5rem 1rem; border: 1px solid rgba(255,255,255,.4); font-weight: 600; font-size: .95rem; } .chuyen a:hover { background: #B4000C; border-color: #B4000C; }
    .logo-app { width: 72px; height: 72px; border-radius: 22%; }'''

NAV_CSS = '''    /* menu bài viết */
    .mn { display: flex; overflow-x: auto; scrollbar-width: none; } .mn::-webkit-scrollbar { display: none; }
    .mn a { flex: none; padding: .75rem .85rem; font-size: .9rem; font-weight: 600; color: #3B2A2D; white-space: nowrap; } .mn a:hover { color: #B4000C; } .mn a[aria-current] { color: #B4000C; box-shadow: inset 0 -3px #B4000C; }
    .bai { display: flex; flex-direction: column; background: #fff; border: 1px solid #E6DDDE; border-radius: 8px; overflow: hidden; transition: border-color .2s; } .bai:hover { border-color: #B4000C; }
    .bai img { width: 100%; aspect-ratio: 16/9; object-fit: cover; } .bai > div { padding: 1.1rem 1.2rem 1.3rem; } .bai .lg { display: inline-block; width: 36px; height: 36px; aspect-ratio: 1; border-radius: 22%; margin-right: .6rem; vertical-align: middle; } .bai small { color: #B4000C; font-weight: 700; font-size: .82rem; } .bai h3 { margin-top: .3rem; font-weight: 700; font-size: 1.08rem; line-height: 1.45; color: #170A0C; } .bai:hover h3 { color: #B4000C; } .bai p { margin-top: .5rem; font-size: .93rem; line-height: 1.6; color: #5B4B4E; }'''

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
    duong = lambda p: os.path.normpath(os.path.join('tin-tuc', p)).replace('\\', '/') if goc_tin == 'tin-tuc/' else p
    anh = duong(b['anh'])
    lg = f'<img class="lg" src="{duong(b["logo"])}" alt="" width="36" height="36" loading="lazy" />' if b.get('logo') else ''
    return f'''<a class="bai" href="{goc_tin}{b['slug']}.html"><img src="{anh}" alt="" width="1200" height="675" loading="lazy" /><div>{lg}<small>{b.get('tenapp') or b['nhom']}</small><h3>{e(b['tieude'])}</h3><p>{e(b['mota'])}</p></div></a>'''


def lienquan(b):
    vong = BAI[BAI.index(b) + 1:] + BAI[:BAI.index(b)]
    khac = sorted((x for x in vong if x['nhom'] != 'Thông báo'), key=lambda x: x['nhom'] != b['nhom'])[:3]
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


def neo(t):
    t = unicodedata.normalize('NFD', t.lower().replace('đ', 'd'))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in t if not unicodedata.combining(c))).strip('-')


def khoi(x):
    if isinstance(x, tuple): return KHOI[x[0]](*x[1:])
    if x.startswith('### '): return f'<h3>{e(x[4:])}</h3>'
    if x.startswith('## '): return f'<h2 id="{neo(x[3:])}">{e(x[3:])}</h2>'
    if x.startswith('> '): return f'<blockquote>{e(x[2:])}</blockquote>'
    if x.startswith('- '):
        def li(s):
            m = re.match(r'([^:“”.]{2,34}): (.*)', s)
            return f'<li><strong>{e(m[1])}:</strong> {e(m[2])}</li>' if m else f'<li>{e(s)}</li>'
        return '<ul>' + ''.join(li(s.strip()) for s in x[2:].split(' | ')) + '</ul>'
    return f'<p>{e(x)}</p>'


def bang(cot, dong):
    rong = ' class="rong"' if len(cot) > 2 and max(len(o) for d in dong for o in d[1:]) > 24 else ''
    return (f'<div class="bang" tabindex="0" role="region" aria-label="Bảng {e(cot[0])}"><table{rong}><thead><tr>' + ''.join(f'<th scope="col">{e(c)}</th>' for c in cot) + '</tr></thead><tbody>'
            + ''.join('<tr>' + f'<th scope="row">{e(d[0])}</th>' + ''.join(f'<td data-cot="{e(c)}">{e(o)}</td>' for c, o in zip(cot[1:], d[1:])) + '</tr>' for d in dong) + '</tbody></table></div>')


NGOAI = ' target="_blank" rel="noopener"'
KHOI = {
    'nhanh': lambda ds: '<dl class="nhanh">' + ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in ds) + '</dl>',
    'hinh': lambda f, w, h, alt, chu: f'<figure><a href="{ND.U}{f}" aria-label="Mở ảnh lớn"><img src="{ND.U}{f}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" /></a><figcaption>{e(chu)}</figcaption></figure>',
    'bang': bang,
    'buoc': lambda ds: '<ol class="buoc">' + ''.join(f'<li><strong>{e(a)}</strong><p>{e(b)}</p></li>' for a, b in ds) + '</ol>',
    'anhs': lambda ds: '<div class="anhs" tabindex="0" role="region" aria-label="Ảnh giao diện, vuốt ngang để xem">' + ''.join(f'<figure><img src="{ND.U}{f}" alt="{e(c)}" width="520" height="1126" loading="lazy" /><figcaption>{e(c)}</figcaption></figure>' for f, c in ds) + '</div>',
    'link': lambda ds: '<p class="lk">' + ''.join(f'<a href="{e(u)}"{NGOAI if u.startswith("http") else ""}>{e(c)}</a>' for c, u in ds) + '</p>',
    'hoidap': lambda ds: '<h2 id="cau-hoi-thuong-gap">Câu hỏi thường gặp</h2><div class="hoidap">' + ''.join(f'<details><summary>{e(h)}</summary><p>{e(d)}</p></details>' for h, d in ds) + '</div>',
}


def mucluc(nd):
    m = [x[3:] for x in nd if isinstance(x, str) and x.startswith('## ')] + ['Câu hỏi thường gặp'] * any(x[0] == 'hoidap' for x in nd if isinstance(x, tuple))
    if not m: return ''
    return '<nav class="mucluc" aria-label="Nội dung bài"><b>Nội dung bài</b><ol>' + ''.join(f'<li><a href="#{neo(t)}">{e(t)}</a></li>' for t in m) + '</ol></nav>'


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
    hoi = [q for x in b['noidung'] if isinstance(x, tuple) and x[0] == 'hoidap' for q in x[1]]
    if hoi: ld += '  <script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': h, 'acceptedAnswer': {'@type': 'Answer', 'text': d}} for h, d in hoi]}, ensure_ascii=False) + '</script>\n'
    if b.get('video'):
        media = f'<div class="mx-auto max-w-[320px]"><video controls playsinline preload="none" poster="{b["poster"]}" width="720" height="1280" class="w-full h-auto rounded-2xl bg-navy"><source src="{b["video"]}" type="video/mp4" /></video><p class="mt-2 text-sm text-slate-600 text-center">Video 34 giây, giao diện và clip thật.</p></div>'
    else:
        media = f'<img src="{b["anh"]}" alt="{e(b.get("tenapp") or b["tieude"])}" width="1200" height="675" class="w-full h-auto rounded-2xl border border-slate-200" />'
    dau = f'''<div class="mt-7 flex items-center gap-4"><img src="{b['logo']}" alt="Logo {e(b['tenapp'])}" width="72" height="72" class="logo-app" /><div><p class="font-bold text-lg">{e(b['tenapp'])}</p><p class="text-sm" style="color:#F0BC3F">{b['trangthai']}</p></div></div>''' if b.get('app') else ''
    keu = f'''<section class="mt-12 bg-brand text-white p-7 sm:p-9 rounded-2xl">
      <h2 class="display text-2xl">Tự tay dùng thử {e(b['tenapp'])}</h2>
      <p class="mt-2 text-white/90 leading-relaxed">Mở bản dùng thử ngay trên website, hoặc kể cho chúng tôi việc doanh nghiệp bạn đang mất thời gian nhất.</p>
      <div class="mt-5 flex flex-wrap gap-3"><a href="../#{b['app']}" class="bg-white text-brand font-bold px-6 py-3">Mở bản dùng thử</a><a href="../#hop-tac" class="border-2 border-white/60 hover:bg-white/10 font-bold px-6 py-3">Đặt lịch tư vấn</a></div>
    </section>''' if b.get('app') else '''<section class="mt-12 bg-brand text-white p-7 sm:p-9 rounded-2xl">
      <h2 class="display text-2xl">Trao đổi với Đại Bách Lâm</h2>
      <p class="mt-2 text-white/90 leading-relaxed">Để lại thông tin, bộ phận kinh doanh sẽ liên hệ lại trong vòng 24 giờ làm việc.</p>
      <div class="mt-5 flex flex-wrap gap-3"><a href="../#hop-tac" class="bg-white text-brand font-bold px-6 py-3">Gửi thông tin hợp tác</a><a href="tel:0866556514" class="border-2 border-white/60 hover:bg-white/10 font-bold px-6 py-3">Gọi 0866.556.514</a></div>
    </section>'''
    if b['nhom'] in ('Mở shop', 'Nhập sỉ'):
        keu = f'''<section id="dang-ky" class="mt-12 bg-brand text-white p-6 sm:p-9 rounded-2xl relative overflow-hidden" style="scroll-margin-top:8rem">
      <h2 class="display text-2xl">Kể cho chúng tôi về shop của anh chị</h2>
      <p class="mt-2 text-white/90 leading-relaxed">Bộ phận kinh doanh gọi lại trong vòng 24 giờ làm việc để tư vấn nguồn hàng, danh mục và cách bắt đầu. Để lại thông tin không có nghĩa là phải nhập hàng.</p>
      <form class="dk" id="dang-ky-dai-ly" data-bai="{e(b['tieude'])}" novalidate>
        <label>Họ và tên<input name="ten" autocomplete="name" required /></label>
        <label>Số điện thoại<input name="sdt" type="tel" inputmode="tel" autocomplete="tel" required /></label>
        <label>Tỉnh, thành phố<input name="kv" autocomplete="address-level1" required /></label>
        <label>Anh chị đang ở giai đoạn nào?<select name="gd"><option>Đang tìm hiểu để mở shop</option><option>Sắp mở, cần nguồn hàng</option><option>Đã có cửa hàng, muốn thêm hàng</option><option>Đang bán online</option><option>Muốn liên kết, hợp tác khác</option></select></label>
        <label class="bay" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off" /></label>
        <div><button type="submit">Nhận tư vấn mở shop</button><a href="tel:0866556514" class="font-bold underline underline-offset-4">Hoặc gọi 0866.556.514</a></div>
        <p role="status"></p>
        <p class="text-sm text-white/85" style="grid-column:1/-1">Thông tin chỉ dùng để liên hệ tư vấn hợp tác.</p>
      </form>
    </section>
    <script src="../assets/js/dang-ky.js" defer></script>'''
    than = f'''  <section class="bg-navy text-white">
    <div class="max-w-4xl mx-auto px-4 sm:px-6 pt-10 pb-10">
      <nav class="text-sm text-slate-300" aria-label="Đường dẫn"><a href="../" class="underline underline-offset-4 hover:text-white">Trang chủ</a> / <a href="./" class="underline underline-offset-4 hover:text-white">Tin tức</a> / {b['nhom']}</nav>
      {dau}
      <h1 class="mt-6 font-extrabold text-3xl sm:text-4xl">{e(b['tieude'])}</h1>
      <p class="mt-4 text-slate-300 leading-relaxed" style="max-width:62ch">{e(b['mota'])}</p>
      <p class="mt-4 text-slate-300 text-sm">Đại Bách Lâm, {ngayvn(b['ngay'])}</p>
    </div>
  </section>
  <main class="max-w-4xl mx-auto px-4 sm:px-6 py-10">
    {media}
    <article class="prose-vn mt-8">
      {(chr(10) + '      ').join([khoi(x) for x in b['noidung'][:2]] + [mucluc(b['noidung'])] + [khoi(x) for x in b['noidung'][2:]])}
    </article>
    {keu}
    {lienquan(b)}
  </main>'''
    ghi(f"tin-tuc/{b['slug']}.html", trang(b['tieude'], b['mota'], url, anh, than, ld))

# Đường dẫn bài cũ, chuyển sang bài mới
for cu, moi in [('ton-kho-lech-giua-cac-kenh', 'kinh-doanh-ai-quan-ly-doanh-nghiep.html#kho-ton-dung-tung-size-dong-bo-moi-kenh')]:
    ghi(f'tin-tuc/{cu}.html', f'<!DOCTYPE html>\n<html lang="vi"><head><meta charset="UTF-8" /><title>Đã chuyển bài viết | Đại Bách Lâm</title><meta name="robots" content="noindex" /><link rel="canonical" href="{WEB}tin-tuc/{moi.split("#")[0]}" /><meta http-equiv="refresh" content="0; url={moi}" /></head><body><p>Bài viết đã chuyển sang <a href="{moi}">bài giới thiệu Kinh doanh AI</a>.</p></body></html>\n')

CHUYEN = [('mo-shop', 'Mở shop, làm đại lý', 'Cho người sắp mở shop và người muốn bán thêm hàng thể thao chính hãng.', ['Mở shop']),
          ('nhap-si', 'Nhập sỉ', 'Chọn nguồn hàng, chọn danh mục và các đối tác đang hợp tác.', ['Nhập sỉ']),
          ('cong-nghe', 'Công nghệ và AI', 'Những công cụ Đại Bách Lâm tự phát triển và đang dùng.', ['Công nghệ AI', 'Ứng dụng']),
          ('cong-ty', 'Tin công ty', 'Thông báo, thành tựu và hoạt động của Đại Bách Lâm.', ['Thông báo', 'Thành tựu', 'Doanh nghiệp'])]
assert not {b['nhom'] for b in BAI} - {n for c in CHUYEN for n in c[3]}
ghi('tin-tuc/index.html', trang('Tất cả bài viết', 'Cẩm nang mở shop thể thao, nhập sỉ hàng chính hãng, ứng dụng AI và tin tức từ Đại Bách Lâm.', WEB + 'tin-tuc/', WEB + 'assets/brand/og-image.jpg',
    f'''  <section class="bg-navy text-white"><div class="max-w-6xl mx-auto px-4 sm:px-6 py-10"><h1 class="font-extrabold text-3xl sm:text-4xl">Tất cả bài viết</h1><nav class="chuyen" aria-label="Chuyên mục">{''.join(f'<a href="#{i}">{t}</a>' for i, t, _, _ in CHUYEN)}</nav></div></section>
  <main class="max-w-6xl mx-auto px-4 sm:px-6 py-10">''' + ''.join(f'''<section id="{i}" class="nhom"><h2 class="display text-2xl sm:text-3xl text-navy">{t}</h2><p class="mt-1.5 text-slate-600">{m}</p><div class="mt-5 grid sm:grid-cols-2 lg:grid-cols-3 gap-5">{''.join(the(b) for b in BAI if b['nhom'] in ns)}</div></section>''' for i, t, m, ns in CHUYEN) + '</main>'))

san = next(b for b in BAI if b.get('san'))
p = f"tin-tuc/{san['slug']}.html"
s = doc(p)
s = thay(s, 'MENU', '  ' + header())
s = thay(s, 'BAI-KHAC', '    ' + lienquan(san))
s = re.sub(r'/\* MENU-CSS \*/.*?/\* /MENU-CSS \*/', lambda m: '/* MENU-CSS */\n' + NAV_CSS + '\n    /* /MENU-CSS */', s, flags=re.S)
ghi(p, s)

NOI_BAT = [next(b for b in BAI if b['slug'] == x) for x in (
    'mo-shop-the-thao-chinh-hang', 'dong-hanh-cung-dai-ly-dai-bach-lam', 'shop-the-thao-ung-dung-ai', 'nhap-si-the-thao-chinh-hang', 'toi-uu-quang-cao-tiktok-shop-bang-ai',
    'doi-tac-nhap-si-vua-hang-hieu-vanauthentic', 'dao-tao-cang-vot-li-ning-trung-quoc-2026', 'thong-bao-nghi-tet-duong-lich-2027')]
s = doc('index.html')
s = thay(s, 'TIN-MOI', f'''        <div class="mt-6 grid sm:grid-cols-2 lg:grid-cols-3 gap-4">{''.join(the(b, 'tin-tuc/') for b in NOI_BAT)}
          <a class="bai justify-center bg-brand !border-brand" style="background:#B4000C" href="tin-tuc/"><div><h3 class="display !text-2xl" style="color:#fff">Xem tất cả bài viết →</h3><p style="color:rgba(255,255,255,.88)">Thành tựu, ứng dụng và kinh nghiệm bán hàng đa kênh.</p></div></a></div>''')
s = re.sub(r'/\* MENU-CSS \*/.*?/\* /MENU-CSS \*/', lambda m: '/* MENU-CSS */\n' + NAV_CSS + '\n    /* /MENU-CSS */', s, flags=re.S)
ghi('index.html', s)

ghi('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{WEB}{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in [('', BAI[0]['ngay']), ('tin-tuc/', BAI[0]['ngay'])] + [(f"tin-tuc/{b['slug']}.html", b['ngay']) for b in BAI]) + '</urlset>\n')
print('Đã dựng', len(BAI), 'bài')
