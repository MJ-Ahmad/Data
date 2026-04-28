document.getElementById("dataForm").addEventListener("submit", function(e) {
  e.preventDefault();

  const entry = {
    name: document.getElementById("name").value,
    email: document.getElementById("email").value,
    phone: document.getElementById("phone").value,
    comment: document.getElementById("comment").value,
    timestamp: new Date().toISOString()
  };

  let submissions = JSON.parse(localStorage.getItem("submissions")) || [];
  if (submissions.length >= 150) {
    document.getElementById("message").innerHTML = 
      "<div class='alert alert-danger'>Limit reached: 150 entries only.</div>";
    return;
  }

  submissions.push(entry);
  localStorage.setItem("submissions", JSON.stringify(submissions));

  document.getElementById("message").innerHTML = 
    "<div class='alert alert-success'>Data submitted successfully!</div>";

  document.getElementById("dataForm").reset();
});
