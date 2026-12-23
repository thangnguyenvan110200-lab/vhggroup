{
  // Menu toàn màn hình
  const burger = document.querySelector('.burger'), menu = document.getElementById('menu');
  const toggle = open => {
    menu.hidden = !open;
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Đóng menu' : 'Mở menu');
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => toggle(menu.hidden));
  menu.addEventListener('click', ev => { if (ev.target.closest('a')) toggle(false); });
  addEventListener('keydown', ev => { if (ev.key === 'Escape' && !menu.hidden) { toggle(false); burger.focus(); } });

  // Băng ảnh trang chủ
  const track = document.querySelector('.track');
  if (track) {
    const dots = [...document.querySelectorAll('.dots button')], pause = document.querySelector('.pause');
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let playing = !still, hover = false;
    const now = () => Math.round(track.scrollLeft / track.clientWidth);
    const go = i => track.scrollTo({ left: ((i + dots.length) % dots.length) * track.clientWidth, behavior: still ? 'auto' : 'smooth' });
    const label = () => { pause.textContent = playing ? 'Tạm dừng' : 'Tự chạy'; };
    track.addEventListener('scroll', () => dots.forEach((d, i) => i === now() ? d.setAttribute('aria-current', 'true') : d.removeAttribute('aria-current')), { passive: true });
    dots.forEach((d, i) => d.addEventListener('click', () => { playing = false; label(); go(i); }));
    track.addEventListener('keydown', ev => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[ev.key];
      if (step) { ev.preventDefault(); playing = false; label(); go(now() + step); }
    });
    track.addEventListener('touchstart', () => { playing = false; label(); }, { passive: true });
    track.addEventListener('mouseenter', () => { hover = true; });
    track.addEventListener('mouseleave', () => { hover = false; });
    pause.addEventListener('click', () => { playing = !playing; label(); });
    label();
    setInterval(() => { if (playing && !hover && !document.hidden && menu.hidden) go(now() + 1); }, 7000);
  }
}
