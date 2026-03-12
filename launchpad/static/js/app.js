const searchInput = document.getElementById("searchInput");
const opportunityTable = document.getElementById("opportunityTable");

if (searchInput && opportunityTable) {
  searchInput.addEventListener("input", (event) => {
    const query = event.target.value.toLowerCase().trim();
    const rows = opportunityTable.querySelectorAll("tbody tr");

    rows.forEach((row) => {
      const company = row.dataset.company || "";
      const role = row.dataset.role || "";
      const matches = company.includes(query) || role.includes(query);
      row.style.display = matches ? "" : "none";
    });
  });
}
