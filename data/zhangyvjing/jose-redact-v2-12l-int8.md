# zhangyvjing/jose-redact-v2-12l-int8

## Resumen

JOSE-Redact v2 es un modelo de clasificación de tokens (token classification) desarrollado por el usuario zhangyvjing, especializado en detectar y enmascarar información personal identificable (PII) en chino, inglés y código fuente. Se presenta como un modelo de 38,93 millones de parámetros exportado a un único archivo ONNX cuantizado a INT8 de 40,5 MB, derivado del modelo base intfloat/multilingual-e5-small (471 MB en FP32). Su propuesta principal es ofrecer redacción de PII en CPU, sin GPU ni PyTorch, con solo tres dependencias: onnxruntime, tokenizers y numpy.

El modelo resuelve un problema concreto de privacidad en pipelines de datos y agentes de código: enmascarar entidades sensibles antes de enviar texto a servicios externos (LLMs, APIs) y permitir su restauración posterior mediante un vault HMAC. Emplea un esquema de etiquetado BIOES con 33 etiquetas (O más 8 tipos de entidad con prefijos B/I/E/S) y decodificación con Viterbi restringido para evitar transiciones ilegales.

Es relevante porque compite con modelos de 141M y 278M parámetros en benchmarks de detección de PII, con un macro-F1 de 0,880 en nueve suites y 2.454 muestras, y porque incluye una capa determinista de reglas (regex y checksums) para claves de API, identificadores y tarjetas, además de un walker JSON que solo procesa hojas. El repositorio ocupa 0,1 GB y el modelo se distribuye bajo licencia "other".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de intfloat/multilingual-e5-small, 12 capas) |
| Parámetros totales | 38,93M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana deslizante en runtime; el modelo base e5-small soporta hasta 512 tokens) |
| Tipos de cuantización | INT8 (cuantización consciente del entrenamiento, QAT) |
| Idiomas soportados | Chino (zh), inglés (en) y código fuente (code) |
| Licencia | other |
| Formato de pesos | ONNX (archivo único de 40,5 MB); tokenizer.json (17 MB) y remapper JSON obligatorio |
| Tamaño del repositorio | 0,1 GB |
| Pipeline | token-classification |
| Librería | onnxruntime |
| Modelo base | intfloat/multilingual-e5-small |
| Entrada | input_ids y attention_mask (int64), eje seq dinámico |
| Salida | bioes_logits [batch, seq, 33] |
| Etiquetas | 33 BIOES (O + 8 tipos de entidad × B/I/E/S) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas derivado de intfloat/multilingual-e5-small, adaptado a clasificación de tokens con 33 etiquetas BIOES. La salida se decodifica mediante Viterbi restringido que prohíbe transiciones ilegales como O→I-X o B-X→E-Y. El runtime implementa ventanas deslizantes, fusión de capas y un remapper de vocabulario obligatorio: el tokenizer fue podado quirúrgicamente, por lo que los IDs originales de e5 no funcionan y se requiere el archivo jose_redact_v2_12L_remapper.json con una LUT de 45k entradas.

El entrenamiento utilizó los datasets nvidia/Nemotron-PII y ai4privacy/pii-masking-300k, según los metadatos de la model card. Se aplicó cuantización consciente del entrenamiento (QAT) para obtener el archivo INT8 de 40,5 MB frente a los 471 MB del modelo base en FP32. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Como innovación destacable, el sistema combina la capa neuronal con una capa determinista de reglas (regex y checksums) para claves de API, identificadores y tarjetas, y un vault HMAC que permite restaurar los placeholders tras el procesamiento.

## Capacidades

