# wolframko/privacy-filter-ru-v4-grpo

## Resumen

`wolframko/privacy-filter-ru-v4-grpo` es un modelo de clasificación de tokens (etiquetado BIOES) especializado en detección de información personal identificable (PII) y secretos, entrenado por el usuario de Hugging Face wolframko. Deriva del modelo `openai/privacy-filter` mediante un ajuste fino en dos fases: primero un SFT completo sobre el dataset `wolframko/pii-dataset-2026-v4` y después un refinamiento con Group Relative Policy Optimization (GRPO) a nivel de documento, combinado con una decodificación Viterbi calibrada para minimizar fugas de PII.

La arquitectura es un transformer bidireccional de mezcla dispersa de expertos (MoE) con 8 capas, 128 expertos y enrutamiento top-4, con 1.399.512.505 parámetros totales (~1,5B) y aproximadamente 50M activos por token, ventana de contexto de 128K y una sola pasada hacia delante. Cubre 18 categorías ortogonales de PII y secretos repartidas en 73 etiquetas BIOES, con soporte para ruso, inglés y francés.

Su relevancia actual radica en que ofrece dos puntos de operación integrados (`default` calibrado y `low_fp` con sesgos a cero) que permiten elegir entre minimizar fugas de PII o minimizar falsos positivos en documentos limpios, sin reglas regex externas. Publica benchmarks sobre cuatro conjuntos de evaluación estrictamente reservados (CastelStudio RU, Hivetrace PII-Bench, RedMadRobot PII y eGemma Secrets) con métricas de F1, recall, precisión, tasa de fuga documental y tasa de falsos positivos en documentos limpios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con mezcla dispersa de expertos (MoE), 8 capas, 128 expertos, enrutamiento top-4 (`OpenAIPrivacyFilterForTokenClassification`) |
| Parametros totales | 1.399.512.505 (~1,5B) |
| Parametros activos | ~50M por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | Q4_0 (evaluado en CPU, ~1,0 GiB de RAM); BF16 (punto de operacion `low_fp`); otros formatos no disponibles |
| Idiomas soportados | Ruso (ru), inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tarea | Token-classification (etiquetado BIOES de PII y secretos) |
| Taxonomía | 18 categorías ortogonales de PII y secretos, 73 etiquetas BIOES |
| Modelo base | `wolframko/privacy-filter-ru-v4`, a su vez finetune de `openai/privacy-filter` |
| Dataset de entrenamiento | `wolframko/pii-dataset-2026-v4` |
| Tamaño del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `openai/privacy-filter` y emplea una arquitectura de mezcla dispersa de expertos bidireccional con 8 capas, 128 expertos y enrutamiento top-4, lo que da un total de 1,4B de parámetros con solo ~50M activos por token. Esto permite una inferencia económica en CPU (evaluado en Q4_0 con ~1,0 GiB de RAM y sin VRAM de GPU) manteniendo una ventana de contexto de 128K tokens y una sola pasada hacia delante para clasificar secuencias completas en etiquetas BIOES.

El entrenamiento se realizó en dos fases. La fase 1 (SFT) consistió en un ajuste fino supervisado de todos los parámetros con enmascaramiento parcial de etiquetas, focal loss para documentos limpios y aumentos de robustez, dando lugar a `wolframko/privacy-filter-ru-v4`. La fase 2 aplicó Group Relative Policy Optimization (GRPO) a nivel de documento con `G=16` y regularización KL (`β=0.06`), optimizando directamente una recompensa de fuga cero y precisión en documentos limpios sobre secuencias BIOES muestreadas, junto con sesgos de transición Viterbi calibrados. El archivo `viterbi_calibration.json` define dos puntos de operación: `default` (Viterbi calibrado, orientado a mínima fuga) y `low_fp` (todos los sesgos a 0.0, orientado a mínima tasa de falsos positivos en documentos limpios).

## Capacidades

- Detección y etiquetado de PII en texto con 18 categorías ortogonales y 73 etiquetas BIOES (incluyendo `BANK_ACCOUNT`, `EMAIL`, `GOV_ID`, `ORG_ID`, `PHONE`, `VEHICLE_ID`, entre otras).
- Detección de secretos (credenciales, claves y similares) evaluada en el conjunto eGemma Secrets.
- Clasificación a nivel de token en una sola pasada hacia delante, sin reglas regex ni post-procesado externo.
- Soporte multilingüe para ruso, inglés y francés.
- Dos puntos de operación configurables mediante `viterbi_calibration.json`: `default` (mínima fuga de PII) y `low_fp` (mínima tasa de falsos positivos en documentos limpios).
- Decodificación Viterbi calibrada sobre secuencias BIOES para mejorar la coherencia de las etiquetas.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se mencionan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente de clasificación de tokens.

## Casos de uso

