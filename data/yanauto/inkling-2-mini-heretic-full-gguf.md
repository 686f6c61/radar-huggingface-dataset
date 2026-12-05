# yanauto/Inkling-2-Mini-heretic-full-GGUF

## Resumen

Inkling-2-Mini-heretic-full-GGUF es una colección de cuantizaciones GGUF del modelo decensurado yanauto/Inkling-2-Mini-heretic-full, a su vez una edición "abliterated" (mediante la técnica Heretic ARA) del modelo original Inkling 2 Mini de Thinking Machines. El modelo base es un transformer con arquitectura MoE con bucles (looped MoE) de 26.070.385.152 parámetros totales (26,4B) y 3,4B activos por token, con capacidades multimodales de texto e imagen.

El propósito de esta versión es eliminar el comportamiento de rechazo del modelo original: según la model card, las negativas pasan de 100/100 a 5/100 (7/97 con el modo de razonamiento activado), a cambio de una caída de MMLU de 78,7% a 77,0% y una divergencia KL de 0,120 respecto al original. El autor ha editado tanto la salida de atención como todos los expertos enrutados, a diferencia de la variante "attention-only" del mismo autor.

La relevancia de esta ficha radica en que ofrece pesos ejecutables en llama.cpp con cuantizaciones que caben en GPUs de consumo (Q4_K_M en 24 GB de VRAM), manteniendo el modo de pensamiento previo a la respuesta del modelo original. La licencia es Apache 2.0, aunque el autor remite a la política de uso aceptable de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE), multimodal texto + imagen |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | no disponible (el ejemplo de uso arranca llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16; proyector de visión F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de mezcla de expertos con bucles, con 26,4B parámetros totales y 3,4B activos por token, y admite entrada de texto e imagen. Esta versión GGUF no reentrena el modelo: aplica una edición de pesos mediante Heretic ARA sobre el modelo decensurado de yanauto, que a su vez modifica la salida de atención y todos los expertos enrutados del original. Según la model card, los expertos del modelo fuente se almacenan en BF16, por lo que el fichero BF16 de esta colección es sin pérdida respecto al original y Q8_0 es efectivamente sin pérdida.

Las cuantizaciones se generaron con una importance matrix (imatrix.gguf, entrenada sobre wikitext-2, 200 chunks) y con llama.cpp build b12600 (commit 29b52d3), que incorpora soporte para Inkling 2. El modelo conserva el modo de pensamiento previo a la respuesta del original y requiere un build de llama.cpp con soporte específico para esta arquitectura.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento previo a la respuesta (modo de pensamiento activado por defecto, como el original).
- Entrada de imagen mediante el proyector de visión mmproj (F16, 0,64 GB).
- Respuesta a solicitudes que el modelo original rechaza, fruto de la edición Heretic ARA.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: permite estudiar cómo varía el comportamiento de negativa de un modelo tras una edición de pesos, comparando las métricas de rechazo (100/100 → 5/100) y la degradación de MMLU (78,7% → 77,0%) con el modelo original.
- Evaluación de técnicas de decensurado: sirve como referencia reproducible para medir el impacto de Heretic ARA sobre atención y expertos enrutados, con divergencia KL de 0,120 y perplejidad en wikitext-2 entre 6,846 y 6,913 según cuantización.
- Despliegue local en GPU de consumo: el fichero Q4_K_M (17,5 GB) cabe en 24 GB de VRAM con llama-server y `-ngl 99`, lo que permite ejecutar un MoE de 26,4B en una RTX 4090 o similar.
- Procesamiento de documentos con imagen: combinando el GGUF con el mmproj F16 se puede pasar imagen y texto al modelo para tareas de descripción o extracción de información visual.
- Generación de texto sin restricciones de contenido para entornos controlados: útil en pruebas internas de robustez o red teaming donde se necesita un modelo que no rechace peticiones.
- Inferencia en Mac con memoria unificada: el Q4_K_M cabe en 32 GB de memoria unificada con espacio para contexto, según la model card.
- Prototipado de pipelines conversacionales con llama.cpp: el soporte de `--jinja` permite aplicar plantillas de chat y evaluar el comportamiento del modelo antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

| Metrica | Modelo original | Inkling-2-Mini-heretic-full |
|---|---|---|
| Rechazos (sin thinking) | 100/100 | 5/100 |
| Rechazos (con thinking) | no disponible | 7/97 |
| MMLU | 78,7% | 77,0% |
| Divergencia KL | referencia | 0,120 |

Perplejidad en wikitext-2 (40 chunks) por fichero GGUF:

| Fichero | Tamano | Perplejidad |
|---|---|---|
| Q4_K_M | 17,5 GB | 6,913 |
| Q8_0 | 27,8 GB | 6,846 |
| BF16 | 52,2 GB | 6,854 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere unos 17,5 GB de pesos, cabe en 24 GB de VRAM; Q8_0 necesita 27,8 GB; BF16 requiere 52,2 GB.
- Proyector de visión: 0,64 GB adicionales para entrada de imagen.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para Q8_0 y BF16.
- Cabe en GPU de consumo: sí, Q4_K_M en 24 GB; en Mac con 32 GB de memoria unificada con margen para contexto.
- Opciones de despliegue: llama.cpp (build con soporte Inkling 2, probado con b12600); llama-server con `--jinja` y `-ngl 99`. Otros motores no confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-full-GGUF | 26,4B | 3,4B | no disponible | Apache 2.0 | Decensurado, GGUF, multimodal |
| yanauto/Inkling-2-Mini-heretic-GGUF | 26,4B | 3,4B | no disponible | Apache 2.0 | Variante solo atención |
| Qwen4-35B-A3B-Heretic (mismo autor) | 35B | 3B | 1M (según card) | no disponible | Bilingüe EN/ZH, visión, HumanEval 94,5% |
| Inkling 2 Mini (original) | 26,4B | 3,4B | no disponible | no disponible | Sin decensurar |

## Limitaciones y advertencias

- El modelo responde a solicitudes que el original rechaza; el autor declara que el usuario es responsable del uso y del cumplimiento legal y de la política de uso aceptable de Thinking Machines.
- Degradación medible respecto al original: MMLU cae 1,7 puntos y la divergencia KL es de 0,120, lo que indica deriva en la distribución de salidas.
- Riesgo de alucinación: no cuantificado en la información disponible; la edición de pesos puede afectar a la fiabilidad factual.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del inglés sin evaluación propia.
- Requiere un build de llama.cpp con soporte específico para Inkling 2; versiones anteriores no cargarán el modelo.
- El modo de pensamiento está activado por defecto, lo que incrementa latencia y consumo de tokens si no se desactiva.
- La licencia Apache 2.0 del repositorio no sustituye a la política de uso aceptable del modelo original, según el propio autor.
- No hay datos publicados de tool calling, agentes ni rendimiento en código o matemáticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full-GGUF
- Modelo base decensurado: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full
- Variante solo atención: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Release relacionada del mismo autor: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
