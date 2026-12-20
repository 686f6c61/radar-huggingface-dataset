# unintellect/kavach-v1

## Resumen

Kavach v1 es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) en texto indio e indic. Lo desarrolla unintellect y se distribuye bajo licencia Apache 2.0. Está afinado a partir de ai4bharat/IndicBERTv2-MLM-only, un modelo BERT multilingüe de AI4Bharat, y cuenta con 277.505.351 parámetros en precisión completa.

El modelo cubre 22 lenguas programadas de la India, inglés, Hinglish y texto romanizado, además de números escritos o deletreados. Detecta 27 etiquetas agrupadas en categorías como identificadores nacionales (AADHAAR, PAN, VOTER_ID, PASSPORT), datos bancarios (BANK_ACCOUNT, IFSC, UPI_ID), contacto (PERSON, PHONE, EMAIL, ADDRESS), fechas, importes y secretos (OTP, PIN, CVV), entre otras.

Su relevancia actual radica en el cumplimiento del marco normativo indio de protección de datos (DPDP) y en la escasez de herramientas específicas para PII india e indic. El autor reporta un F1 de 94,7 en las 14 etiquetas core del benchmark IndicPIIDetX, por encima de alternativas como cbx-indic-pii-extractor-58M (92,5) y Microsoft Presidio (36,6 en su propia evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), fine-tune de IndicBERTv2-MLM-only |
| Parametros totales | 277.505.351 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo BERT; la model card menciona stride=128 en el pipeline, sin longitud máxima explícita) |
| Tipos de cuantizacion | ONNX 8-bit; precisión completa (safetensors) |
| Idiomas soportados | en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur (22 lenguas programadas + inglés; Hinglish y romanizado según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT obtenido por fine-tuning de ai4bharat/IndicBERTv2-MLM-only (MIT) para la tarea de token classification (NER de PII). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card no detalla el proceso de entrenamiento.

La innovación destacable no está en la arquitectura sino en la cobertura: 27 etiquetas de PII adaptadas al contexto indio (AADHAAR, PAN, VOTER_ID, IFSC, UPI_ID, GSTIN/TAN como TAX_ID, ABHA/APAAR/UAN como NATIONAL_ID, etc.), soporte de Hinglish y texto romanizado, y detección de números escritos o deletreados. El paquete `pii_redact` que acompaña al modelo añade modos de redacción por etiqueta (`tag`, `partial`, `full`, `keep`) y una función `restore` para recuperar el texto original a partir del mapeo de máscaras.

## Capacidades

- Detección de PII en texto indio e indic con 27 etiquetas agrupadas en persona y contacto, fechas e importes, identificadores nacionales, banca y pagos, números de registro, datos digitales y organizaciones.
- Redacción configurable por etiqueta: modo `tag`, `partial` (con `keep_last`, `keep_first`, `mask_char`), `full` o `keep`.
- Umbral de confianza configurable (`min_score`, por defecto 0,8) y alias de etiquetas.
- Reversión de la redacción mediante `restore` usando el mapeo de máscaras.
- Soporte multilingüe en 22 lenguas programadas de la India más inglés, Hinglish y texto romanizado.
- Detección de números hablados o deletreados.
- Salida compatible con el pipeline `token-classification` de `transformers` (con `aggregation_strategy="simple"` y `stride=128`).
- No incluye tool calling, agentes, visión ni audio.

## Casos de uso

- Cumplimiento del DPDP indio en pipelines de datos: el modelo permite anonimizar documentos antes de almacenarlos o procesarlos, cubriendo identificadores específicos como AADHAAR, PAN y VOTER_ID que las herramientas genéricas no reconocen.
- Redacción de registros de atención al cliente: se puede aplicar sobre transcripciones y tickets para enmascarar nombres, teléfonos, correos y números de pedido (REFERENCE_ID) antes de enviarlos a sistemas de análisis o terceros.
- Anonimización de historiales clínicos o administrativos: con modos `partial` (por ejemplo, conservar los últimos 4 dígitos de un AADHAAR) se mantiene la utilidad analítica del dato sin exponer el identificador completo.
- Procesamiento de documentos financieros: detección de BANK_ACCOUNT, IFSC, UPI_ID, PAYMENT_CARD y CARD_EXPIRY para cumplir requisitos de banca y pagos antes de alimentar modelos o bases de datos.
- Limpieza de datasets de entrenamiento: filtrar PII de corpus en hindi, tamil, bengalí u otras lenguas indic antes de publicar o reutilizar datasets, algo crítico dado el escaso soporte de estas lenguas en herramientas genéricas.
- Enmascarado en formularios y chats en producción: integración como paso previo a LLM o sistemas de registro, con umbral de confianza ajustable para equilibrar falsos positivos y negativos.
- Detección de secretos en texto libre: OTP, PIN, contraseñas y CVV pueden etiquetarse como SECRET para evitar su filtración en logs.

## Benchmarks y rendimiento

Evaluación propia del autor en el test split de IndicPIIDetX (8.028 documentos), según la regla del benchmark (misma etiqueta):

| Modelo | Etiquetas evaluadas | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Kavach v1 | 14 core | 94,2 | 95,3 | 94,7 |
| cbx-indic-pii-extractor-58M | 14 core | 93,8 | 91,3 | 92,5 |
| Kavach v1 | todas (27) | 86,7 | 92,5 | 89,5 |
| cbx-indic-pii-extractor-58M | todas (27) | 89,1 | 89,3 | 89,2 |

Puntuación global reportada por el autor ("Our tests"):

| Modelo | Score |
|---|---:|
| Claude Sonnet 5.5 | 97,6 |
| Kavach v1 | 97,2 |
| openai/privacy-filter | 76,0 |
| altslate-base | 72,6 |
| chitragupta-indic | 59,6 |
| cbx-indic-58M | 55,4 |
| Microsoft Presidio | 36,6 |

Tiempos de procesamiento por texto en un solo núcleo:

| Caracteres | Precisión completa | ONNX 8-bit |
|---:|---:|---:|
| 200 | 31 ms | 33 ms |
| 1.000 | 45 ms | 69 ms |
| 2.000 | 110 ms | 163 ms |
| 5.000 | 264 ms | 408 ms |
| 10.000 | 535 ms | 833 ms |
| 20.000 | 1,09 s | 1,69 s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (277,5 M de parámetros), unos 0,55 GB en fp16 y menos de 0,3 GB en ONNX 8-bit, sin contar el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe con holgura en RTX 3060, RTX 4090, A100, H100 y similares. También es viable en CPU, como reflejan los tiempos del autor (31 ms para 200 caracteres en un solo núcleo).
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime (variante 8-bit), y el paquete `pii_redact` del propio autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder BERT de clasificación).
- Latencia y throughput: según la tabla del autor, entre 31 ms (200 caracteres) y 1,09 s (20.000 caracteres) en precisión completa sobre un núcleo; la variante ONNX 8-bit es algo más lenta en estos datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (14 core, IndicPIIDetX) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kavach v1 | 277,5 M | No disponible | 94,7 | Apache 2.0 | Hugging Face |
| cbx-indic-pii-extractor-58M | 58 M | No disponible | 92,5 | No disponible | Hugging Face |
| openai/privacy-filter | No disponible | No disponible | No disponible (score global 76,0) | No disponible | No disponible |
| Microsoft Presidio | No disponible | No disponible | No disponible (score global 36,6) | No disponible | Open source |

