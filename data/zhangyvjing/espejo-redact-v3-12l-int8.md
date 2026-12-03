# zhangyvjing/espejo-redact-v3-12l-int8

## Resumen

Espejo es un modelo de token-classification (detección de entidades nombradas a nivel de token) desarrollado por el usuario zhangyvjing, especializado en la detección de información personal identificable (PII) en chino, inglés y código fuente. Se trata de un modelo pequeño de 38,94 millones de parámetros, derivado de `intfloat/multilingual-e5-small` mediante una reducción de vocabulario sin pérdida de 45k entradas por 384 dimensiones, y exportado como un único fichero ONNX INT8 de 37,8 MB. Sucesor de JOSE-Redact v2, el modelo está diseñado para ejecutarse en CPU con solo `onnxruntime`, `tokenizers` y `numpy`, sin necesidad de PyTorch, Transformers ni GPU.

El modelo se posiciona en un punto de operación orientado a la exhaustividad (recall-first): ante la duda, marca el fragmento para revisión en lugar de dejar que un nombre, teléfono o credencial salga de la máquina. Esta filosofía se materializa en un sesgo de logit de salida de −0,2, un umbral mínimo de puntuación de 0,12 y una calibración Platt con ECE de 0,0625. El pipeline combina etiquetado BIOES con decodificación de Viterbi.

Es relevante ahora porque ofrece una alternativa de muy bajo coste computacional (37,8 MB, ejecutable en CPU) para tareas de redacción y anonimización en entornos de borde, agentes de programación y procesamiento local de datos sensibles, donde el despliegue de modelos de 140-280 MB resulta prohibitivo. La model card reporta métricas de fuga de entidades estrictas del 4,7 % macro en diez suites sensibles, frente al 7,4 % de su predecesor y el 39,5 % del mejor rival no perteneciente a la familia JOSE.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de multilingual-e5-small), token-classification con BIOES y decodificación de Viterbi |
| Parámetros totales | 38,94 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (QAT), exportación ONNX |
| Idiomas soportados | en, zh, code (código fuente) |
| Licencia | other |
| Formato de pesos | ONNX (fichero único INT8 de 37,8 MB) |

## Arquitectura y entrenamiento

Espejo es un transformer encoder de 12 capas derivado de `intfloat/multilingual-e5-small`, con un vocabulario reducido sin pérdida de 45k entradas y dimensión de 384. La salida se decodifica con etiquetado BIOES y alineamiento de Viterbi, y las puntuaciones se calibran con el método de Platt (ECE 0,0625). El modelo se ha cuantizado a INT8 mediante quantisation-aware training (QAT) y se exporta como un único fichero ONNX de 37,8 MB, ejecutable únicamente con `onnxruntime`, `tokenizers` y `numpy`.

Los datos de entrenamiento incluyen los conjuntos `nvidia/Nemotron-PII` y `ai4privacy/pii-masking-300k`, según los metadatos del repositorio. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles. La innovación técnica destacable es la combinación de un vocabulario reducido sin pérdida, cuantización INT8 con QAT y un punto de operación calibrado orientado a recall, todo ello empaquetado en un artefacto de menos de 40 MB apto para CPU.

## Capacidades

