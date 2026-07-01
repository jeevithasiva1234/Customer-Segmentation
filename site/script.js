// Simple modal image viewer for gallery tiles
document.addEventListener('DOMContentLoaded', function(){
  const modal = document.getElementById('modal');
  const modalImage = modal.querySelector('.modal-image');
  const modalCaption = modal.querySelector('.modal-caption');
  const closeBtn = modal.querySelector('.modal-close');

  function openModal(src, caption){
    modalImage.src = src;
    modalImage.alt = caption || '';
    modalCaption.textContent = caption || '';
    modal.setAttribute('aria-hidden','false');
    document.body.style.overflow = 'hidden';
  }

  function closeModal(){
    modal.setAttribute('aria-hidden','true');
    modalImage.src = '';
    document.body.style.overflow = '';
  }

  document.querySelectorAll('.grid .tile img').forEach(img => {
    img.addEventListener('click', () => openModal(img.src, img.dataset.caption || img.alt));
  });

  closeBtn.addEventListener('click', closeModal);
  modal.addEventListener('click', (e)=>{ if(e.target===modal) closeModal(); });
  document.addEventListener('keydown', (e)=>{ if(e.key==='Escape') closeModal(); });
});

// Load business insights text into inline container and apply simple parsing
document.addEventListener('DOMContentLoaded', function(){
  const container = document.getElementById('inline-insights');
  if(!container) return;
  fetch('../reports/business_insights.txt')
    .then(resp => {
      if(!resp.ok) throw new Error('Network response was not ok');
      return resp.text();
    })
    .then(text => {
      // Simple formatting: keep paragraphs separated by blank lines
      container.textContent = text;
    })
    .catch(err => {
      container.textContent = 'Failed to load report: ' + err.message;
    });
});