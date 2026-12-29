Last updated: 2026-12-08

# مكتبة redismq للغة APL

مكتبة redismq للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redismq`.

## التثبيت

```
عمار مكتبة تحميل redismq
```

أو من داخل مشروعك:

```apl
استورد redismq
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redismq`، فلازم تكون متسطبة:

```
pip install redismq
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 22، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريديسمق_برودوسير_برودوسير` | `redismq.producer.Producer` | دالة |
| `ريديسمق_برودوسير_برودوسير_أضف_كونفيرميد_ميساج` | `redismq.producer.Producer.addConfirmedMessage` | دالة |
| `ريديسمق_برودوسير_برودوسير_أضف_ونكونفيرميد_ميساج` | `redismq.producer.Producer.addUnconfirmedMessage` | دالة |
| `ريديسمق_برودوسير_برودوسير_جلب_هاندلير` | `redismq.producer.Producer.get_handler` | دالة |
| `ريديسمق_برودوسير_برودوسير_ديستروي` | `redismq.producer.Producer.destroy` | دالة |
| `ريديسمق_برودوسير_كلينت` | `redismq.producer.Client` | دالة |
| `ريديسمق_ديبوجينج_إنشاء_سجل_هاندلير` | `redismq.debugging.create_log_handler` | دالة |
| `ريديسمق_ديبوجينج_تسجيل` | `redismq.debugging.Logging` | دالة |
| `ريديسمق_ديبوجينج_تسجيل_ميتاكلاس` | `redismq.debugging.LoggingMetaclass` | دالة |
| `ريديسمق_ديبوجينج_ديبوجينج` | `redismq.debugging.debugging` | دالة |
| `ريديسمق_كلينت_كلينت` | `redismq.client.Client` | دالة |
| `ريديسمق_كلينت_كلينت_أغلق` | `redismq.client.Client.close` | دالة |
| `ريديسمق_كلينت_كلينت_برودوسير` | `redismq.client.Client.producer` | دالة |
| `ريديسمق_كلينت_كلينت_ديسبوس_برودوسير` | `redismq.client.Client.dispose_producer` | دالة |
| `ريديسمق_كلينت_كلينت_كونسومير` | `redismq.client.Client.consumer` | دالة |
| `ريديسمق_كلينت_كلينت_كونيكت` | `redismq.client.Client.connect` | دالة |
| `ريديسمق_كونسومير_بيلود` | `redismq.consumer.Payload` | دالة |
| `ريديسمق_كونسومير_بيلود_اك` | `redismq.consumer.Payload.ack` | دالة |
| `ريديسمق_كونسومير_كلينت` | `redismq.consumer.Client` | دالة |
| `ريديسمق_كونسومير_كونسومير` | `redismq.consumer.Consumer` | دالة |
| `ريديسمق_كونسومير_كونسومير_اقرأ` | `redismq.consumer.Consumer.read` | دالة |
| `ريديسمق_كونسومير_كونسومير_جلب_ميساج` | `redismq.consumer.Consumer.get_message` | دالة |
| `ريديسمق_برودوسير_TYPE_تشيكينج` | `redismq.producer.TYPE_CHECKING` | ثابت |
| `ريديسمق_برودوسير_ماكسلين` | `redismq.producer.MAXLEN` | ثابت |
| `ريديسمق_برودوسير_مهلة` | `redismq.producer.TIMEOUT` | ثابت |
| `ريديسمق_كلينت_ماكسلين` | `redismq.client.MAXLEN` | ثابت |
| `ريديسمق_كلينت_مهلة` | `redismq.client.TIMEOUT` | ثابت |
| `ريديسمق_كونسومير_TYPE_تشيكينج` | `redismq.consumer.TYPE_CHECKING` | ثابت |
