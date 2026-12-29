const form = document.querySelector('form')!
const color = document.querySelector<HTMLInputElement>('#color')!
const swatches = document.querySelectorAll<HTMLButtonElement>('.colors button')
const connection = document.querySelector('[role=status] span')!
const retry = document.querySelector<HTMLButtonElement>('#retry')!

function preview() {
  form.style.setProperty('--led', color.value)
  document.querySelector('output')!.value = color.value
  for (const button of swatches) button.ariaPressed = String(button.value === color.value)
}

// Read once on connect. Send only user changes, never animation frames.
async function sync(method: 'GET' | 'PUT') {
  const read = method === 'GET'
  if (read) {
    form.inert = true
    retry.hidden = true
    connection.textContent = 'Connecting…'
  }
  try {
    const response = await fetch('/api/state', {
      method,
      body: read ? undefined : new URLSearchParams({ effect: form.effect.value, color: color.value }),
      signal: AbortSignal.timeout(3500),
    })
    if (!response.ok) throw new Error('LED controller unavailable')
    if (read) {
      const state = await response.json()
      form.dataset.ledCount = state.ledCount ?? 4
      form.effect.value = state.effect
      color.value = state.color
      preview()
    }
    connection.textContent = 'Connected'
  } catch {
    connection.textContent = 'Preview only'
    retry.hidden = false
  } finally {
    form.inert = false
  }
}

function change() {
  preview()
  if (retry.hidden) sync('PUT')
}

for (const button of swatches) {
  button.style.backgroundColor = button.value
  button.onclick = () => {
    color.value = button.value
    change()
  }
}
color.oninput = preview
form.onchange = change
retry.onclick = () => sync('GET')
preview()
sync('GET')
