# ngtongsheng/rredact

## Resumen

rredact (conocido anteriormente como pii-sense) es un modelo de clasificación de tokens especializado en detección de información personal (PII, *personally identifiable information*) en texto. Lo desarrolla el usuario independiente ngtongsheng y se distribuye en formato ONNX, con un tamaño de repositorio de 1,3 GB, sobre el modelo base jhu-clsp/mmBERT-base. Su función es identificar entidades sensibles como nombres, direcciones, números de teléfono, tarjetas de crédito, contraseñas o identificadores nacionales (entre otros) en cinco idiomas: inglés, malayo, chino mandarín, cantonés y tailandés.

El modelo resuelve el problema de la redacción previa de datos antes de compartir o procesar texto: puede usarse como preprocesado en pipelines de anonimización, cumplimiento normativo (GDPR, PIPL, PDPA) o filtrado de datos para entrenamiento. Su diseño está orientado a ejecución local en CPU, sin dependencias de PyTorch, mediante ONNX Runtime, lo que facilita el despliegue en entornos con restricciones de privacidad o sin acceso a red.

Su relevancia actual radica en dos factores: cubre idiomas asiáticos habitualmente ausentes en filtros PII occidentales (malayo, cantonés, tailandés, chino) y ofrece una evaluación comparativa frente a GLiNER2-PII y OpenAI Privacy Filter con métricas estrictas de F1 y recall. No obstante, el propio autor advierte que los resultados pueden estar sobreestimados por solapamiento de fuentes entre entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base mmBERT-base) |
| Parametros totales | no disponible (modelo base mmBERT-base; tamaño ONNX fp32 de 1,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica en fp32; no se listan cuantizaciones alternativas) |
| Idiomas soportados | en, ms, zh, yue, th |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, fp32, ~1,2 GB) + tokenizer.json (~34 MB) |

## Arquitectura y entrenamiento

rredact se construye mediante *fine-tuning* sobre jhu-clsp/mmBERT-base, un modelo de la familia ModernBERT orientado a cobertura multilingüe. La tarea es de clasificación de tokens (token-classification) con 20 etiquetas: PERSON, EMAIL, PHONE, ADDRESS, DATE_OF_BIRTH, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, URL, USERNAME, PASSWORD, PASSPORT, DRIVER_LICENSE, TAX_ID, VEHICLE_PLATE, MY_NRIC, HKID, CN_RESIDENT_ID, TH_NATIONAL_ID y NATIONAL_ID_OTHER. Los nombres de empresa no se consideran PII en este esquema.

El entrenamiento combina siete conjuntos de datos públicos y sintéticos: ai4privacy/pii-masking-openpii-1.5m, nvidia/Nemotron-PII, gretelai/synthetic_pii_finance_multilingual, Wismut/nym-pii-multilingual-data, CheezOne/pii-synthetic-chinese-japanese-korean-english, pythainlp/thainer-corpus-v2.2 y DuckerMaster/Thai-PII-Synthetic. El autor indica que se eliminaron filas de entrenamiento cuyo texto coincidía con filas de test para evitar fugas directas. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO, dado que se trata de una tarea supervisada de etiquetado y no de generación.

La inferencia se realiza exclusivamente vía ONNX Runtime (sin PyTorch), con un paquete Python que expone tres comandos: `check` (detección binaria), `extract` (lista JSON con etiqueta, texto, inicio, fin y score) y `redact` (sustitución de cada hallazgo por su etiqueta, por ejemplo `[PERSON]`). El proceso es completamente local, sin envío de datos por red.

## Capacidades

- Detección de 20 tipos de PII en texto plano UTF-8: nombres, correos, teléfonos, direcciones, fecha de nacimiento, tarjetas, cuentas bancarias, IP, URL, usuario, contraseñas/API keys, pasaporte, carnet de conducir, número fiscal, matrícula, identificadores nacionales (Malasia, Hong Kong, China continental, Tailandia y otros).
- Salida estructurada en JSON con etiqueta, texto, offsets de inicio y fin, y puntuación de confianza.
- Modo de redacción que sustituye cada hallazgo por su etiqueta entre corchetes.
- Modo de comprobación binaria (`check`) con códigos de salida 0 (limpio) y 1 (PII detectada); errores devuelven 2.
- Multilingüe en inglés, malayo, chino mandarín, cantonés y tailandés (entrada y etiquetas); se ha entrenado con datasets para esos idiomas.
- Ejecución local en CPU con ONNX Runtime, sin PyTorch ni conexión a red.
- No se documentan capacidades de tool calling, agentes, generación de texto, visión o audio: no es un modelo generativo.

