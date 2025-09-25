   const API_BASE = "http://127.0.0.1:8000";

    async function fetchData() {
      const res = await fetch(`${API_BASE}/read/whole`);
      const data = await res.json();
      showtable(data.data);
    }

    function showtable(data) 
    {
      const head = document.getElementById("tableHead");
      const body = document.getElementById("tableBody");
      head.innerHTML = "";
      body.innerHTML = "";

      if (data.length > 0) 
        {
     
        let headerHTML = "<tr>";
        data[0].forEach((_, i) => headerHTML += `<th> ${i+1}</th>`);headerHTML += "</tr>";head.innerHTML = headerHTML;
        data.forEach(row => {let rowHTML = "<tr>";row.forEach(cell => rowHTML += `<td>${cell}</td>`);rowHTML += "</tr>";body.innerHTML += rowHTML;});}}

    async function appendRow()
     {//
      const input = document.getElementById("newRow").value;
      if (!input) return alert("Enter values!");
      const values = input.split(",").map(v => v.trim());

      const res = await fetch(`${API_BASE}/append`, { method: "POST",headers: { "Content-Type": "application/json" },body: JSON.stringify({ values }) });
      const result = await res.json();
      alert("Row added at: " + result.updatedRange);
      fetchData();
    }
    async function addAtRange() 
    {
      const range = document.getElementById("targetRange").value;
      const valuesInput = document.getElementById("rangeValues").value;
      if (!range || !valuesInput) return alert("Enter both range and values!");

      const values = [valuesInput.split(",").map(v => v.trim())];

      const res = await fetch(`${API_BASE}/write`, {method: "POST",headers: { "Content-Type": "application/json" },body: JSON.stringify({ Range: range, values })});

      const result = await res.json();
      alert("Added " + result.updatedCells + " cells at " + range);
      fetchData();
    }

    async function clearRange() {
      const range = document.getElementById("clearRange").value;
      if (!range) return alert("Enter a range!");

      const res = await fetch(`${API_BASE}/clear?Range=${encodeURIComponent(range)}`, {method: "DELETE"});
      const result = await res.json();
      alert("Cleared: " + result.clearedRange);
      fetchData();
    }

    fetchData();
