const fieldSearch = document.querySelector("[data-field-search]");

if (fieldSearch) {
  const input = fieldSearch.querySelector("input");
  const records = [...document.querySelectorAll("[data-field-record]")];
  const status = document.querySelector("[data-field-status]");

  function normalized(value) {
    return value.normalize("NFKC").toLocaleLowerCase().replace(/[^\p{L}\p{N}]/gu, "");
  }

  input.addEventListener("input", () => {
    const query = normalized(input.value);
    let found = 0;
    for (const record of records) {
      record.hidden = !normalized(record.dataset.search).includes(query);
      if (!record.hidden) found += 1;
    }
    status.hidden = !query;
    status.textContent = document.documentElement.lang === "ru"
      ? `Найдено дел: ${found}`
      : `Records found: ${found}`;
  });

  fieldSearch.hidden = false;
}
