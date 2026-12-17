const add = document.getElementById('add');
const subtract = document.getElementById('subtract');
const undo = document.getElementById('undo');
const quantity = document.getElementById('quantity');
const units = document.getElementById('units');
const total = document.getElementById('total');
const changes = [];

function render(value) {
  quantity.value = String(value);
  units.value = String(value);
  total.value = '$' + value * 12;
  subtract.disabled = value === 1;
  add.disabled = value === 99;
  undo.disabled = !changes.length;
}

function adjust(delta) {
  const before = Number(quantity.value);
  changes.push(before);
  render(before + delta);
}

add.addEventListener('click', () => adjust(1));
subtract.addEventListener('click', () => adjust(-1));
undo.addEventListener('click', () => {
  if (changes.length) render(changes.pop());
});