## Casos de uso

- Anonimización previa en pipelines de entrenamiento: procesar corpus multilingües (malayo, cantonés, tailandés, chino) antes de entrenar modelos o publicar datasets, sustituyendo hallazgos por etiquetas como `[PERSON]` o `[PHONE]`.
- Cumplimiento normativo en documentos de usuario: ejecutar `check` sobre mensajes o formularios para verificar si contienen PII antes de almacenarlos o reenviarlos.
- Redacción de textos en atención al cliente: filtrar conversaciones multi-turno para eliminar teléfonos, correos y direcciones antes de pasarlas a un analista o a un sistema downstream.
- Filtrado de PII en logs y registros de aplicaciones: detectar IP, credenciales, API keys o tokens de acceso mediante la etiqueta PASSWORD antes de exportar logs a sistemas de observabilidad.
- Apoyo a cumplimiento en finanzas: identificar números de cuenta, tarjetas, IBAN o identificadores fiscales en comunicaciones o extractos, usando los datos sintéticos financieros con los que se entrenó.
- Redacción de datos para investigación: en estudios que manejen textos de usuarios asiáticos, sustituir nombres, identificadores nacionales o fechas de nacimiento antes de compartir con terceros.
- Preprocesado local en entornos con restricciones de privacidad: ejecutar en CPU sin enviar texto a ningún servicio externo, apto para entornos sanitarios, legales o gubernamentales con soberanía de datos.

## Benchmarks y rendimiento

Puntuaciones estrictas (solo cuenta un hallazgo si inicio, fin y etiqueta coinciden). Comparación con GLiNER2-PII (`fastino/gliner2-privacy-filter-PII-multi`) y OpenAI Privacy Filter (`openai/privacy-filter`) sobre los mismos documentos:

| Modelo | F1 en benchmarks públicos | Recall en benchmarks públicos | F1 con gold propio | Recall con gold propio |
|---|---:|---:|---:|---:|
| **rredact** | **0,757** | **0,929** | **0,872** | **0,962** |
| GLiNER2-PII | 0,512 | 0,636 | 0,559 | 0,626 |
| OpenAI Privacy Filter | 0,395 | 0,446 | 0,364 | 0,402 |

Los benchmarks públicos son la media de tres conjuntos: ai4privacy, PIIBench y SPY. El "gold propio" añade conjuntos propios de malayo, cantonés y tailandés (199, 198 y 198 textos respectivamente).

Resultados en SPY, el único test sin fuente compartida con el entrenamiento:

| Modelo | F1 en SPY | Recall en SPY |
|---|---:|---:|
| rredact | 0,526 | 0,971 |
| GLiNER2-PII | 0,400 | 0,699 |
| OpenAI Privacy Filter | 0,386 | 0,639 |

Advertencias del autor sobre estas cifras: ai4privacy corresponde al split de validación de OpenPII 1.5m (fuente compartida con el entrenamiento); en PIIBench, 1.272 de 1.480 spans (86 %) provienen de Nemotron-PII y Gretel, usados en entrenamiento; y el gold propio procede del mismo generador que los datos de entrenamiento. Solo SPY está libre de este solapamiento. El autor indica que está preparando un nuevo test sin fuente compartida. No se han publicado resultados de benchmarks para MMLU, HumanEval o GSM8K, dado que no aplican a una tarea de etiquetado de tokens.

## Requisitos de hardware

