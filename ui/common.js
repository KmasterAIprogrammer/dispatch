const $ = id => document.getElementById(id)
const form = $('form')
const results = $('results')
const statusLine = $('status')

// Document text and model output are untrusted. Only render them as text.
function element(parent, type, value, className = '') {
  const node = document.createElement(type)
  node.textContent = value
  node.className = className
  parent.append(node)
  return node
}

function card(tag, title, body) {
  const panel = element(results, 'article', '')
  element(panel, 'span', tag, 'tag')
  element(panel, 'h3', title)
  element(panel, 'pre', body)
  return panel
}

async function post(url, payload) {
  const response = await fetch(url, {
    method: 'POST', headers: {'Content-Type':'application/json'},
    body: JSON.stringify(payload)
  })
  if (!response.ok) throw Error('Check the input and try again. HTTP ' + response.status)
  return response.json()
}

form.onsubmit = async event => {
  event.preventDefault()
  if ($('submit').disabled) return
  $('submit').disabled = true
  results.replaceChildren()
  statusLine.textContent = 'Working locally…'
  try {
    const data = Object.fromEntries(new FormData(form))
    await run(data)
  } catch (error) {
    statusLine.textContent = error.message
  } finally {
    $('submit').disabled = false
  }
}

for (const button of document.querySelectorAll('nav button')) {
  button.onclick = () => {
    $('q').value = button.textContent
    form.requestSubmit()
  }
}