Kavach v1 es el de mayor tamaño y mejor F1 en las etiquetas core del benchmark citado, a costa de un modelo más pesado que cbx-indic-pii-extractor-58M. La comparación con Claude Sonnet 5.5 (97,6) es una evaluación propia del autor, no un benchmark estándar.

## Limitaciones y advertencias

- Falsos positivos: el autor reconoce que a veces marca elementos no personales, como códigos de producto.
- No detecta condiciones de salud.
- El mapeo de máscaras (`mapping`) contiene los datos personales originales; debe mantenerse del lado del usuario y no enviarse a terceros.
- La evaluación de benchmarks procede del propio autor y del dataset IndicPIIDetX; no hay verificación independiente en la información disponible.
- La longitud máxima de contexto no está documentada explícitamente; en textos largos conviene trocear con `stride`.
- El uso comercial está permitido por Apache 2.0, pero debe conservarse el aviso de la licencia MIT del modelo base IndicBERTv2-MLM-only.
- Al ser un modelo basado en BERT, no genera texto ni razona: solo etiqueta tokens; cualquier flujo de anonimización debe integrarlo como componente previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unintellect/kavach-v1
- Página de producto: https://unintellect.com/kavach
- Modelo base: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Dataset de evaluación: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Licencia: https://huggingface.co/unintellect/kavach-v1/blob/main/LICENSE
- Aviso del modelo base: https://huggingface.co/unintellect/kavach-v1/blob/main/NOTICE
