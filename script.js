const form = document.querySelector("#ask form");
const requestStatus = document.querySelector("#request-status");

for (const link of document.querySelectorAll('a[href="#ask"]')) {
  link.addEventListener("click", () => {
    if (link.dataset.offer) form.elements.offer.value = link.dataset.offer;
    form.elements.want.value = link.dataset.want;
  });
}

// The form opens the visitor's email app, so the page cannot know if the request was sent.
form.addEventListener("submit", () => {
  const address = form.action.replace("mailto:", "");
  requestStatus.textContent = `Your email app should open with your request in it. Press send there to finish. If nothing opened, write to ${address}.`;
});
