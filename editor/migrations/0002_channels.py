from django.db import migrations

CHANNELS = {'instagram': 'Instagram', 'youtube': 'YouTube', 'site': 'Site', 'tiktok': 'TikTok', 'threads': 'Threads'}


def seed(apps, schema_editor):
    for slug, label in CHANNELS.items():
        apps.get_model('editor', 'Channel').objects.using(schema_editor.connection.alias).get_or_create(slug=slug, defaults={'label': label})


class Migration(migrations.Migration):
    dependencies = [('editor', '0001_initial')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
