const API_URL = "http://127.0.0.1:8000";

// Forzar funciones globales
window.createNote = createNote;
window.addCategory = addCategory;
window.editNote = editNote;
window.archiveNote = archiveNote;
window.deleteNote = deleteNote;
window.fetchNotes = fetchNotes;

async function fetchNotes(catId = null) {
    let url = `${API_URL}/notes`;
    if (catId) url += `?category_id=${catId}`;

    const res = await fetch(url);
    const notes = await res.json();
    const container = document.getElementById("notes-container");
    container.innerHTML = "";

    notes.forEach(n => {
        const div = document.createElement("div");
        div.className = `p-4 rounded shadow mb-4 ${n.archived ? 'bg-gray-200' : 'bg-yellow-50'}`;
        div.innerHTML = `
            <div class="flex justify-between">
                <div>
                    <span class="text-xs font-bold text-blue-500 uppercase">${n.category ? n.category.name : 'Sin categoría'}</span>
                    <p class="${n.archived ? 'line-through text-gray-500' : ''}">${n.content}</p>
                </div>
                <div class="flex gap-2">
                    <button onclick="editNote(${n.id}, '${n.content}')">✏️</button>
                    <button onclick="archiveNote(${n.id})">${n.archived ? '📂' : '📁'}</button>
                    <button onclick="deleteNote(${n.id})">🗑️</button>
                </div>
            </div>
        `;
        container.appendChild(div);
    });
}

async function fetchCategories() {
    const res = await fetch(`${API_URL}/categories`);
    const cats = await res.json();
    const select = document.getElementById("note-category");
    const filterDiv = document.getElementById("cat-filters");

    if (!select || !filterDiv) return;

    select.innerHTML = '<option value="">Elegir categoría...</option>';
    filterDiv.innerHTML = '';

    cats.forEach(c => {
        select.innerHTML += `<option value="${c.id}">${c.name}</option>`;
        filterDiv.innerHTML += `
            <button onclick="fetchNotes(${c.id})" class="px-3 py-1 bg-blue-100 text-blue-700 rounded-full text-xs hover:bg-blue-200">
                ${c.name}
            </button>`;
    });
}

async function addCategory() {
    const input = document.getElementById("cat-input");
    if (!input.value.trim()) return;
    await fetch(`${API_URL}/categories`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: input.value })
    });
    input.value = "";
    fetchCategories();
}

async function createNote() {
    const input = document.getElementById("note-input");
    const catId = document.getElementById("note-category").value;
    if (!input.value.trim()) return;

    await fetch(`${API_URL}/notes`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ 
            content: input.value, 
            category_id: catId ? parseInt(catId) : null 
        })
    });
    input.value = "";
    fetchNotes();
}

// ... Mantén tus funciones de edit, archive y delete igual ...

document.addEventListener("DOMContentLoaded", () => {
    fetchNotes();
    fetchCategories();
});