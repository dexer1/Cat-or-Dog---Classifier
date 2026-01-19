(() => {
  const drop = document.getElementById('dropzone');
  const input = document.getElementById('fileinput');
  const preview = document.getElementById('preview');

  if (!drop || !input) return;

  ['dragenter','dragover'].forEach(ev=>{
    drop.addEventListener(ev, e=>{e.preventDefault();drop.classList.add('drag');});
  });
  ['dragleave','drop'].forEach(ev=>{
    drop.addEventListener(ev, e=>{e.preventDefault();drop.classList.remove('drag');});
  });

  drop.addEventListener('drop', e=>{
    const f = e.dataTransfer.files && e.dataTransfer.files[0];
    if (f) { input.files = e.dataTransfer.files; showPreview(f); }
  });

  input.addEventListener('change', ()=>{
    const f = input.files && input.files[0];
    if (f) showPreview(f);
  });

  function showPreview(file){
    const reader = new FileReader();
    reader.onload = ()=>{
      preview.innerHTML = `<img src="${reader.result}" alt="preview">`;
    };
    reader.readAsDataURL(file);
  }
})();
