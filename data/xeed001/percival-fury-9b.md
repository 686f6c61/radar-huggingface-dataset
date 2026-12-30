# xeed001/percival-fury-9b

## Resumen

Percival Fury 9B es una distribucion afinada de Qwen3-8B publicada por WizardingLab (bajo el usuario de Hugging Face xeed001). Se presenta como una variante "uncensored" orientada a inferencia local de alto rendimiento, con enfasis en generacion de codigo, uso de herramientas (tool use) y razonamiento agente multiturno. Cuenta con 8.190.735.360 parametros (clase 9B) y hereda la arquitectura Qwen3ForCausalLM de su modelo base.

El modelo destaca por conservar la ventana de contexto nativa de 40.960 tokens de Qwen3 (frente a los 16.384 de configuraciones habituales) y por una cuantizacion Q6_K declarada como "sin degradacion", con una perplejidad de 3,2393 comparable a la de los pesos F16 (3,2417). Incluye pesos safetensors sin cuantizar y dos GGUF listos para usar con llama.cpp y Ollama.

Su relevancia actual es limitada pero concreta: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado y actualizado el 30 de diciembre de 2026, y el autor no publica informacion sobre el proceso de entrenamiento mas alla de fusionar Qwen3-8B con Qwen3-8B-Uncensored y un fine-tune de agente/razonamiento mediante SLERP con t=0,65.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (Qwen3ForCausalLM), 36 capas, 4096 de dimension oculta, 32 cabezas de atencion Q y 8 cabezas KV |
| Parametros totales | 8.190.735.360 (clase 9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens nativos (RoPE) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K (por defecto), Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16/BF16 sin cuantizar) y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B: un transformer denso con decodificacion autorregresiva, 36 capas y atencion con 32 cabezas de consulta y 8 cabezas clave/valor, que emplea RoPE para extender el contexto hasta 40.960 tokens. Segun la model card, Percival Fury 9B se obtiene combinando Qwen3-8B con Qwen3-8B-Uncensored y un fine-tune de agente/razonamiento de Qwen3 mediante SLERP con parametro t=0,65. No se especifica el numero de tokens utilizados en el afinado, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion.

Las optimizaciones documentadas son principalmente de despliegue y no de entrenamiento: cuantizacion en una sola pasada desde pesos F16 (16,39 GB) con llama-quantize, seleccion de Q6_K como formato por defecto, y un prompt de sistema propietario de WizardingLab que reduce la sobre-deliberacion de las etiquetas think en consultas simples sin desactivar las capacidades de tool use y thinking. La model card indica que el contexto de 40.960 tokens se verifico con recuperacion tipo needle past 31K tokens.

## Capacidades

- Generacion de texto en ingles con soporte de conversacion multiturno y plantilla de chat Jinja.
- Razonamiento con modo de pensamiento (thinking mode) activable o desactivable mediante el parametro think en Ollama o la bandera --think=false en CLI.
- Generacion de codigo y asistencia de programacion, indicada explicitamente en las etiquetas del modelo.
- Uso de herramientas y function calling, integrable en flujos de agentes.
- Razonamiento agente en varios pasos.
- Ventana de contexto larga de 40.960 tokens, apta para documentos extensos y recuperacion precisa de informacion.
- Capacidad "uncensored" con etiqueta no-refusals: menor probabilidad de rechazar peticiones, segun la model card.
- No se declaran capacidades de vision, audio, matematicas avanzadas ni multilingueismo; el modelo solo soporta ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con historial extenso gracias a sus 40.960 tokens de contexto, y el ajuste de thinking permite respuestas rapidas en consultas simples sin desactivar la calidad en casos complejos.
- Generacion de codigo en produccion: su especializacion declarada en coding y su soporte de function calling permiten integrarlo en pipelines de generacion de parches o revision de codigo con herramientas externas.
- Agentes de automatizacion de tareas: el soporte de tool use y razonamiento en varios pasos lo hace adecuado para orquestar llamadas a API y scripts en entornos de desarrollo local.
- Analisis de documentos extensos en local: la ventana de 40.960 tokens y la disponibilidad de GGUF Q6_K de 6,73 GB permiten procesar contratos, documentacion tecnica o logs largos en una estacion de trabajo sin GPU dedicada.
- Asistente de programacion en el IDE: mediante llama.cpp u Ollama, con el GGUF Q4_K_M (5,03 GB) se obtiene inferencia en CPU o GPU de consumo con decodificacion de 75-88 tok/s en hardware Apple M2 Ultra, apta para autocompletado interactivo.
- Investigacion sobre modelos sin filtros de rechazo: la variante uncensored permite estudiar comportamientos de modelos alineados y comparar tasas de rechazo frente al Qwen3-8B original.
- Generacion asistida con contexto largo para conjuntos de datos de texto: el modelo mantiene la perplejidad de referencia (3,2393 en Q6_K) al procesar ventanas de 512 tokens en 8 fragmentos, util para reescritura o etiquetado masivo en local.