- Detección y enmascaramiento de PII en chino, inglés y código fuente.
- 8 tipos de entidad con esquema BIOES: PERSON (nombres chinos e ingleses), ORG_PRIVATE (organizaciones no públicas), CONTACT (teléfonos, correos), y otros tipos no detallados en la información disponible.
- Decodificación con Viterbi restringido para garantizar secuencias de etiquetas válidas.
- Capa determinista de reglas para claves de API, identificadores y tarjetas mediante regex y checksums.
- Walker JSON que solo procesa hojas, preservando la estructura del payload.
- Vault HMAC para restaurar placeholders al texto original (restore-vault).
- Modos de operación "doc" y "chat" para documentos y diálogos de agente.
- Soporte de JSON en modo chat para payloads de agentes de código.
- Ejecución en CPU con onnxruntime, tokenizers y numpy, sin PyTorch ni GPU.
- CLI, interfaz web con REST API (/api/redact) y uso como librería Python.
- No se menciona soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso

- Redacción previa a LLM externo: el modelo enmascara PII en documentos o diálogos antes de enviarlos a una API de terceros, y el vault HMAC permite restaurar la respuesta. Es adecuado por su latencia de 3,1 ms en texto corto y 132 ms en un documento de 2,9k caracteres en CPU Apple M3.
- Procesamiento de contratos y documentos del sector público: con el modo "doc" y un span-overlap F1 de 0,938 en redact_doc_v1, puede anonimizar nombres, organizaciones y contactos en contratos y expedientes de RRHH o finanzas.
- Diálogos de agentes de código: con el modo "chat" y el walker JSON de solo hojas, enmascara PII en payloads Go/Python/TS sin corromper el código, con una tasa de código corrupto del 0,0% según la model card.
- Enmascaramiento en dispositivos edge sin GPU: el archivo ONNX INT8 de 40,5 MB cabe en entornos con CPU y solo tres dependencias, lo que permite desplegarlo en portátiles, contenedores ligeros o entornos sin Docker.
- Integración en pipelines de datos y ETL: como librería Python (JoseRedactOnnxEngine) con intra_op_threads configurable, puede insertarse en procesos de limpieza de datos para anonimizar antes del almacenamiento o del entrenamiento.
- Servicio REST de redacción: la interfaz web con endpoint /api/redact permite exponer la redacción como microservicio interno para equipos que envían texto a modelos externos.
- Protección de secretos en logs y configuraciones: la capa determinista de reglas detecta claves de API e identificadores por regex y checksums, útil para sanear logs antes de su análisis.

## Benchmarks y rendimiento

La model card publica resultados en nueve suites externas con 2.454 muestras reales y seis modelos, usando span-overlap F1 agnóstico de etiqueta (mayor es mejor); el macro promedia las nueve suites y puntúa clean_oss_code como 1 − corrupted_rate.

| Modelo (parámetros) | Macro | pii_bench_zh | nemotron_pii | ai4privacy | redaction_bench | tab_echr | Código corrupto |
|---|---:|---:|---:|---:|---:|---:|---:|
| JOSE-Redact v2 (38,9M) | 0,880 | 0,979 | 0,955 | 0,803 | 0,633 | 0,864 | 0,0% |
| Horizon-Labs/pii-redactor-small (141M) | 0,847 | 0,992 | 0,915 | 0,832 | 0,656 | 0,672 | 3,3% |
| CheezOne/pii-detector-cjk-small (141M) | 0,814 | 0,991 | 0,776 | 0,802 | 0,670 | 0,768 | 6,0% |
| iiiorg/piiranha-v1 mDeBERTa (278M) | 0,653 | 0,686 | 0,613 | 0,980 | 0,545 | 0,372 | 4,3% |
| Baseline solo regex (estilo Magpie/Sakura) | 0,395 | 0,571 | 0,160 | 0,184 | 0,185 | 0,000 | 0,0% |

Benchmarks internos con fecha congelada (80 + 80 muestras; exact-match F1 exige límites y etiquetas idénticos):