- Detección de información personal identificable (PII) en chino, inglés y código fuente.
- Etiquetado a nivel de token con esquema BIOES y decodificación de Viterbi.
- Punto de operación recall-first: sesgo de logit de salida de −0,2 y umbral mínimo de 0,12 para priorizar la marca de fragmentos dudosos.
- Puntuaciones calibradas (Platt, ECE 0,0625) para umbralización fiable.
- Ejecución en CPU con `onnxruntime`, `tokenizers` y `numpy`, sin PyTorch ni GPU.
- Detección de secretos estructurados y credenciales en código fuente.
- Manejo de PII coloquial y mixta en conversaciones.
- Capacidad de mantener entidades públicas sin marcar (suite `public_entities_keep`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Redacción de documentos antes de enviarlos a servicios externos: el modelo detecta nombres, teléfonos y credenciales en texto chino e inglés y permite enmascararlos localmente en CPU, sin que los datos abandonen la máquina, gracias a su artefacto ONNX de 37,8 MB.
- Anonimización de logs de CLI y registros de sistema: la suite `clean_cli_logs_neg` reporta 0,00 falsos positivos por 1k caracteres, lo que lo hace adecuado para filtrar secretos en tuberías de registro sin generar ruido excesivo.
- Protección de datos en agentes de programación: con detección específica en código fuente (suite `positive_in_code`, F1 de 1,000 y fuga del 11,1 %), puede integrarse en asistentes de código para evitar que credenciales o rutas personales se incluyan en peticiones a modelos remotos.
- Cumplimiento normativo en procesamiento de documentos legales: la suite `tab_echr_legal` muestra 25,8 falsos positivos por 1k caracteres, un valor que requiere revisión humana pero que permite un primer filtrado automático de PII en expedientes.
- Preprocesado de datasets de entrenamiento: el modelo puede ejecutarse sobre corpus multilingües para marcar y eliminar PII antes de reutilizar los datos, con una fuga macro del 4,7 % en diez suites sensibles.
- Enmascarado en conversaciones de atención al cliente: la suite `redact_chat_v1` reporta una fuga del 4,0 % y un F1 de 0,949, lo que permite redactar datos personales en transcripciones de chat antes de su almacenamiento o análisis.
- Despliegue en dispositivos de borde sin GPU: al ejecutarse solo con `onnxruntime` y `numpy`, puede incorporarse en aplicaciones de escritorio o móviles para redactar texto antes de su envío a la nube.

## Benchmarks y rendimiento

La model card reporta resultados sobre 16 suites y 7 sistemas, con unas 4.250 muestras, a partir de un único JSON de benchmark (`v3_dual_bench_r2_tuned.json`).

Fuga de entidades estrictas (menor es mejor):

| Suite | Espejo | JOSE v2 | Horizon 141M | CheezOne 140M | Piiranha 280M | AstrLink 37M | Regex |
|---|---:|---:|---:|---:|---:|---:|---:|
| `pii_bench_zh` | 1,7 % | 2,1 % | 9,7 % | 9,8 % | 58,5 % | 22,6 % | 58,0 % |
| `nemotron_pii` | 6,2 % | 5,5 % | 14,7 % | 50,8 % | 60,2 % | 47,7 % | 91,6 % |
| `ai4privacy_400k` | 3,2 % | 2,3 % | 8,8 % | 9,0 % | 3,3 % | 38,5 % | 90,3 % |
| `redaction_bench` | 12,9 % | 9,5 % | 24,1 % | 36,4 % | 59,6 % | 39,0 % | 83,1 % |
| `real_user_chaos` | 2,2 % | 6,5 % | 42,6 % | 47,8 % | 81,8 % | 48,9 % | 61,1 % |
| `redact_doc_v1` | 6,2 % | 8,5 % | 54,8 % | 59,1 % | 78,9 % | 49,8 % | 74,8 % |
| `redact_chat_v1` | 4,0 % | 1,8 % | 40,9 % | 60,0 % | 76,4 % | 46,7 % | 64,4 % |
| `positive_in_code` | 11,1 % | 12,2 % | 49,2 % | 86,7 % | 87,6 % | 18,8 % | 44,4 % |
| `structured_secrets_hard` | 0,0 % | 0,5 % | 82,6 % | 72,0 % | 90,9 % | 42,2 % | 27,2 % |
| `colloquial_mixed_pii` | 0,0 % | 25,1 % | 67,6 % | 72,4 % | 86,4 % | 46,4 % | 92,3 % |
| Macro | 4,7 % | 7,4 % | 39,5 % | 50,4 % | 68,4 % | 40,0 % | 68,7 % |

F1 de solapamiento de spans (mayor es mejor), macro: Espejo 0,920; JOSE v2 0,884; Horizon 141M 0,877; CheezOne 140M 0,859; Piiranha 280M 0,629; AstrLink 37M 0,718; Regex 0,440.

Falsos positivos por 1k caracteres en suites limpias (menor es mejor), macro: Espejo 4,4; JOSE v2 111,8; Horizon 141M 92,0; CheezOne 140M 107,0; Piiranha 280M 21,7; AstrLink 37M 59,6; Regex 0,1.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecución en CPU con `onnxruntime`).
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU compatible con `onnxruntime`.
- Cabe en cualquier equipo consumer: el artefacto INT8 ocupa 37,8 MB y el repositorio completo 0,1 GB.
- Opciones de despliegue: `onnxruntime` junto con `tokenizers` y `numpy`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Fuga macro (10 suites) | F1 macro | Licencia |
|---|---:|---|---|---:|---:|---|
| Espejo | 38,9 M | 37,8 MB INT8 | en, zh, code | 4,7 % | 0,920 | other |
| JOSE-Redact v2 | 38,9 M | 38,9 M | en, zh, code | 7,4 % | 0,884 | other |
| Horizon pii-redactor-small | 141 M | no disponible | no disponible | 39,5 % | 0,877 | no disponible |
| CheezOne pii-detector-cjk-small | 140 M | no disponible | CJK | 50,4 % | 0,859 | no disponible |
| Piiranha v1 | 280 M | no disponible | multilingüe | 68,4 % | 0,629 | no disponible |
| AstrLink guard | 37 M | no disponible | no disponible | 40,0 % | 0,718 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: el punto de operación recall-first incrementa los falsos positivos; en la suite `tab_echr_legal` se observan 25,8 falsos positivos por 1k caracteres, lo que exige revisión humana en dominios legales.
- Limitaciones de contexto: la longitud máxima de contexto no está disponible en la información proporcionada.
- Limitaciones de idioma: solo cubre inglés, chino y código fuente; no se documenta soporte para castellano ni otras lenguas.
- Restricciones de licencia: la licencia es "other"; no se detallan los términos exactos para uso comercial, por lo que debe consultarse el repositorio antes de un despliegue en producción.
- Caveat de producción: el modelo está pensado como filtro de primera pasada con revisión humana, no como sustituto de un sistema de cumplimiento completo; la fuga del 11,1 % en `positive_in_code` implica que parte de los secretos en código puede no detectarse.
- El modelo no soporta tool calling, agentes multi-paso ni modalidades distintas del texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhangyvjing/espejo-redact-v3-12l-int8
- Modelo predecesor JOSE-Redact v2: https://huggingface.co/zhangyvjing/jose-redact-v2-12l-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Horizon pii-redactor-small: https://huggingface.co/Horizon-Labs/pii-redactor-small
- CheezOne pii-detector-cjk-small: https://huggingface.co/CheezOne/pii-detector-cjk-small
- Piiranha v1: https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information
- AstrLink guard: https://huggingface.co/QuantumNous/astrlink-guard
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset ai4privacy/pii-masking-300k: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