- Redacción automática de PII en pipelines DLP: el modelo etiqueta spans de PII con 99,3% de F1 en CastelStudio RU y 2,3% de tasa de fuga documental en el punto de operación `default`, lo que permite sustituir o enmascarar entidades antes de almacenar o enviar documentos.
- Cumplimiento normativo y anonimización de documentos rusos: con 100% de recall en categorías como `BANK_ACCOUNT`, `EMAIL`, `GOV_ID`, `ORG_ID`, `PHONE` y `VEHICLE_ID` en CastelStudio RU, es adecuado para flujos de cumplimiento que exigen no dejar ninguna entidad sensible sin detectar.
- Filtrado de secretos en repositorios y logs: el punto de operación `default` logra 93,2% de F1 y 6,3% de fuga en eGemma Secrets, útil para escanear código y registros en busca de credenciales antes de publicarlos.
- Procesamiento en CPU sin GPU: al ejecutarse en Q4_0 con ~1,0 GiB de RAM y latencias de 15,7 a 44,6 ms por documento, es viable en servidores sin acelerador o en entornos edge para clasificar documentos en tiempo casi real.
- Moderación de contenido y protección de datos en atención al cliente: el punto `low_fp` reduce los falsos positivos en documentos limpios (0,0% en CastelStudio RU y eGemma Secrets, 1,6% en Hivetrace), lo que evita alertas innecesarias al procesar conversaciones o tickets sin datos sensibles.
- Evaluación de terceros y proveedores: con 89,7% de F1 y 9,8% de fuga en RedMadRobot PII (excluyendo `LOCATION`), puede usarse para auditar documentos de proveedores antes de incorporarlos a sistemas internos.
- Preprocesado para entrenamiento de modelos: sirve para limpiar corpus multilingües (ru, en, fr) de PII antes de usarlos en ajuste fino o evaluación, reduciendo el riesgo de memorización de datos personales.

## Benchmarks y rendimiento

Los cuatro conjuntos de evaluación son holdouts públicos estrictamente reservados (sin solapamiento con entrenamiento ni validación). Todas las métricas son del modelo en solitario, sin reglas regex ni post-procesado externo. Evaluación en CPU con cuantización Q4_0 (~1,0 GiB de RAM, 0 VRAM).

| Benchmark | Modelo | Any-Span F1 | Recall | Precision | Doc Leak ↓ | Clean-Doc FPR ↓ | Latencia CPU |
|---|---|---:|---:|---:|---:|---:|---:|
| CastelStudio RU (260 docs, 1.170 spans) | `openai/privacy-filter` | 96,0% | 98,8% | 93,3% | 5,5% | 52,5% | 47,2 ms/doc |
| | `apararti/privacy-filter-ru` | 95,7% | 98,8% | 92,7% | 5,9% | 85,0% | 48,0 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 99,1% | 98,5% | 99,7% | 6,8% | 2,5% | 44,4 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 99,3% | 99,4% | 99,1% | 2,3% | 2,5% | 44,6 ms/doc |
| Hivetrace PII-Bench (1.810 docs, 1.667 spans) | `openai/privacy-filter` | 92,5% | 89,1% | 96,2% | 12,2% | 5,3% | 15,6 ms/doc |
| | `apararti/privacy-filter-ru` | 94,4% | 92,1% | 96,8% | 8,9% | 4,0% | 17,5 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 96,9% | 95,5% | 98,4% | 5,2% | 1,9% | 19,2 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 97,4% | 97,2% | 97,5% | 3,2% | 3,7% | 19,6 ms/doc |
| RedMadRobot PII (2.841 docs, 3.745 spans, excl. `LOCATION`) | `openai/privacy-filter` | 77,5% | 72,8% | 82,8% | 36,4% | 22,0% | 23,9 ms/doc |
| | `apararti/privacy-filter-ru` | 78,8% | 76,7% | 80,9% | 32,3% | 31,1% | 34,2 ms/doc |
| | `wolframko/privacy-filter-ru-v4` | 89,7% | 89,4% | 90,0% | 13,4% | 17,5% | 35,8 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 89,7% | 92,3% | 87,3% | 9,8% | 23,1% | 36,1 ms/doc |
| eGemma Secrets (219 docs, 148 secret spans) | `wolframko/privacy-filter-ru-v4` | 93,1% | 91,2% | 95,1% | 8,4% | 0,0% | 16,9 ms/doc |
| | `wolframko/privacy-filter-ru-v4-grpo` | 93,2% | 93,2% | 93,2% | 6,3% | 2,6% | 15,7 ms/doc |

Puntos de operación del modelo `v4-grpo`:

