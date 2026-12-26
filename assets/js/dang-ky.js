/* Biểu mẫu đăng ký ngắn trong các bài cho đại lý. Gửi về cùng Google Sheet với biểu mẫu ở trang chủ (FORM_ENDPOINT trong index.html). */
(() => {
  const f = document.getElementById('dang-ky-dai-ly');
  if (!f) return;
  const NOI = 'https://script.google.com/macros/s/AKfycbyJyI7-keiFHMhCb63OLJeYwCMPAComW5wuufkMoHx5Zw3hNP-5ykOJDiyY5Q0U9WQE/exec';
  const bao = f.querySelector('[role=status]'), nut = f.querySelector('button');
  const sdtOk = v => /^(\+?84|0)(3|5|7|8|9)\d{8}$/.test(v.replace(/[\s.\-]/g, ''));
  const noi = (t, loi) => { bao.textContent = t; bao.className = loi ? 'loi' : 'xong'; };
  f.addEventListener('submit', async ev => {
    ev.preventDefault();
    const v = n => f.elements[n].value.trim();
    const thieu = !v('ten') ? ['ten', 'Anh chị cho biết họ tên giúp chúng tôi.'] : !sdtOk(v('sdt')) ? ['sdt', 'Số điện thoại chưa đúng, anh chị kiểm tra lại.'] : !v('kv') ? ['kv', 'Anh chị cho biết tỉnh hoặc thành phố.'] : null;
    if (thieu) { noi(thieu[1], true); f.elements[thieu[0]].focus(); return; }
    nut.disabled = true; noi('Đang gửi...');
    try {
      const r = await fetch(NOI, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({
        name: v('ten'), phone: v('sdt'), region: v('kv'), company: '', need: `Mở đại lý: ${v('gd')} (từ bài: ${f.dataset.bai})`, website: v('website'), source: 'daibachlam.com.vn', time: new Date().toISOString() }) });
      if ((await r.json()).ok !== true) throw 0;
      f.reset(); noi('Đã nhận thông tin. Bộ phận kinh doanh sẽ gọi lại trong vòng 24 giờ làm việc.');
    } catch { noi('Gửi chưa thành công. Anh chị thử lại hoặc gọi 0866.556.514.', true); }
    nut.disabled = false;
  });
})();
