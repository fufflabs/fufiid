from django.db import migrations


def grant_picture(apps, schema_editor):
    policy = apps.get_model('accounts', 'AppPolicy').objects.filter(application__client_id='fuff-codes-android').first()
    if policy:
        scopes = policy.scopes.split()
        if 'picture' not in scopes:
            policy.scopes = ' '.join(scopes + ['picture'])
            policy.save(update_fields=['scopes'])


class Migration(migrations.Migration):
    dependencies = [('accounts', '0007_fuff_codes_client')]
    operations = [migrations.RunPython(grant_picture, migrations.RunPython.noop)]
