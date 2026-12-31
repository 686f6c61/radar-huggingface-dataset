# wolframko/privacy-filter-ru-v4-grpo

## Resumen

Privacy Filter RU v4 GRPO es un modelo de clasificación de tokens (token classification) especializado en detección y anonimización de información personal (PII) y secretos en texto. Lo desarrolla el usuario de Hugging Face wolframko como un ajuste fino (finetune) sobre su propio checkpoint `wolframko/privacy-filter-ru-v4`, empleando GRPO a nivel de documento (document-level reinforcement learning) para reducir el número de documentos en los que el filtro deja escapar al menos un fragmento sensible.

El modelo cubre ruso, inglés y francés, con 18 categorías de PII codificadas en etiquetado BIOES (B, I, E, S más O), incluyendo datos bancarios, documentos de identidad, pasaportes, correos, teléfonos, direcciones, personas, direcciones IP y secretos. Su relevancia radica en que ofrece una alternativa local (inferencia en CPU con cuantización Q4_0, ~1,0 GiB de RAM) a los filtros propietarios para pipelines de DLP, redacción automática y cumplimiento de privacidad.

El checkpoint tiene 1.399.512.505 parámetros en pesos según los metadatos del Hub, un repositorio de 2,8 GB y licencia Apache 2.0. La model card reporta mejoras sustanciales en tasa de fuga a nivel de documento frente a `openai/privacy-filter` y `apararti/privacy-filter-ru` en cuatro benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con etiquetado BIOES; la model card menciona MoE en las etiquetas del repositorio y decodificación con Viterbi (sin detalle arquitectónico completo disponible) |
| Parametros totales | 1.399.512.505 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (CPU, ~1,0 GiB de RAM) y BF16 (mencionados en la model card) |
| Idiomas soportados | ru, en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tarea (/pipeline) | token-classification |
| Modelo base | wolframko/privacy-filter-ru-v4 (finetune) |
| Dataset de entrenamiento | wolframko/pii-dataset-2026-v4 |
| Etiquetas | 18 categorías con 4 etiquetas BIOES cada una más O |
| Descargas / likes | 77 descargas, 0 likes (a fecha de actualización) |
| Fecha de creación / actualización | 2026-12-08 / 2026-12-31 |

## Arquitectura y entrenamiento

La model card describe el checkpoint como un ajuste de `wolframko/privacy-filter-ru-v4` mediante GRPO a nivel de documento, una técnica de refuerzo que optimiza directamente la métrica de "documento con al menos un fragmento PII o secreto no detectado". No se detalla el número de tokens de entrenamiento, la composición exacta del dataset `wolframko/pii-dataset-2026-v4` ni el esquema de atención; la etiqueta `moe` figura en los tags del repositorio, pero los parámetros activos no se indican.

La innovación destacada en la model card es la decodificación calibrada con `viterbi_calibration.json`, que permite cambiar el punto de operación sin reentrenamiento: `default` aplica sesgos de transición calibrados para reducir fugas y `low_fp` los reinicia a 0.0. Para inferencia en CPU se menciona Q4_0 (~1,0 GiB de RAM y 0 VRAM de GPU); para `low_fp` se reportan resultados en BF16.

## Capacidades

- Detección de PII y secretos en ruso, inglés y francés con 18 categorías y etiquetado BIOES.
- Categorías explícitas en los benchmarks: `BANK_ACCOUNT`, `BANK_CARD`, `EMAIL`, `GOV_ID`, `ORG_ID`, `PHONE`, `VEHICLE_ID`, `BIRTH_DATE`, `PASSPORT_ID`, `PERSON_FULL`, `PERSON_PARTIAL`, `ADDRESS_FULL`, `LOCATION` (excluida en RedMadRobot según la model card), `IP_ADDR`, `SECRET`, entre otras.
- Redacción automática de datos sensibles en documentos.
- Decodificación configurable: punto de operación calibrado (`default`) o de baja tasa de falsos positivos (`low_fp`).
- Inferencia local sin GPU (CPU con Q4_0).
- Integración con la librería `transformers` (token-classification) y endpoints compatibles.
- Capacidades de tool calling, agentes o multilingüismo general más allá de los idiomas declarados: no disponibles.

## Casos de uso