| Punto de operación | CastelStudio RU F1 / Leak / Clean FPR | Hivetrace F1 / Leak / Clean FPR | RedMadRobot F1 / Leak | eGemma Secrets F1 / Leak / Clean FPR |
|---|---:|---:|---:|---:|
| `default` (Viterbi calibrado) | 99,3% / 2,3% / 2,5% | 97,4% / 3,2% / 3,7% | 89,7% / 9,8% | 93,2% / 6,3% / 2,6% |
| `low_fp` (BF16, sesgos 0.0) | 99,1% / 7,7% / 0,0% | 96,6% / 6,4% / 1,6% | 88,8% / 17,5% (16,3% FPR) | 92,6% / 11,2% / 0,0% |

Recall por categoría en `v4-grpo` (CPU Q4_0): en CastelStudio RU, categorías `BANK_ACCOUNT`, `EMAIL`, `GOV_ID`, `ORG_ID`, `PHONE` y `VEHICLE_ID` alcanzan 100,0% de recall, frente a 98,1%–100% en `openai/privacy-filter` y 90,0%–100% en `apararti/privacy-filter-ru`. La información proporcionada se interrumpe en el desglose por categoría del resto de benchmarks, por lo que no se dispone de esos datos completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; evaluado en CPU con cuantización Q4_0 usando ~1,0 GiB de RAM y 0 VRAM de GPU.
- GPU recomendadas: no especificadas en la información disponible.
- ¿Cabe en GPU de consumo? No se indica; los benchmarks se ejecutaron en CPU con Q4_0, lo que sugiere que la inferencia es viable sin GPU.
- Opciones de despliegue: librería `transformers`; compatibilidad con endpoints de Hugging Face (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencias por documento en CPU (Q4_0) de 44,6 ms/doc (CastelStudio RU), 19,6 ms/doc (Hivetrace), 36,1 ms/doc (RedMadRobot) y 15,7 ms/doc (eGemma Secrets). No se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 CastelStudio RU | F1 Hivetrace | F1 RedMadRobot | F1 eGemma Secrets | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| `wolframko/privacy-filter-ru-v4-grpo` | 1,4B totales / ~50M activos (MoE) | 128K | 99,3% | 97,4% | 89,7% | 93,2% | Apache 2.0 | Hugging Face |
| `wolframko/privacy-filter-ru-v4` | no disponible | no disponible | 99,1% | 96,9% | 89,7% | 93,1% | Apache 2.0 | Hugging Face |
| `openai/privacy-filter` | no disponible | no disponible | 96,0% | 92,5% | 77,5% | no evaluado en la tabla | no disponible | Hugging Face |
| `apararti/privacy-filter-ru` | no disponible | no disponible | 95,7% | 94,4% | 78,8% | no evaluado en la tabla | no disponible | Hugging Face |

El modelo `v4-grpo` mejora a `openai/privacy-filter` en F1 en todos los benchmarks evaluados (CastelStudio RU +3,3 puntos, Hivetrace +4,9, RedMadRobot +12,2) y reduce la tasa de fuga documental de forma notable (de 5,5% a 2,3% en CastelStudio RU; de 12,2% a 3,2% en Hivetrace; de 36,4% a 9,8% en RedMadRobot). Frente a `privacy-filter-ru-v4` (fase SFT), la mejora principal está en recall y tasa de fuga, con un ligero aumento de falsos positivos en documentos limpios en Hivetrace (de 1,9% a 3,7%) y RedMadRobot (de 17,5% a 23,1%), compensable con el punto `low_fp`.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información proporcionada.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens, no genera texto; el riesgo se traduce en falsos positivos (marcar entidades inexistentes) y falsos negativos (no detectar PII), cuantificados en las tasas de fuga documental y de falsos positivos en documentos limpios.
- El punto de operación `default` prioriza recall y reduce la fuga (2,3%–9,8%), pero eleva la tasa de falsos positivos en documentos limpios en RedMadRobot (23,1%) y Hivetrace (3,7%); para entornos sensibles a falsos positivos debe usarse `low_fp`.
- Cobertura lingüística limitada a ruso, inglés y francés; el rendimiento en otros idiomas no está documentado.
- En RedMadRobot PII la evaluación excluye la categoría `LOCATION`, por lo que el rendimiento en esa categoría no está cubierto por ese benchmark.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y la licencia del modelo base `openai/privacy-filter`, no detallada en la información disponible.
- El repositorio tiene 57 descargas y 0 likes en el momento de la consulta; la adopción y el soporte de la comunidad son reducidos.
- No se especifican requisitos de GPU ni formatos de cuantización distintos de Q4_0 y BF16, lo que limita la planificación de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/privacy-filter-ru-v4-grpo
- Modelo base (fase SFT): https://huggingface.co/wolframko/privacy-filter-ru-v4
- Modelo original: https://huggingface.co/openai/privacy-filter
- Dataset de entrenamiento: https://huggingface.co/datasets/wolframko/pii-dataset-2026-v4
- Modelo comparable: https://huggingface.co/apararti/privacy-filter-ru
- Enlaces adicionales (papers, blogs, repos, demos): no disponibles en la información proporcionada.
