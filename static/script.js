window.onload = function() {
    setTimeout(function() {
        const emailField = document.querySelector('input[name = "email"]');
        const senhaField = document.querySelector('input[name = "senha"]');

        if (emailField) emailField.value = '';
        if (senhaField) senhaField.value = '';

        console.log("Campos Limpos para evitar correção automática!");
    }, 100);
}