- Redacción de documentos legales: el modelo puede sustituir nombres, pasaportes y direcciones antes de archivar o compartir expedientes, con un F1 de 99,3% en CastelStudio RU y una tasa de fuga de 2,3%.
- Protección de logs de aplicaciones: detección de `EMAIL`, `PHONE`, `IP_ADDR` y secretos en trazas; la mejora de 95,5 pp en `IP_ADDR` frente a `openai/privacy-filter` lo hace adecuado para logs de infraestructura.
- DLP en entornos sin GPU: con Q4_0 en CPU consume ~1,0 GiB de RAM y 0 VRAM, con latencias de 15,7–44,6 ms por documento, viable para ejecución en servidores modestos o contenedores de borde.
- Limpieza de datasets de ruso/inglés/francés antes de entrenar modelos: detección de PII a nivel de documento con `low_fp` reduce falsos positivos en documentos limpios (FPR de 0,0% en CastelStudio RU y eGemma Secrets en BF16).
- Enmascaramiento de credenciales y secretos en repositorios o bases de conocimiento: la categoría `SECRET` alcanza 96,8% de recall en Hivetrace y 6,3% de tasa de fuga en eGemma Secrets.
- Anonimización para investigación: procesar encuestas o historiales en varios idiomas con un único modelo, sustituyendo los tres pipelines separados por un solo checkpoint.
- Cumplimiento de normativa de protección de datos: repositorio local sin envío a servicios externos y licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Los resultados de la model card (modelo y decodificador sin reglas regex ni postprocesado externo; precisión, recall y F1 "any-span" cuentan como acierto cualquier solapamiento con la referencia):

| Modelo | Punto de operación | Benchmark | F1 | Doc leak | FPR docs limpios |
|---|---|---|---:|---:|---:|
| privacy-filter-ru-v4-grpo | default (calibrado, CPU Q4_0) | CastelStudio RU (260 docs, 1.170 spans) | 99,3% | 2,3% | 2,5% |
| privacy-filter-ru-v4-grpo | default | Hivetrace PII-Bench (1.810 docs, 1.667 spans) | 97,4% | 3,2% | 3,7% |
| privacy-filter-ru-v4-grpo | default | RedMadRobot (2.841 docs, 3.745 spans, excl. LOCATION) | 89,7% | 9,8% | 23,1% |
| privacy-filter-ru-v4-grpo | default | eGemma Secrets (219 docs, 148 spans) | 93,2% | 6,3% | 2,6% |
| privacy-filter-ru-v4-grpo | low_fp (BF16) | CastelStudio RU | 99,1% | 7,7% | 0,0% |
| privacy-filter-ru-v4-grpo | low_fp (BF16) | Hivetrace | 96,6% | 6,4% | 1,6% |
| privacy-filter-ru-v4-grpo | low_fp (BF16) | RedMadRobot | 88,8% | — (16,3% FPR) | — |
| privacy-filter-ru-v4-grpo | low_fp (BF16) | eGemma Secrets | 92,6% | 11,2% | 0,0% |

Comparativa con modelos similares (CPU Q4_0, punto por defecto):

| Modelo | Benchmark | F1 | Doc leak | FPR docs limpios |
|---|---|---:|---:|---:|
| openai/privacy-filter | CastelStudio RU | 96,0% | 5,5% | 52,5% |
| apararti/privacy-filter-ru | CastelStudio RU | 95,7% | 5,9% | 85,0% |
| wolframko/privacy-filter-ru-v4 | CastelStudio RU | 99,1% | 6,8% | 2,5% |
| privacy-filter-ru-v4-grpo | CastelStudio RU | 99,3% | 2,3% | 2,5% |
| openai/privacy-filter | Hivetrace | 92,5% | 12,2% | 5,3% |
| apararti/privacy-filter-ru | Hivetrace | 94,4% | 8,9% | 4,0% |
| privacy-filter-ru-v4-grpo | Hivetrace | 97,4% | 3,2% | 3,7% |
| openai/privacy-filter | RedMadRobot | 77,5% | 36,4% | 22,0% |
| apararti/privacy-filter-ru | RedMadRobot | 78,8% | 32,3% | 31,1% |
| privacy-filter-ru-v4 (SFT) | RedMadRobot | 89,7% | 13,4% | 17,5% |
| privacy-filter-ru-v4-grpo | RedMadRobot | 89,7% | 9,8% | 23,1% |

Recall destacado por categoría (CPU Q4_0, GRPO): 100% en `BANK_ACCOUNT`, `EMAIL`, `GOV_ID`, `ORG_ID`, `PHONE`, `VEHICLE_ID` en CastelStudio RU; 93,5% en `BANK_CARD` en Hivetrace (+32,6 pp frente a `openai/privacy-filter`); 98,7% en `IP_ADDR` en RedMadRobot (+95,5 pp frente a `openai/privacy-filter`, que queda en 3,2%). Puntos débiles relativos: `PERSON_PARTIAL` (64,6% en RedMadRobot) y `ADDRESS_FULL` (85,0%).

