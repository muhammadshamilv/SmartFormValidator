document.querySelector("form").addEventListener("submit", function(e){
    let name = document.querySelector("input[name='name]").value;
    let age = document.querySelector("input[name='age]").value;

    if(name.length < 3){
        alert("Name must be at least 3 characters");
        e.preventDefault();
    }

    if(age && isNaN(age)){
        alert("Age must be a number");
        e.preventDefault();
    }
});