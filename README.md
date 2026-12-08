# مكتبة django_gyro للغة APL

مكتبة django_gyro للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `django_gyro`.

## التثبيت

```
عمار مكتبة تحميل django_gyro
```

أو من داخل مشروعك:

```apl
استورد django_gyro
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `django_gyro`، فلازم تكون متسطبة:

```
pip install django-gyro
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 93، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دجانجو_جيرو_ابس_جيرو_إعداد` | `django_gyro.apps.GyroConfig` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت` | `django_gyro.targets.FileTarget` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت_اكتب_كسف` | `django_gyro.targets.FileTarget.write_csv` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت_انسخ_ملف_فروم_ساورك` | `django_gyro.targets.FileTarget.copy_file_from_source` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت_تشيك_يكسيستينج_فيليس` | `django_gyro.targets.FileTarget.check_existing_files` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت_جلب_ملف_معلومات` | `django_gyro.targets.FileTarget.get_file_info` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت_فاليدات_وفيروريت` | `django_gyro.targets.FileTarget.validate_overwrite` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت_قائمة_فيليس` | `django_gyro.targets.FileTarget.list_files` | دالة |
| `دجانجو_جيرو_تارجيتس_ملف_تارجيت_ينسور_ديريكتوري_يكسيستس` | `django_gyro.targets.FileTarget.ensure_directory_exists` | دالة |
| `دجانجو_جيرو_ساورسيس_بوستجريس_ساورك` | `django_gyro.sources.PostgresSource` | دالة |
| `دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_أغلق` | `django_gyro.sources.PostgresSource.close` | دالة |
| `دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_جينيرات_انسخ_ستاتيمينت` | `django_gyro.sources.PostgresSource.generate_copy_statement` | دالة |
| `دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_كونيكت` | `django_gyro.sources.PostgresSource.connect` | دالة |
| `دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_يكسبورت_كويريسيت` | `django_gyro.sources.PostgresSource.export_queryset` | دالة |
| `دجانجو_جيرو_ساورسيس_بوستجريس_ساورك_يكسيكوت_انسخ` | `django_gyro.sources.PostgresSource.execute_copy` | دالة |
| `دجانجو_جيرو_كور_بيانات_سليسير` | `django_gyro.core.DataSlicer` | دالة |
| `دجانجو_جيرو_كور_بيانات_سليسير_بوستجريس` | `django_gyro.core.DataSlicer.Postgres` | دالة |
| `دجانجو_جيرو_كور_بيانات_سليسير_جينيرات_يمبورت_جوبس` | `django_gyro.core.DataSlicer.generate_import_jobs` | دالة |
| `دجانجو_جيرو_كور_بيانات_سليسير_شغّل` | `django_gyro.core.DataSlicer.run` | دالة |
| `دجانجو_جيرو_كور_بيانات_سليسير_ملف` | `django_gyro.core.DataSlicer.File` | دالة |
| `دجانجو_جيرو_كور_بيانات_سليسير_يكسبورت_إلى_كسف` | `django_gyro.core.DataSlicer.export_to_csv` | دالة |
| `دجانجو_جيرو_كور_يمبورت_جوب` | `django_gyro.core.ImportJob` | دالة |
| `دجانجو_جيرو_كور_يمبورت_جوب_جلب_ديبيندينسيس` | `django_gyro.core.ImportJob.get_dependencies` | دالة |
| `دجانجو_جيرو_كور_يمبورت_جوب_رتّب_حسب_ديبيندينسيس` | `django_gyro.core.ImportJob.sort_by_dependencies` | دالة |
| `دجانجو_جيرو_كور_يمبورتير` | `django_gyro.core.Importer` | دالة |
| `دجانجو_جيرو_كور_يمبورتير_جلب_ملف_اسم` | `django_gyro.core.Importer.get_file_name` | دالة |
| `دجانجو_جيرو_كور_يمبورتير_جلب_يمبورتير_فور_موديل` | `django_gyro.core.Importer.get_importer_for_model` | دالة |
| `دجانجو_جيرو_كور_يمبورتير_ميتا` | `django_gyro.core.ImporterMeta` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير` | `django_gyro.exporters.PostgresExporter` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جلب_فيلد_مابينج` | `django_gyro.exporters.PostgresExporter.get_field_mapping` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جلب_كسف_هيديرس` | `django_gyro.exporters.PostgresExporter.get_csv_headers` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جلب_يكسبورتابل_فيلدس` | `django_gyro.exporters.PostgresExporter.get_exportable_fields` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_جينيرات_انسخ_ستاتيمينت` | `django_gyro.exporters.PostgresExporter.generate_copy_statement` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_حدّث_بروجريس` | `django_gyro.exporters.PostgresExporter.update_progress` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_فورمات_كسف_بيانات` | `django_gyro.exporters.PostgresExporter.format_csv_data` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_كويريسيت_إلى_سقل` | `django_gyro.exporters.PostgresExporter.queryset_to_sql` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_يكسبورت_ويث_بروجريس` | `django_gyro.exporters.PostgresExporter.export_with_progress` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_يكسبورت_ويث_كومبليتيون` | `django_gyro.exporters.PostgresExporter.export_with_completion` | دالة |
| `دجانجو_جيرو_يكسبورتيرس_بوستجريس_يكسبورتير_يكسيكوت_يكسبورت` | `django_gyro.exporters.PostgresExporter.execute_export` | دالة |
| `دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور` | `django_gyro.importers.FKDependencyValidator` | دالة |
| `دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_تشيك_فك_تارجيتس_يكسيست` | `django_gyro.importers.FKDependencyValidator.check_fk_targets_exist` | دالة |
| `دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_جلب_يكسكلوديد_فيلدس` | `django_gyro.importers.FKDependencyValidator.get_excluded_fields` | دالة |
| `دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_ديتيكت_سيكليكال_ديبيندينسيس` | `django_gyro.importers.FKDependencyValidator.detect_cyclical_dependencies` | دالة |
| `دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_فاليدات_فك_تارجيتس` | `django_gyro.importers.FKDependencyValidator.validate_fk_targets` | دالة |
| `دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_فاليدات_يكسكلوديد_فيلدس` | `django_gyro.importers.FKDependencyValidator.validate_excluded_fields` | دالة |
| `دجانجو_جيرو_يمبورتيرس_FK_ديبيندينسي_فاليداتور_فاليدات_يمبورت_بلان` | `django_gyro.importers.FKDependencyValidator.validate_import_plan` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير` | `django_gyro.importers.PostgresImporter` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_بارس_كسف_هيديرس` | `django_gyro.importers.PostgresImporter.parse_csv_headers` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_تشيك_فك_يكسيستس` | `django_gyro.importers.PostgresImporter.check_fk_exists` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_جلب_فك_ديبيندينسي_سلسلة` | `django_gyro.importers.PostgresImporter.get_fk_dependency_chain` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_ريسولف_فوريجن_مفاتيح` | `django_gyro.importers.PostgresImporter.resolve_foreign_keys` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_طبّق_كولومنس_إلى_فيلدس` | `django_gyro.importers.PostgresImporter.map_columns_to_fields` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_فاليدات_رو_بيانات` | `django_gyro.importers.PostgresImporter.validate_row_data` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_فاليدات_ريكويريد_كولومنس` | `django_gyro.importers.PostgresImporter.validate_required_columns` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_يكسيكوت_يمبورت` | `django_gyro.importers.PostgresImporter.execute_import` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_يمبورت_بيانات` | `django_gyro.importers.PostgresImporter.import_data` | دالة |
| `دجانجو_جيرو_يمبورتيرس_بوستجريس_يمبورتير_يمبورت_بيانات_ويث_ترانساكتيون` | `django_gyro.importers.PostgresImporter.import_data_with_transaction` | دالة |
| `دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير` | `django_gyro.importing.PostgresBulkLoader` | دالة |
| `دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_باتش` | `django_gyro.importing.PostgresBulkLoader.load_csv_batch` | دالة |
| `دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_ويث_أدرج` | `django_gyro.importing.PostgresBulkLoader.load_csv_with_insert` | دالة |
| `دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_ويث_انسخ` | `django_gyro.importing.PostgresBulkLoader.load_csv_with_copy` | دالة |
| `دجانجو_جيرو_يمبورتينج_بوستجريس_بولك_لودير_حمّل_كسف_ويث_كونتيكست` | `django_gyro.importing.PostgresBulkLoader.load_csv_with_context` | دالة |
| `دجانجو_جيرو_يمبورتينج_تينانت_اوار_ريمابينج_ستراتيجي` | `django_gyro.importing.TenantAwareRemappingStrategy` | دالة |
| `دجانجو_جيرو_يمبورتينج_تينانت_اوار_ريمابينج_ستراتيجي_ابلي_إلى_كل_موديلس` | `django_gyro.importing.TenantAwareRemappingStrategy.apply_to_all_models` | دالة |
| `دجانجو_جيرو_يمبورتينج_تينانت_اوار_ريمابينج_ستراتيجي_جلب_تينانت_صفّي_فور_يكسبورت` | `django_gyro.importing.TenantAwareRemappingStrategy.get_tenant_filter_for_export` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي` | `django_gyro.importing.CircularDependency` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير` | `django_gyro.importing.CircularDependencyResolver` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_بريبار_ديفيريد_وبداتيس` | `django_gyro.importing.CircularDependencyResolver.prepare_deferred_updates` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_ديتيكت_سيركولار_ديبيندينسيس` | `django_gyro.importing.CircularDependencyResolver.detect_circular_dependencies` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_ريسولف_لودينج_وردير` | `django_gyro.importing.CircularDependencyResolver.resolve_loading_order` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيركولار_ديبيندينسي_ريسولفير_يكسيكوت_ديفيريد_وبداتيس` | `django_gyro.importing.CircularDependencyResolver.execute_deferred_updates` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيكوينتيال_ريمابينج_ستراتيجي` | `django_gyro.importing.SequentialRemappingStrategy` | دالة |
| `دجانجو_جيرو_يمبورتينج_سيكوينتيال_ريمابينج_ستراتيجي_جينيرات_مابينج` | `django_gyro.importing.SequentialRemappingStrategy.generate_mapping` | دالة |
| `دجانجو_جيرو_يمبورتينج_نو_ريمابينج_ستراتيجي` | `django_gyro.importing.NoRemappingStrategy` | دالة |
| `دجانجو_جيرو_يمبورتينج_نو_ريمابينج_ستراتيجي_جينيرات_مابينج` | `django_gyro.importing.NoRemappingStrategy.generate_mapping` | دالة |
| `دجانجو_جيرو_يمبورتينج_هاش_باسيد_ريمابينج_ستراتيجي` | `django_gyro.importing.HashBasedRemappingStrategy` | دالة |
| `دجانجو_جيرو_يمبورتينج_هاش_باسيد_ريمابينج_ستراتيجي_جينيرات_مابينج` | `django_gyro.importing.HashBasedRemappingStrategy.generate_mapping` | دالة |
| `دجانجو_جيرو_يمبورتينج_يد_ريمابينج_ستراتيجي` | `django_gyro.importing.IdRemappingStrategy` | دالة |
| `دجانجو_جيرو_يمبورتينج_يد_ريمابينج_ستراتيجي_جينيرات_مابينج` | `django_gyro.importing.IdRemappingStrategy.generate_mapping` | دالة |
| `دجانجو_جيرو_يمبورتينج_يكسبورت_بلان` | `django_gyro.importing.ExportPlan` | دالة |
| `دجانجو_جيرو_يمبورتينج_يكسبورت_بلان_جلب_ديبيندينسيس` | `django_gyro.importing.ExportPlan.get_dependencies` | دالة |
| `دجانجو_جيرو_يمبورتينج_يكسبورت_بلان_رتّب_حسب_ديبيندينسيس` | `django_gyro.importing.ExportPlan.sort_by_dependencies` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_بلان` | `django_gyro.importing.ImportPlan` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_بلان_ديسكوفير_فوريجن_مفتاح_ديبيندينسيس` | `django_gyro.importing.ImportPlan.discover_foreign_key_dependencies` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_بلان_كالكولات_يمبورت_ويغت` | `django_gyro.importing.ImportPlan.calculate_import_weight` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_بلان_يستيمات_رو_عدد` | `django_gyro.importing.ImportPlan.estimate_row_count` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_بلان_يملك_ديبيندينسي` | `django_gyro.importing.ImportPlan.has_dependency` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست` | `django_gyro.importing.ImportContext` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_أضف_يد_مابينج` | `django_gyro.importing.ImportContext.add_id_mapping` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_جلب_يد_مابينج` | `django_gyro.importing.ImportContext.get_id_mapping` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_ديسكوفير_كسف_فيليس` | `django_gyro.importing.ImportContext.discover_csv_files` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_مارك_موديل_يمبورتيد` | `django_gyro.importing.ImportContext.mark_model_imported` | دالة |
| `دجانجو_جيرو_يمبورتينج_يمبورت_كونتيكست_هل_موديل_يمبورتيد` | `django_gyro.importing.ImportContext.is_model_imported` | دالة |