## Benchmarks y rendimiento

La model card solo proporciona datos de rendimiento y perplejidad medidos en Apple M2 Ultra (128 GB, Metal), sin benchmarks estandar de tareas como MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano de archivo | llama-bench pp512 (tok/s) | llama-bench tg128 (tok/s) | Ollama tg con think=false (tok/s) | Perplejidad (n_ctx=512, 8 chunks) |
|---|---|---|---|---|---|
| F16 | 15,26 GiB | 1215,74 | 42,38 | no disponible | 3,2417 +/- 0,17085 |
| Q8_0 | 8,11 GiB | 1110,79 | 69,78 | 62,26 | 3,2415 +/- 0,17076 |
| Q6_K (por defecto) | 6,26 GiB | 965,66 | 77,71 | 68,50-87,26 | 3,2393 +/- 0,17029 |
| Q5_K_M | 5,44 GiB | 882,41 | 72,99 | no disponible | no disponible |
| Q4_K_M | 4,68 GiB | 986,56 | 87,76 | 75,44 | 3,4163 +/- 0,18621 |

Segun el autor, Q6_K iguala la perplejidad de F16 y Q8_0 mientras acelera la decodificacion entre un 10 % y un 11,4 % frente a Q8_0 y reduce el uso de VRAM en un 22,8 %. Q4_K_M incurre en una degradacion de perplejidad del 5,4 % respecto a F16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos sin cuantizar (F16): 16,39 GB en disco; se recomiendan GPU con 24 GB o mas de VRAM (A100 40 GB, H100 80 GB, RTX 4090 24 GB con margen ajustado) o configuraciones con descarga a CPU.
- Q8_0: 8,11 GiB; cabe en GPUs de 12-16 GB de VRAM.
- Q6_K (por defecto): 6,26 GiB (6,73 GB segun la model card); cabe en GPUs de consumo con 8-12 GB, como RTX 3060 12 GB, RTX 4070 o superiores.
- Q4_K_M: 4,68 GiB; cabe en GPUs de 6-8 GB y permite inferencia en CPU con suficiente RAM.
- El rendimiento reportado se midio en una Apple M2 Ultra con 128 GB de memoria unificada y Metal.
- Opciones de despliegue documentadas: Ollama (ollama run xeed001/percival-fury-9b:uncensored o compilacion con el Modelfile incluido), llama.cpp (llama-cli con -fa on y -ngl 99), y Transformers/vLLM con los pesos safetensors; tambien es compatible con text-generation-inference segun las etiquetas del repositorio.
- Latencia y throughput estimados en M2 Ultra Metal: 1215,74 tok/s en prefill (pp512) y 77,71 tok/s en decodificacion (tg128) con Q6_K en llama-bench; en Ollama, 68,50-87,26 tok/s con think=false. No hay datos para GPU NVIDIA/AMD en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Percival Fury 9B | 8,19B | 40.960 tokens | Perplejidad 3,2393 (Q6_K); 68,50-87,26 tok/s en Ollama sobre M2 Ultra; sin benchmarks de tareas | Apache 2.0 | Repositorio de Hugging Face con 0 descargas y 0 likes |
| Qwen3-8B (base) | 8,19B | 40.960 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Repositorio oficial de Qwen |
| Qwen3-8B-Uncensored | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible en la informacion proporcionada | Referenciada como componente de la derivacion; no se proporcionan datos propios |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos de la misma categoria (por ejemplo, Llama 3.1 8B o Mistral 7B). Las unicas cifras comparativas son las internas entre cuantizaciones del propio modelo.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos del repositorio; no hay evidencia de rendimiento en castellano u otros idiomas.
- Al ser una variante uncensored con etiqueta no-refusals, la tasa de rechazo puede ser baja incluso ante peticiones sensibles o potencialmente daninas; en produccion conviene anadir filtros o moderacion externa.
- Riesgo de alucinacion inherente a los modelos de 8B: la model card no documenta evaluaciones de fidelidad ni de factualidad.
- La model card no detalla el dataset de afinado ni el proceso de alineacion, lo que dificulta auditar sesgos o comportamientos.
- El ADN de "agente/razonamiento" proviene de una fusion SLERP con t=0,65, cuyo impacto en tareas de razonamiento no esta cuantificado con benchmarks.
- La reduccion de sobre-deliberacion depende de un prompt de sistema propietario de WizardingLab; fuera de ese sistema los resultados pueden variar.
- La cuantizacion Q4_K_M degrada la perplejidad un 5,4 % respecto a F16; para tareas sensibles a precision se recomienda Q6_K o superior.
- El repositorio no tiene descargas ni likes en el momento de la consulta (0/0) y fue creado el 30 de diciembre de 2026; no hay evidencia de mantenimiento continuado ni de pruebas independientes.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no garantiza el cumplimiento de las licencias de los modelos derivados utilizados en la fusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xeed001/percival-fury-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
