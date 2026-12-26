// Add a Copy button to every code box.
for (const box of document.querySelectorAll('.body pre')) {
  const wrapper = document.createElement('div');
  const button = document.createElement('button');
  wrapper.className = 'code';
  button.type = 'button';
  button.className = 'copy';
  button.textContent = 'Copy';
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(box.textContent.trim());
      button.textContent = 'Copied';
    } catch {
      button.textContent = 'Select the text to copy';
    }
    setTimeout(() => { button.textContent = 'Copy'; }, 1600);
  });
  box.replaceWith(wrapper);
  wrapper.append(button, box);
}

// Show only the guides for one tool.
const chips = document.querySelector('.chips');
if (chips) {
  chips.hidden = false;
  chips.addEventListener('click', (event) => {
    const chosen = event.target.closest('button');
    if (!chosen) return;
    for (const chip of chips.children) chip.setAttribute('aria-pressed', chip === chosen);
    for (const row of document.querySelectorAll('.list li')) {
      row.hidden = chosen.dataset.tool !== '' && row.dataset.tool !== chosen.dataset.tool;
    }
  });
}
