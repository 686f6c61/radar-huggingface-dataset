# unintellect/kavach-v1

## Resumen

Kavach v1 es un modelo de clasificación de tokens (token-classification) desarrollado por unintellect, especializado en la detección y redacción de información personal identificable (PII) en textos de India. Está construido sobre ai4bharat/IndicBERTv2-MLM-only, un encoder BERT multilingüe de 277.505.351 parámetros, y cubre 22 lenguas programadas de India, inglés, hinglish y texto romanizado, incluyendo números escritos o deletreados.

El modelo resuelve un problema concreto de cumplimiento normativo: la identificación y anonimización de datos personales en documentos indios conforme al marco DPDP (Digital Personal Data Protection). Detecta 27 etiquetas agrupadas en categorías como identificadores nacionales (AADHAAR, PAN, VOTER_ID, PASSPORT), datos bancarios (BANK_ACCOUNT, IFSC, UPI_ID), contacto, fechas, importes y secretos (OTP, PIN, CVV).

Es relevante porque combina cobertura multilingüe amplia con un rendimiento competitivo: obtiene un F1 de 94,7 en las 14 etiquetas principales del benchmark IndicPIIDetX y un 89,5 en las 27 etiquetas, superando a alternativas específicas para PII india y a soluciones genéricas como Microsoft Presidio en sus pruebas internas. Se distribuye con licencia Apache 2.0 y en formatos safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base ai4bharat/IndicBERTv2-MLM-only |
| Parametros totales | 277.505.351 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX 8-bit (full precision y 8-bit ONNX) |
| Idiomas soportados | en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur (22 lenguas programadas de India, inglés, hinglish y romanizado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | token-classification |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

Kavach v1 es un modelo encoder basado en BERT, derivado de IndicBERTv2-MLM-only de AI4Bharat (licencia MIT). Se emplea para etiquetado de secuencias (NER) con 27 etiquetas de PII agrupadas en persona y contacto, fechas e importes, identificadores nacionales, banca y pagos, números de registro, datos digitales y organizaciones. El modelo se publica en safetensors y ONNX, con una variante cuantizada a 8 bits para despliegue.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que dispone de pruebas internas con ejemplos generados de la misma forma que los datos de entrenamiento y mantenidos fuera de él, lo que sugiere un pipeline de generación sintética de datos, aunque no se especifica el volumen ni la metodología exacta.

## Capacidades

- Detección de PII en 27 etiquetas: PERSON, PHONE, EMAIL, ADDRESS, USERNAME, AGE, RELIGION, DATE_OF_BIRTH, PERSONAL_DATE, DATE, PERSONAL_AMOUNT, AMOUNT, CREDIT_SCORE, AADHAAR, PAN, TAX_ID (GSTIN y TAN), VOTER_ID, PASSPORT, PASSPORT_MRZ, DRIVING_LICENSE, VEHICLE_REG, RATION_CARD, NATIONAL_ID (ABHA, APAAR, UAN), BANK_ACCOUNT, IFSC, UPI_ID, PAYMENT_CARD, CARD_EXPIRY, REFERENCE_ID, SECRET (OTP, PIN, password, CVV), URL, IP_ADDRESS, DEVICE_ID, GPS y ORGANIZATION.
- Cobertura multilingüe: 22 lenguas programadas de India, inglés, hinglish y texto romanizado, además de números escritos o deletreados.
- Redacción configurable mediante la librería `pii_redact`: modos `tag`, `partial`, `full` y `keep` por etiqueta, con opciones `keep_last`, `keep_first` y `mask_char` para enmascaramiento parcial, y umbral `min_score` ajustable (por defecto 0,8).
- Función `restore` para reconstruir el texto original a partir del mapeo de máscaras.
- Salida estructurada con `redacted`, `entities` (label, start, end, text, score, mask, mode) y `mapping`.
- Uso directo con `transformers` (pipeline token-classification) sin la librería de redacción, obteniendo solo las detecciones.
- No dispone de tool calling, function calling, capacidades de agente ni visión/audio; es un modelo exclusivamente de etiquetado de tokens.

## Casos de uso

- Cumplimiento DPDP en atención al cliente: procesar transcripciones o correos de soporte para anonimizar AADHAAR, PAN, teléfonos y direcciones antes de almacenarlos o enviarlos a terceros, con restauración posterior mediante `restore` si se necesita el dato original.
- Anonimización de historiales clínicos: redactar nombres, identificadores nacionales y datos de contacto en registros médicos multilingües (hindi, tamil, bengalí, etc.) manteniendo visibles fechas e importes por defecto, o enmascarándolos con `mode: tag`.
- Procesamiento de documentos financieros: detectar cuentas bancarias, IFSC, UPI y tarjetas en extractos y facturas antes de compartirlos con equipos de análisis o modelos externos.
- Enmascaramiento parcial para verificación: usar `mode: partial` con `keep_last: 4` en AADHAAR o tarjetas para que un operador pueda confirmar identidad sin exponer el número completo.
- Protección de secretos en logs: detectar OTP, PIN, contraseñas y CVV en registros de aplicaciones o chats para evitar su persistencia en sistemas de observabilidad.
- Redacción de currículums y candidaturas: anonimizar nombres, correos, teléfonos y direcciones en CV en hinglish o inglés antes de enviarlos a evaluadores, manteniendo fechas e importes si se desea.
- Preprocesamiento para entrenamiento de modelos: limpiar datasets de texto en lenguas indias de PII antes de usarlos en ajuste fino o evaluación.

## Benchmarks y rendimiento

Resultados en el test split de IndicPIIDetX (8.028 documentos), con la regla del benchmark (misma etiqueta), solo salida del modelo sin código de enmascaramiento:

| Modelo | Etiquetas evaluadas | Precision | Recall | F1 |
|---|---|---:|---:|---:|
| Kavach v1 | 14 core | 94,2 | 95,3 | 94,7 |
| cbx-indic-pii-extractor-58M | 14 core | 93,8 | 91,3 | 92,5 |
| Kavach v1 | all 27 | 86,7 | 92,5 | 89,5 |
| cbx-indic-pii-extractor-58M | all 27 | 89,1 | 89,3 | 89,2 |

Pruebas internas del autor (ejemplos held-out generados igual que los datos de entrenamiento, sin umbral de confianza):

| Modelo | Score |
|---|---:|
| Claude Sonnet 5.5 | 97,6 |
| Kavach v1 | 97,2 |
| openai/privacy-filter | 76,0 |
| altslate-base | 72,6 |
| chitragupta-indic | 59,6 |
| cbx-indic-58M | 55,4 |
| Microsoft Presidio | 36,6 |

Tiempos de procesamiento por texto en un núcleo:

| Caracteres | Full precision | 8-bit ONNX |
|---:|---:|---:|
| 200 | 31 ms | 33 ms |
| 1.000 | 45 ms | 69 ms |
| 2.000 | 110 ms | 163 ms |
| 5.000 | 264 ms | 408 ms |
| 10.000 | 535 ms | 833 ms |
| 20.000 | 1,09 s | 1,69 s |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 277,5 millones de parámetros, por lo que en precisión completa (fp32) requiere aproximadamente 1,1 GB de pesos, y en fp16 alrededor de 0,55 GB. La variante ONNX 8-bit ocupa en torno a 0,28 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con los tiempos indicados (31 ms para 200 caracteres, 1,09 s para 20.000 caracteres en un núcleo). En GPU, cualquier tarjeta consumer como RTX 3060, RTX 4060 o RTX 4090 es más que suficiente.
- Cabe en cualquier GPU consumer y también en CPU sin problemas de memoria.
- Opciones de despliegue: `transformers` (pipeline token-classification), ONNX Runtime (variante 8-bit), y la librería `pii_redact` del autor. No se mencionan integraciones con vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia y throughput: los tiempos por texto se detallan en la tabla de benchmarks; para textos de 5.000 caracteres se sitúa en 264 ms en precisión completa y 408 ms en 8-bit ONNX en un solo núcleo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (14 core, IndicPIIDetX) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kavach v1 | 277,5 M | no disponible | 94,7 | Apache 2.0 | Hugging Face |
| cbx-indic-pii-extractor-58M | 58 M | no disponible | 92,5 | no disponible | Hugging Face |
| Microsoft Presidio | no disponible | no disponible | no disponible (36,6 en pruebas del autor) | no disponible | open source |
| openai/privacy-filter | no disponible | no disponible | no disponible (76,0 en pruebas del autor) | no disponible | no disponible |

Kavach v1 es el de mayor tamaño de los comparados y obtiene el mejor F1 en las 14 etiquetas principales de IndicPIIDetX. Frente a cbx-indic-pii-extractor-58M, mejora el F1 en 2,2 puntos en las etiquetas core y en 0,3 puntos en las 27 etiquetas, a costa de un modelo cuatro veces más grande. En las pruebas internas del autor supera ampliamente a Presidio, openai/privacy-filter y chitragupta-indic.

## Limitaciones y advertencias

- Omite algunos elementos, especialmente nombres y organizaciones; es necesario revisar la salida en escenarios donde el enmascaramiento deba ser completo.
- Puede marcar como personales elementos que no lo son, como códigos de producto (falsos positivos).
- Un CVV puede recibir la etiqueta equivocada; si se clasifica como importe, permanece visible por defecto.
- No detecta condiciones de salud.
- Por defecto, fechas, importes y edades permanecen visibles; hay que configurar `mode: tag` para ocultarlos.
- El mapeo de restauración contiene los datos personales originales y debe mantenerse del lado del usuario.
- La longitud máxima de contexto no está especificada en la información disponible.
- Aunque la licencia es Apache 2.0, el modelo base IndicBERTv2-MLM-only es MIT y su aviso debe conservarse (archivo NOTICE).

## Enlaces

- Hugging Face: https://huggingface.co/unintellect/kavach-v1
- Página de producto: https://unintellect.com/kavach
- Modelo base: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Dataset de benchmark: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Licencia: https://huggingface.co/unintellect/kavach-v1/blob/main/LICENSE
- Aviso de licencia del modelo base: https://huggingface.co/unintellect/kavach-v1/blob/main/NOTICE
