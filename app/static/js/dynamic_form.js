$(document).ready(function() {
    let counter = 1;
    
    $('#add-input').click(function() {
        $('#inputs-container').append(
            $('<input>').attr({
                type: 'text',
                name: 'name_' + counter,
                placeholder: 'Name ' + counter,
                required: true
            })
        );
        counter++;
    });
    
    $('#dynamic-form').submit(function(e) {
        e.preventDefault();
        
        $.post('/submit', $(this).serialize())
            .done(function(res) {
                $('#status').html('<span style="color:green">✓ Успешно сохранено! ID: ' + res.id + '</span>');
                $('#dynamic-form')[0].reset();
                $('#inputs-container').html('<input type="text" name="name_0" placeholder="Name 0" required>');
                counter = 1;
            })
            .fail(function(err) {
                $('#status').html('<span style="color:red">✗ Ошибка: ' + (err.responseJSON?.error || 'Неизвестная ошибка') + '</span>');
            });
    });
});