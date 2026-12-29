function searchStudents() {
    const search = document.getElementById("search")
        .value.toLowerCase();

    const rows = document.querySelectorAll(
        "#student-table tr"
    );

    rows.forEach(row => {
        const text = row.textContent.toLowerCase();

        row.style.display =
            text.includes(search) ? "" : "none";
    });
}

function editStudent(button) {
    const student = JSON.parse(button.dataset.student);

    document.getElementById("student-id").value = student.id;
    document.getElementById("name").value = student.name;
    document.getElementById("roll").value = student.roll;
    document.getElementById("course").value = student.course;
    document.getElementById("marks").value = student.marks;

    document.getElementById("form-title").textContent =
        "Update Student";

    document.getElementById("save-button").textContent =
        "Update Student";

    document.getElementById("student-form").scrollIntoView({
        behavior: "smooth"
    });
}

function resetForm() {
    document.getElementById("student-form").reset();
    document.getElementById("student-id").value = "";

    document.getElementById("form-title").textContent =
        "Add Student";

    document.getElementById("save-button").textContent =
        "Add Student";
}
