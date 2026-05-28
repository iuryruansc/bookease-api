from django.db import migrations


def criar_admin(apps, schema_editor):
    Usuario = apps.get_model('usuarios', 'Usuario')
    if not Usuario.objects.filter(username='admin').exists():
        Usuario.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin',
        )


class Migration(migrations.Migration):

    dependencies = [
        ('usuarios', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(criar_admin),
    ]
