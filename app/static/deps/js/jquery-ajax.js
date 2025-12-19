$(document).ready(function () {
    $(document).on("click", ".tree-node", function (e) {
        e.stopPropagation();

        // Предотвращаем обработку кликов по тогглу
        // if ($(e.target).closest('.node-toggle').length) {
        //     return;
        // }

        var node_id = $(this).data("node-id");
        var node_name = $(this).data("node-name");
        
        document.getElementById("departmentTitle").textContent = `Сотрудники подразделения: ${node_name}`;
        
        $(".tree-node.selected").removeClass("selected");
        $(this).addClass("selected");
        
        $.ajax({
            url: "/departments/" + node_id + "/employees/",
            method: "GET",
            beforeSend: function() {
                $("#employeesContainer").html(`
                    <div class="text-center py-5">
                        <div class="spinner-border text-primary" role="status">
                            <span class="visually-hidden">Загрузка...</span>
                        </div>
                        <p class="mt-3">Загрузка сотрудников подразделения "${node_name}"...</p>
                    </div>
                `);
            },
            success: function(data) {
                $("#employeesContainer").html(data);
            },
            error: function() {
                $("#employeesContainer").html(`
                    <div class="alert alert-danger">
                        <i class="bi bi-exclamation-triangle"></i>
                        Ошибка при загрузке сотрудников.
                    </div>
                `);
            }
        });
    });
});