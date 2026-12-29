Last updated: 2026-12-13

# مكتبة happybase للغة APL

مكتبة happybase للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `happybase`.

## التثبيت

```
عمار مكتبة تحميل happybase
```

أو من داخل مشروعك:

```apl
استورد happybase
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `happybase`، فلازم تكون متسطبة:

```
pip install happybase
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 40، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هابيباس_باتش_باتش` | `happybase.batch.Batch` | دالة |
| `هابيباس_باتش_باتش_احذف` | `happybase.batch.Batch.delete` | دالة |
| `هابيباس_باتش_باتش_بوت` | `happybase.batch.Batch.put` | دالة |
| `هابيباس_باتش_باتش_سيند` | `happybase.batch.Batch.send` | دالة |
| `هابيباس_بول_كونيكتيون_بول` | `happybase.pool.ConnectionPool` | دالة |
| `هابيباس_بول_كونيكتيون_بول_كونيكتيون` | `happybase.pool.ConnectionPool.connection` | دالة |
| `هابيباس_بول_نو_كونيكتيونس_افيلابل` | `happybase.pool.NoConnectionsAvailable` | دالة |
| `هابيباس_تابل_تابل` | `happybase.table.Table` | دالة |
| `هابيباس_تابل_تابل_احذف` | `happybase.table.Table.delete` | دالة |
| `هابيباس_تابل_تابل_باتش` | `happybase.table.Table.batch` | دالة |
| `هابيباس_تابل_تابل_بوت` | `happybase.table.Table.put` | دالة |
| `هابيباس_تابل_تابل_رو` | `happybase.table.Table.row` | دالة |
| `هابيباس_تابل_تابل_روس` | `happybase.table.Table.rows` | دالة |
| `هابيباس_تابل_تابل_ريجيونس` | `happybase.table.Table.regions` | دالة |
| `هابيباس_تابل_تابل_سكان` | `happybase.table.Table.scan` | دالة |
| `هابيباس_تابل_تابل_سيلس` | `happybase.table.Table.cells` | دالة |
| `هابيباس_تابل_تابل_فاميليس` | `happybase.table.Table.families` | دالة |
| `هابيباس_تابل_تابل_كاونتير_جلب` | `happybase.table.Table.counter_get` | دالة |
| `هابيباس_تابل_تابل_كاونتير_ديك` | `happybase.table.Table.counter_dec` | دالة |
| `هابيباس_تابل_تابل_كاونتير_ضبط` | `happybase.table.Table.counter_set` | دالة |
| `هابيباس_تابل_تابل_كاونتير_ينك` | `happybase.table.Table.counter_inc` | دالة |
| `هابيباس_تابل_ماك_رو` | `happybase.table.make_row` | دالة |
| `هابيباس_تابل_ماك_ورديريد_رو` | `happybase.table.make_ordered_row` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون` | `happybase.connection.Connection` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_أغلق` | `happybase.connection.Connection.close` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_إنشاء_تابل` | `happybase.connection.Connection.create_table` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_احذف_تابل` | `happybase.connection.Connection.delete_table` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_افتح` | `happybase.connection.Connection.open` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_تابل` | `happybase.connection.Connection.table` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_تابليس` | `happybase.connection.Connection.tables` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_ديسابل_تابل` | `happybase.connection.Connection.disable_table` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_كومباكت_تابل` | `happybase.connection.Connection.compact_table` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_هل_تابل_ينابليد` | `happybase.connection.Connection.is_table_enabled` | دالة |
| `هابيباس_كونيكتيون_كونيكتيون_ينابل_تابل` | `happybase.connection.Connection.enable_table` | دالة |
| `هابيباس_وتيل_بايتات_ينكريمينت` | `happybase.util.bytes_increment` | دالة |
| `هابيباس_وتيل_بيب_8_إلى_كاميل_كاس` | `happybase.util.pep8_to_camel_case` | دالة |
| `هابيباس_وتيل_ثريفت_اترس` | `happybase.util.thrift_attrs` | دالة |
| `هابيباس_وتيل_ثريفت_نوع_إلى_قاموس` | `happybase.util.thrift_type_to_dict` | دالة |
| `هابيباس_وتيل_كاميل_كاس_إلى_بيب_8` | `happybase.util.camel_case_to_pep8` | دالة |
| `هابيباس_وتيل_ينسور_بايتات` | `happybase.util.ensure_bytes` | دالة |
| `هابيباس_افتراضي_HOST` | `happybase.DEFAULT_HOST` | ثابت |
| `هابيباس_افتراضي_PORT` | `happybase.DEFAULT_PORT` | ثابت |
| `هابيباس_كونيكتيون_افتراضي_HOST` | `happybase.connection.DEFAULT_HOST` | ثابت |
| `هابيباس_كونيكتيون_افتراضي_PORT` | `happybase.connection.DEFAULT_PORT` | ثابت |
| `هابيباس_كونيكتيون_افتراضي_بروتوكول` | `happybase.connection.DEFAULT_PROTOCOL` | ثابت |
| `هابيباس_كونيكتيون_افتراضي_ترانسبورت` | `happybase.connection.DEFAULT_TRANSPORT` | ثابت |
| `هابيباس_كونيكتيون_افتراضي_كومبات` | `happybase.connection.DEFAULT_COMPAT` | ثابت |
