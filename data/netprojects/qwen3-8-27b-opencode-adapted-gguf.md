# netprojects/Qwen3.8-27B-opencode-adapted-GGUF

## Resumen

Qwen3.8-27B-opencode-adapted-GGUF es una cuantización en formato GGUF del modelo harness-hub/Qwen3.8-27B-opencode-adapted, un adaptador LoRA entrenado mediante aprendizaje por refuerzo (AsyncGRPO en TRL) sobre Qwen/Qwen3.8-27B para funcionar como motor del agente de programación OpenCode en tareas de ingeniería de software y terminal. El resultado son ficheros listos para ejecutar con llama.cpp, LM Studio y Ollama, sin necesidad de cargar el LoRA por separado mediante `--lora`.

El modelo conserva la capa de predicción multi-token (MTP) de Qwen, que llama-server puede aprovechar para acelerar la decodificación, e incluye un proyector multimodal (`mmproj`) que habilita la entrada de imágenes, de ahí su clasificación como `image-text-to-text`. Con 27.320.697.856 parámetros totales y licencia Apache 2.0, está pensado para su uso en local en equipos de sobremesa y portátiles de gama alta.

Su relevancia actual radica en que traslada a hardware de consumo un agente de código especializado: según los resultados publicados por el autor del adaptador, con el modo thinking desactivado mejora SWE-bench Pro (hard 51) del 35,3% al 51,0% y Terminal-Bench 2.1 del 46,4% al 52,4% respecto al modelo base, generando además aproximadamente una sexta parte de los tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con capa de predicción multi-token (MTP) y proyector multimodal para imagen |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, Q3_K_M, IQ3_XXS, Q2_K_XL, IQ2_M (imatrix); también builds MLX de 3, 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); MLX en repositorios separados |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.8-27B (revisión `3756181`), un transformer de 27.320 millones de parámetros al que se le fusionó el adaptador harness-hub/Qwen3.8-27B-opencode-adapted (revisión `b4171c0`). Ese adaptador se entrenó con aprendizaje por refuerzo usando AsyncGRPO en TRL, con el objetivo de convertir el modelo en el motor del agente OpenCode sobre tareas de ingeniería de software y de terminal. La model card del autor del adaptador remite a los detalles de método, datos y resultados completos.

La conversión a GGUF preserva en todos los ficheros la capa MTP original de Qwen, utilizable por llama-server para decodificación más rápida. Las cuantizaciones de la familia `_XL` (Q2_K_XL, Q3_K_XL, Q4_K_XL) emplean una mezcla de tipos por tensor, y varias de ellas se generaron con imatrix, según la etiqueta del repositorio. El autor publica métricas de fidelidad respecto al original: Q8_0 conserva el mismo siguiente token en el 99,5% de los casos con divergencia KL de 0,0002, Q6_K en el 98,7% con KL 0,0197 y Q4_K_XL en el 96,6% con KL 0,0078. El proyector multimodal se distribuye aparte como `mmproj-Qwen3.8-27B-opencode-F16.gguf` (0,9 GB).

## Capacidades

- Generación de texto y razonamiento orientado a tareas de ingeniería de software.
- Edición de código y resolución de incidencias en repositorios reales, evaluado en SWE-bench Pro.
- Ejecución de tareas de terminal y línea de comandos, evaluado en Terminal-Bench 2.1.
- Integración como agente de programación en OpenCode, con el modo thinking desactivado tal como se entrenó y evaluó.
- Entrada de imágenes mediante el proyector `mmproj` (pipeline `image-text-to-text`).
- Decodificación acelerada mediante la capa MTP en llama-server.
- Soporte de tool calling y flujos agénticos multi-paso: las etiquetas del repositorio incluyen `agents`, `coding-agent` y `harness-adapter`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación en local con OpenCode: el modelo se conecta como backend de OpenCode con thinking desactivado, tal como fue entrenado, y resuelve tareas de edición de código sobre el repositorio del usuario sin enviar código a servicios externos.
- Resolución automática de incidencias en repositorios: dado un problema descrito en lenguaje natural, el modelo localiza los ficheros relevantes, propone un parche y lo aplica, aprovechando su entrenamiento específico en SWE-bench Pro.
- Automatización de tareas de terminal: ejecución guiada de secuencias de comandos, diagnóstico de errores de shell y corrección de scripts en un bucle agéntico, respaldado por su rendimiento en Terminal-Bench 2.1.
- Asistente de código en estaciones de trabajo sin GPU de datacenter: con la cuantización Q4_K_XL (17,7 GB) cabe en equipos de 32 GB de memoria y mantiene el 96,6% de coincidencia en el siguiente token respecto al original.
- Revisión de capturas y diagramas: gracias al proyector multimodal, el modelo puede recibir imágenes (por ejemplo, capturas de errores o diagramas de arquitectura) junto con el contexto textual para orientar una corrección de código.
- Despliegue en portátiles Apple Silicon: los builds MLX de 4 y 6 bits permiten ejecutar el agente de código en Mac con memoria unificada, usando llama.cpp, LM Studio u Ollama como alternativas.
- Integración en pipelines de CI/CD autoalojados: al ser un GGUF con licencia Apache 2.0, puede servirse con llama-server en infraestructura propia para tareas de corrección automática o generación de parches en pull requests.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador, bajo OpenCode y con thinking desactivado, frente al modelo base:

| Benchmark | Modelo base | Adaptador OpenCode |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% |
| Terminal-Bench 2.1 | 46,4% | 52,4% |

El autor indica además que, con thinking desactivado, el adaptador iguala al modelo base con thinking en su esfuerzo máximo generando aproximadamente una sexta parte de los tokens. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones generales para esta cuantización.

## Requisitos de hardware

- VRAM/memoria estimada según fichero: Q2_K_XL 9,9 GB; IQ2_M 10,2 GB; IQ3_XXS 10,9 GB; Q3_K_XL 13,1 GB; Q3_K_M 13,5 GB; IQ4_XS 15,3 GB; Q4_K_M 16,8 GB; Q4_K_XL 17,7 GB; Q5_K_M 19,5 GB; Q6_K 22,4 GB; Q8_0 29,0 GB.
- Proyector multimodal adicional: `mmproj-Qwen3.8-27B-opencode-F16.gguf`, 0,9 GB.
- Guía del autor por memoria del equipo: 16 GB → Q2_K_XL; 24 GB → Q3_K_XL; 32 GB → Q4_K_XL; 48 GB → Q6_K (recomendado); 64 GB o más → Q8_0.
- Cabe en GPU de consumo: sí, con cuantizaciones de 2 a 4 bits en tarjetas de 16-24 GB de VRAM y con Q6_K/Q8_0 en equipos de 48-64 GB. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la información disponible.
- En Mac con 16 GB, el autor recomienda cerrar otras aplicaciones, limitar el prompt a unos miles de tokens y ampliar el límite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800` (efectivo hasta reiniciar).
- Opciones de despliegue: llama.cpp (llama-server, con soporte de MTP), LM Studio, Ollama y builds MLX para Apple Silicon (3, 4, 6, 8 bits y bf16).
- Latencia y throughput: no disponibles; el autor solo señala que la capa MTP permite una decodificación más rápida en llama-server.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted (GGUF, este) | 27,3 B | no disponible | Agente de código OpenCode, multimodal | Apache 2.0 | GGUF y MLX en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Modelo general | no disponible en la información | Hugging Face |
| harness-hub/Qwen3.8-27B-opencode-adapted (adaptador original) | 27,3 B | no disponible | Agente de código OpenCode (LoRA sin fusionar) | no disponible en la información | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking desactivado; el autor recomienda mantenerlo así, por lo que activar el modo thinking puede degradar el comportamiento esperado.
- Las cuantizaciones agresivas pierden fidelidad: Q2_K_XL solo coincide en el 85,0% del siguiente token con divergencia KL de 0,1316, e IQ2_M en el 89,6% con KL 0,1709; para uso en producción se recomienda Q6_K o superior.
- En equipos de 16 GB el autor advierte de que hay que cerrar otras aplicaciones y limitar la longitud del prompt, lo que restringe el contexto efectivo en ese escenario.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible, lo que impide garantizar un comportamiento multilingüe o contextos largos.
- No se han publicado datos de sesgos ni de tasa de alucinación para esta cuantización; al ser un modelo orientado a agentes que ejecuta acciones sobre código y terminal, los errores pueden tener consecuencias directas, por lo que conviene supervisar sus ejecuciones.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-27B y del adaptador original no se detallan en la información disponible y deben verificarse en sus respectivas model cards.
- El repositorio ocupa 191,0 GB en total; descargar solo el fichero de cuantización necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- OpenCode: https://opencode.ai
- Builds MLX: [3-bit](https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit) · [4-bit](https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit) · [6-bit](https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit) · [8-bit](https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit) · [bf16](https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16)