No se han publicado resultados de benchmarks del tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación de tokens.

## Requisitos de hardware

- Inferencia en CPU: Q4_0 requiere ~1,0 GiB de RAM y 0 VRAM de GPU, con latencias de 15,7–44,6 ms por documento según el benchmark (model card).
- Inferencia en BF16: requiere ~2,8 GiB de pesos en disco (tamaño del repositorio) y una GPU con al menos ~3-4 GiB de VRAM libre; no se especifica la VRAM exacta en la información disponible.
- GPU: puede ejecutarse en GPUs consumer (RTX 3060, RTX 4060, RTX 4090) por el tamaño del modelo; no se indica una recomendación explícita de GPU en la model card.
- Compatibilidad con llama.cpp/GGUF: no se confirma el formato GGUF en la información disponible; la model card menciona Q4_0 pero no detalla el motor.
- Despliegue: librería `transformers` (token-classification) y endpoints compatibles según los tags del Hub. No se confirma vLLM, TGI ni Ollama más allá de la etiqueta `endpoints_compatible`.
- Rendimiento: tasas de 44,6 ms/doc (CastelStudio RU), 19,6 ms/doc (Hivetrace), 36,1 ms/doc (RedMadRobot) y 15,7 ms/doc (eGemma Secrets) en CPU Q4_0.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Licencia | F1 CastelStudio RU | Doc leak RedMadRobot | FPR docs limpios (CastelStudio RU) |
|---|---|---|---:|---:|---:|---:|
| wolframko/privacy-filter-ru-v4-grpo | token-classification PII | ru, en, fr | Apache 2.0 | 99,3% | 9,8% | 2,5% |
| wolframko/privacy-filter-ru-v4 | token-classification PII | ru, en, fr | Apache 2.0 | 99,1% | 13,4% | 2,5% |
| openai/privacy-filter | token-classification PII | no disponible | no disponible | 96,0% | 36,4% | 52,5% |
| apararti/privacy-filter-ru | token-classification PII | no disponible | no disponible | 95,7% | 32,3% | 85,0% |

Frente al checkpoint SFT de la misma serie, GRPO mantiene el F1 pero reduce la fuga de documentos (13,4% a 9,8% en RedMadRobot) a costa de más falsos positivos en documentos limpios (17,5% a 23,1%). Frente a los modelos de OpenAI y apararti, la mejora es amplia tanto en F1 como en tasa de fuga y FPR. En BF16, el punto `low_fp` del GRPO tiene el FPR medio más bajo (4,48%) de los cuatro benchmarks.

## Limitaciones y advertencias

- Sesgos concretos no documentados en la información disponible; los benchmarks se centran en ruso y datos de identidad, por lo que la cobertura en inglés y francés depende de los datos de entrenamiento no detallados.
- Riesgo de fuga de PII en rara ocasión: el modelo reporta entre 2,3% y 9,8% de documentos con al menos un fragmento no detectado en el punto calibrado; no debe usarse como único control de cumplimiento.
- El punto de operación `default` aumenta los falsos positivos en documentos limpios (23,1% en RedMadRobot) frente al SFT; la model card sugiere `low_fp` cuando la prioridad es reducir falsas alarmas.
- Rendimiento más débil en categorías `PERSON_PARTIAL` (64,6%) y `ADDRESS_FULL` (85,0%) en RedMadRobot.
- La categoría `LOCATION` queda excluida de la evaluación de RedMadRobot, por lo que su calidad en ese tipo de entidad no está cuantificada en ese benchmark.
- La etiqueta `moe` del repositorio no está respaldada por detalles de parámetros activos ni arquitectura en la model card; trátese con precaución.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento y evaluación, no detalladas.
- No se especifica la longitud máxima de contexto; documentos muy largos pueden requerir troceado.
- Inferencia en BF16 no está cuantificada en latencia ni memoria en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/privacy-filter-ru-v4-grpo
- Modelo base: https://huggingface.co/wolframko/privacy-filter-ru-v4
- Dataset de entrenamiento (referenciado): https://huggingface.co/datasets/wolframko/pii-dataset-2026-v4
- Modelo comparativo `openai/privacy-filter`: no se proporciona URL en la información disponible
- Modelo comparativo `apararti/privacy-filter-ru`: no se proporciona URL en la información disponible
- Paper, blog o demo del autor: no disponible
