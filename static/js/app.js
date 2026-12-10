document.addEventListener("DOMContentLoaded", () => {
  const textarea = document.getElementById("error_text");
  const counter = document.getElementById("charCount");
  const sample = document.getElementById("exampleBtn");
  const copy = document.getElementById("copyResult");
  const result = document.getElementById("result");

  if (result) {
    result.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  if (textarea && counter) {
    const update = () => counter.textContent = `${textarea.value.length} / 5000`;
    textarea.addEventListener("input", update);
    update();
  }
  if (sample && textarea) {
    sample.addEventListener("click", () => {
      const lang = document.getElementById("language");
      if (lang) lang.value = "python";
      textarea.value = "NameError: name 'total' is not defined";
      textarea.dispatchEvent(new Event("input"));
      textarea.focus();
    });
  }
  if (copy) {
    copy.addEventListener("click", async () => {
      const list = document.querySelector(".checklist");
      if (!list) return;
      const text = Array.from(list.querySelectorAll("li")).map((li, i) => `${i + 1}. ${li.textContent.trim()}`).join("\n");
      try {
        await navigator.clipboard.writeText(text);
        copy.textContent = "Copied!";
        setTimeout(() => copy.textContent = "Copy checklist", 1500);
      } catch {
        copy.textContent = "Clipboard unavailable";
      }
    });
  }
});