| Benchmark | exact F1 | span-overlap F1 | Leakage ↓ | Tasa de falsos positivos sin PII ↓ |
|---|---:|---:|---:|---:|
| redact_doc_v1 (contratos, sector público, RRHH/finanzas) | 0,823 | 0,938 | 3,5% | 3,2% |
| redact_chat_v1 (diálogo de agente, payloads Go/Python/TS) | 0,822 | 0,926 | 0,4% | 2,4% |

Latencia en CPU Apple M3: 3,1 ms para texto corto en chino y 132 ms para un documento de 2,9k caracteres. La model card indica cinco primeros puestos, un segundo y tres terceros; los rivales ganan donde fueron entrenados con la misma distribución (piiranha en ai4privacy: 0,980).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU); el archivo ONNX INT8 ocupa 40,5 MB y el tokenizer 17 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU con onnxruntime. No se documenta ejecución en GPU.
- Cabe en cualquier CPU consumer; la model card reporta latencias en Apple M3 (3,1 ms texto corto, 132 ms documento de 2,9k caracteres).
- Opciones de despliegue: onnxruntime + tokenizers + numpy (sin PyTorch ni Transformers); CLI (jose-redact), interfaz web con REST API (jose-redact-web) y uso como librería Python (JoseRedactOnnxEngine). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias de referencia en Apple M3; throughput no disponible.
- Configuración: intra_op_threads ajustable (ejemplo con 4 hilos).

## Comparativa con modelos similares

| Modelo | Parámetros | Macro F1 | Código corrupto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| JOSE-Redact v2 | 38,9M | 0,880 | 0,0% | other | Hugging Face (ONNX INT8) |
| Horizon-Labs/pii-redactor-small | 141M | 0,847 | 3,3% | no disponible | Hugging Face |
| CheezOne/pii-detector-cjk-small | 141M | 0,814 | 6,0% | no disponible | Hugging Face |
| iiiorg/piiranha-v1 (mDeBERTa) | 278M | 0,653 | 4,3% | no disponible | Hugging Face |
| Baseline solo regex | no aplica | 0,395 | 0,0% | no aplica | no aplica |

JOSE-Redact v2 lidera el macro promedio con menos de un tercio de los parámetros de los rivales de 141M y sin corromper código. piiranha-v1 obtiene 0,980 en ai4privacy frente a 0,803 de JOSE-Redact v2, pero cae a 0,372 en tab_echr y 0,653 de macro.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es necesario revisar el archivo de licencia del repositorio antes de un uso comercial.
- El remapper de vocabulario (jose_redact_v2_12L_remapper.json) es obligatorio; sin él, los IDs del tokenizer e5 original no funcionan.
- El Hub no preserva el bit de ejecución de los scripts; hay que ejecutar chmod +x setup.sh jose-redact jose-redact-web antes de usarlos.
- Idiomas limitados a chino, inglés y código; no se documenta soporte para español ni otros idiomas.
- La model card no detalla todos los 8 tipos de entidad ni el número de tokens de entrenamiento.
- Riesgo de fuga (leakage) del 3,5% en redact_doc_v1 y tasa de falsos positivos del 3,2% en documentos sin PII; en redact_chat_v1, leakage del 0,4% y falsos positivos del 2,4%.
- Los benchmarks son en parte internos y con fecha congelada (80 + 80 muestras), lo que limita su comparabilidad externa.
- El modelo se distribuye como token-classification; no genera texto ni razona, solo etiqueta spans.
- No se documenta ejecución en GPU ni soporte de tool calling o agentes.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/zhangyvjing/jose-redact-v2-12l-int8
- Repositorio GitHub (CLI, web UI, ejemplos, docs en inglés y chino): https://github.com/Vist233/jose-redact
- Guía de uso en chino: USAGE.zh.md (en el repositorio de Hugging Face)
- Model card en chino: README.zh.md (en el repositorio de Hugging Face)
- Modelo base: intfloat/multilingual-e5-small
- Datasets: nvidia/Nemotron-PII y ai4privacy/pii-masking-300k
