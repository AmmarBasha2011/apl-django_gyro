"""مولّد تلقائياً — مكتبة django_gyro لـ APL.

مكتبة django_gyro للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_gyro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_GYRO_FUNCS = {
    "دجانجو_جيرو_ابس_جيرو_إعداد": "django_gyro.apps.GyroConfig",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت": "django_gyro.targets.FileTarget",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت_اكتب_كسف": "django_gyro.targets.FileTarget.write_csv",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت_انسخ_ملف_فروم_ساورك": "django_gyro.targets.FileTarget.copy_file_from_source",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت_تشيك_يكسيستينج_فيليس": "django_gyro.targets.FileTarget.check_existing_files",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت_جلب_ملف_معلومات": "django_gyro.targets.FileTarget.get_file_info",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت_فاليدات_وفيروريت": "django_gyro.targets.FileTarget.validate_overwrite",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت_قائمة_فيليس": "django_gyro.targets.FileTarget.list_files",
    "دجانجو_جيرو_تارجيتس_ملف_تارجيت_ينسور_ديريكتوري_يكسيستس": "django_gyro.targets.FileTarget.ensure_directory_exists",
    "دجانجو_جيرو_ساورسيس_بوستجريس_ساورك": "django_gyro.sources.PostgresSource",
    "دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_أغلق": "django_gyro.sources.PostgresSource.close",
    "دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_جينيرات_انسخ_ستاتيمينت": "django_gyro.sources.PostgresSource.generate_copy_statement",
    "دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_كونيكت": "django_gyro.sources.PostgresSource.connect",
    "دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_يكسبورت_كويريسيت": "django_gyro.sources.PostgresSource.export_queryset",
    "دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_يكسيكوت_انسخ": "django_gyro.sources.PostgresSource.execute_copy",
    "دجانجو_جيرو_كور_بيانات_سليسير": "django_gyro.core.DataSlicer",
    "دجانجو_جيرو_كور_بيانات_سليسير_بوستجريس": "django_gyro.core.DataSlicer.Postgres",
    "دجانجو_جيرو_كور_بيانات_سليسير_جينيرات_يمبورت_جوبس": "django_gyro.core.DataSlicer.generate_import_jobs",
    "دجانجو_جيرو_كور_بيانات_سليسير_شغّل": "django_gyro.core.DataSlicer.run",
    "دجانجو_جيرو_كور_بيانات_سليسير_ملف": "django_gyro.core.DataSlicer.File",
    "دجانجو_جيرو_كور_بيانات_سليسير_يكسبورت_إلى_كسف": "django_gyro.core.DataSlicer.export_to_csv",
    "دجانجو_جيرو_كور_يمبورت_جوب": "django_gyro.core.ImportJob",
    "دجانجو_جيرو_كور_يمبورت_جوب_جلب_ديبيندينسيس": "django_gyro.core.ImportJob.get_dependencies",
    "دجانجو_جيرو_كور_يمبورت_جوب_رتّب_حسب_ديبيندينسيس": "django_gyro.core.ImportJob.sort_by_dependencies",
    "دجانجو_جيرو_كور_يمبورتير": "django_gyro.core.Importer",
    "دجانجو_جيرو_كور_يمبورتير_جلب_ملف_اسم": "django_gyro.core.Importer.get_file_name",
    "دجانجو_جيرو_كور_يمبورتير_جلب_يمبورتير_فور_موديل": "django_gyro.core.Importer.get_importer_for_model",
    "دجانجو_جيرو_كور_يمبورتير_ميتا": "django_gyro.core.ImporterMeta",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير": "django_gyro.exporters.PostgresExporter",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جلب_فيلد_مابينج": "django_gyro.exporters.PostgresExporter.get_field_mapping",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جلب_كسف_هيديرس": "django_gyro.exporters.PostgresExporter.get_csv_headers",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جلب_يكسبورتابل_فيلدس": "django_gyro.exporters.PostgresExporter.get_exportable_fields",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جينيرات_انسخ_ستاتيمينت": "django_gyro.exporters.PostgresExporter.generate_copy_statement",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_حدّث_بروجريس": "django_gyro.exporters.PostgresExporter.update_progress",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_فورمات_كسف_بيانات": "django_gyro.exporters.PostgresExporter.format_csv_data",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_كويريسيت_إلى_سقل": "django_gyro.exporters.PostgresExporter.queryset_to_sql",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_يكسبورت_ويث_بروجريس": "django_gyro.exporters.PostgresExporter.export_with_progress",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_يكسبورت_ويث_كومبليتيون": "django_gyro.exporters.PostgresExporter.export_with_completion",
    "دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_يكسيكوت_يكسبورت": "django_gyro.exporters.PostgresExporter.execute_export",
    "دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور": "django_gyro.importers.FKDependencyValidator",
    "دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_تشيك_فك_تارجيتس_يكسيست": "django_gyro.importers.FKDependencyValidator.check_fk_targets_exist",
    "دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_جلب_يكسكلوديد_فيلدس": "django_gyro.importers.FKDependencyValidator.get_excluded_fields",
    "دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_ديتيكت_سيكليكال_ديبيندينسيس": "django_gyro.importers.FKDependencyValidator.detect_cyclical_dependencies",
    "دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_فاليدات_فك_تارجيتس": "django_gyro.importers.FKDependencyValidator.validate_fk_targets",
    "دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_فاليدات_يكسكلوديد_فيلدس": "django_gyro.importers.FKDependencyValidator.validate_excluded_fields",
    "دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_فاليدات_يمبورت_بلان": "django_gyro.importers.FKDependencyValidator.validate_import_plan",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير": "django_gyro.importers.PostgresImporter",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_بارس_كسف_هيديرس": "django_gyro.importers.PostgresImporter.parse_csv_headers",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_تشيك_فك_يكسيستس": "django_gyro.importers.PostgresImporter.check_fk_exists",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_جلب_فك_ديبيندينسي_سلسلة": "django_gyro.importers.PostgresImporter.get_fk_dependency_chain",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_ريسولف_فوريجن_مفاتيح": "django_gyro.importers.PostgresImporter.resolve_foreign_keys",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_طبّق_كولومنس_إلى_فيلدس": "django_gyro.importers.PostgresImporter.map_columns_to_fields",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_فاليدات_رو_بيانات": "django_gyro.importers.PostgresImporter.validate_row_data",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_فاليدات_ريكويريد_كولومنس": "django_gyro.importers.PostgresImporter.validate_required_columns",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_يكسيكوت_يمبورت": "django_gyro.importers.PostgresImporter.execute_import",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_يمبورت_بيانات": "django_gyro.importers.PostgresImporter.import_data",
    "دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_يمبورت_بيانات_ويث_ترانساكتيون": "django_gyro.importers.PostgresImporter.import_data_with_transaction",
    "دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير": "django_gyro.importing.PostgresBulkLoader",
    "دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_باتش": "django_gyro.importing.PostgresBulkLoader.load_csv_batch",
    "دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_ويث_أدرج": "django_gyro.importing.PostgresBulkLoader.load_csv_with_insert",
    "دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_ويث_انسخ": "django_gyro.importing.PostgresBulkLoader.load_csv_with_copy",
    "دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_ويث_كونتيكست": "django_gyro.importing.PostgresBulkLoader.load_csv_with_context",
    "دجانجو_جيرو_يمبورتينج_تينانت_اوار_ريمابينج_ستراتيجي": "django_gyro.importing.TenantAwareRemappingStrategy",
    "دجانجو_جيرو_يمبورتينج_تينانت_اوار_ريمابينج_ستراتيجي_ابلي_إلى_كل_موديلس": "django_gyro.importing.TenantAwareRemappingStrategy.apply_to_all_models",
    "دجانجو_جيرو_يمبورتينج_تينانت_اوار_ريمابينج_ستراتيجي_جلب_تينانت_صفّي_فور_يكسبورت": "django_gyro.importing.TenantAwareRemappingStrategy.get_tenant_filter_for_export",
    "دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي": "django_gyro.importing.CircularDependency",
    "دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير": "django_gyro.importing.CircularDependencyResolver",
    "دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_بريبار_ديفيريد_وبداتيس": "django_gyro.importing.CircularDependencyResolver.prepare_deferred_updates",
    "دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_ديتيكت_سيركولار_ديبيندينسيس": "django_gyro.importing.CircularDependencyResolver.detect_circular_dependencies",
    "دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_ريسولف_لودينج_وردير": "django_gyro.importing.CircularDependencyResolver.resolve_loading_order",
    "دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_يكسيكوت_ديفيريد_وبداتيس": "django_gyro.importing.CircularDependencyResolver.execute_deferred_updates",
    "دجانجو_جيرو_يمبورتينج_سيكوينتيال_ريمابينج_ستراتيجي": "django_gyro.importing.SequentialRemappingStrategy",
    "دجانجو_جيرو_يمبورتينج_سيكوينتيال_ريمابينج_ستراتيجي_جينيرات_مابينج": "django_gyro.importing.SequentialRemappingStrategy.generate_mapping",
    "دجانجو_جيرو_يمبورتينج_نو_ريمابينج_ستراتيجي": "django_gyro.importing.NoRemappingStrategy",
    "دجانجو_جيرو_يمبورتينج_نو_ريمابينج_ستراتيجي_جينيرات_مابينج": "django_gyro.importing.NoRemappingStrategy.generate_mapping",
    "دجانجو_جيرو_يمبورتينج_هاش_باسيد_ريمابينج_ستراتيجي": "django_gyro.importing.HashBasedRemappingStrategy",
    "دجانجو_جيرو_يمبورتينج_هاش_باسيد_ريمابينج_ستراتيجي_جينيرات_مابينج": "django_gyro.importing.HashBasedRemappingStrategy.generate_mapping",
    "دجانجو_جيرو_يمبورتينج_يد_ريمابينج_ستراتيجي": "django_gyro.importing.IdRemappingStrategy",
    "دجانجو_جيرو_يمبورتينج_يد_ريمابينج_ستراتيجي_جينيرات_مابينج": "django_gyro.importing.IdRemappingStrategy.generate_mapping",
    "دجانجو_جيرو_يمبورتينج_يكسبورت_بلان": "django_gyro.importing.ExportPlan",
    "دجانجو_جيرو_يمبورتينج_يكسبورت_بلان_جلب_ديبيندينسيس": "django_gyro.importing.ExportPlan.get_dependencies",
    "دجانجو_جيرو_يمبورتينج_يكسبورت_بلان_رتّب_حسب_ديبيندينسيس": "django_gyro.importing.ExportPlan.sort_by_dependencies",
    "دجانجو_جيرو_يمبورتينج_يمبورت_بلان": "django_gyro.importing.ImportPlan",
    "دجانجو_جيرو_يمبورتينج_يمبورت_بلان_ديسكوفير_فوريجن_مفتاح_ديبيندينسيس": "django_gyro.importing.ImportPlan.discover_foreign_key_dependencies",
    "دجانجو_جيرو_يمبورتينج_يمبورت_بلان_كالكولات_يمبورت_ويغت": "django_gyro.importing.ImportPlan.calculate_import_weight",
    "دجانجو_جيرو_يمبورتينج_يمبورت_بلان_يستيمات_رو_عدد": "django_gyro.importing.ImportPlan.estimate_row_count",
    "دجانجو_جيرو_يمبورتينج_يمبورت_بلان_يملك_ديبيندينسي": "django_gyro.importing.ImportPlan.has_dependency",
    "دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست": "django_gyro.importing.ImportContext",
    "دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_أضف_يد_مابينج": "django_gyro.importing.ImportContext.add_id_mapping",
    "دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_جلب_يد_مابينج": "django_gyro.importing.ImportContext.get_id_mapping",
    "دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_ديسكوفير_كسف_فيليس": "django_gyro.importing.ImportContext.discover_csv_files",
    "دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_مارك_موديل_يمبورتيد": "django_gyro.importing.ImportContext.mark_model_imported",
    "دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_هل_موديل_يمبورتيد": "django_gyro.importing.ImportContext.is_model_imported",
}

DJANGO_GYRO_CONSTS = {
}

IMPORT_MODULES = ['django_gyro', 'django_gyro.apps', 'django_gyro.core', 'django_gyro.exporters', 'django_gyro.importers', 'django_gyro.importing', 'django_gyro.sources', 'django_gyro.targets']
IMPORT_CHECK = r"(?<![\w.])(?:django_gyro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_GYRO_HELP = [
    "# django_gyro - مكتبة django_gyro للغة APL",
]

_DJANGO_GYRO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_gyro_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_GYRO_CONSTS:
        return DJANGO_GYRO_CONSTS[word]
    if word in DJANGO_GYRO_FUNCS:
        return DJANGO_GYRO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_GYRO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_GYRO_TOKEN.sub(_django_gyro_replace, text)
