async function run(data) {
  const plan = await post('/api', data)
  statusLine.textContent = 'Demo inbox · no email will be sent'
  card('Routing scores', plan.intent, plan.trace.join('\n'))
  const draft = card('Human review', plan.ready ? 'Proposed reply' : 'Action needed', plan.draft)
  if (!plan.ready) return
  // Download the reviewed snapshot, even if the input has changed since routing.
  const approve = element(draft, 'button', 'Approve & export')
  approve.onclick = () => {
    const blob = new Blob([plan.draft], {type:'text/plain'})
    const link = document.createElement('a')
    link.href = URL.createObjectURL(blob)
    link.download = 'approved-reply.txt'
    link.click()
    setTimeout(() => URL.revokeObjectURL(link.href), 1000)
    approve.textContent = 'Approved'
  }
}
form.requestSubmit()