- VRAM estimada: no disponible en cifras específicas; el modelo ONNX en fp32 pesa unos 1,2 GB, más ~34 MB del tokenizador, por lo que la memoria de trabajo será del orden de 1,5-2 GB.
- Ejecución en CPU: sí, es el modo previsto por el autor (ONNX Runtime, sin PyTorch). Cabe en equipos de escritorio convencionales.
- GPUs recomendadas: no disponible (no se documentan GPU específicas; no requiere GPU dedicada para inferencia básica).
- Capacidad en GPU de consumo: por tamaño (1,2 GB en fp32) cabría en GPU de consumo como RTX 3060 o superiores si se usa una build ONNX con ejecución CUDA, aunque el autor no lo valida.
- Despliegue: paquete Python propio (`pii_sense-0.1.0-py3-none-any.whl`) con CLI (`pii-sense check/extract/redact`), ONNX Runtime, numpy, pydantic y tokenizers. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 público | Recall público | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rredact | no disponible (base mmBERT-base, ~1,2 GB ONNX) | no disponible | 0,757 (SPY: 0,526) | 0,929 (SPY: 0,971) | Apache-2.0 | HF `ngtongsheng/rredact` |
| GLiNER2-PII | no disponible | no disponible | 0,512 (SPY: 0,400) | 0,636 (SPY: 0,699) | no disponible | HF `fastino/gliner2-privacy-filter-PII-multi` |
| OpenAI Privacy Filter | no disponible | no disponible | 0,395 (SPY: 0,386) | 0,446 (SPY: 0,639) | no disponible | HF `openai/privacy-filter` |

La comparativa se limita a los dos modelos que el autor evaluó. El autor explícitamente advierte que existen modelos más fuertes que no han sido comparados, y que estos resultados no deben considerarse concluyentes hasta que esté disponible el test sin fuente compartida.

## Limitaciones y advertencias

- No detecta todo el PII: el autor indica explícitamente que no debe usarse como única salvaguarda.
- Sobreestimación de métricas por solapamiento de fuentes: ai4privacy y PIIBench comparten fuente con entrenamiento; el "gold propio" proviene del mismo generador. Solo SPY está libre, y su F1 cae a 0,526 (aunque el recall en SPY sube a 0,971).
- Cobertura limitada de idiomas: cinco idiomas (en, ms, zh, yue, th); no cubre japonés ni coreano pese a que el dataset CheezOne incluye esos idiomas.
- No procesa Word ni PDF: solo texto plano UTF-8; formatos binarios deben convertirse antes.
- No detecta nombres de empresa como PII; si el caso de uso requiere, hay que complementar con otro filtro.
- Precisión en textos con una sola entidad: SPY etiqueta una persona por texto, por lo que encontrar a todos perjudica la precisión en ese tipo de entrada.
- Compatibilidad Windows: el autor advierte de que PowerShell 5.1 convierte texto no inglés en `?` al usar pipes; pasar ficheros en su lugar.
- Código de salida: los errores devuelven 2 y deben tratarse como "no verificable", nunca como limpio.
- Riesgo de falsos positivos en PII con alta entropía (contraseñas, tokens, números largos): el esquema incluye etiquetas como PASSWORD o CREDIT_CARD, lo que hace plausible clasificar cadenas similares con falsos positivos; no se publican tasas específicas de FP.
- Licencia Apache-2.0 permisiva, compatible con uso comercial y redistribución; no obstante, el autor no ofrece garantías de exactitud.
- Documentación escasa: no se informan longitud de contexto, parámetros exactos, cuantizaciones, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngtongsheng/rredact
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Comparativa GLiNER2-PII: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Comparativa OpenAI Privacy Filter: https://huggingface.co/openai/privacy-filter
- Dataset ai4privacy/pii-masking-openpii-1.5m: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Wismut/nym-pii-multilingual-data: https://huggingface.co/datasets/Wismut/nym-pii-multilingual-data
- Dataset CheezOne/pii-synthetic-chinese-japanese-korean-english: https://huggingface.co/datasets/CheezOne/pii-synthetic-chinese-japanese-korean-english
- Dataset pythainlp/thainer-corpus-v2.2: https://huggingface.co/datasets/pythainlp/thainer-corpus-v2.2
- Dataset DuckerMaster/Thai-PII-Synthetic: https://huggingface.co/datasets/DuckerMaster/Thai-PII-Synthetic
