# protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel

## Resumen

`protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel` es un artefacto de investigación publicado por el usuario protoncracker que aplica una factorización binaria experimental (LittleBit-2, block-wise) a 0,10 bits por peso sobre una versión fine-tuned de `google/gemma-4-12B-it`. El modelo base se ajustó primero con LoRA (fusionado posteriormente) sobre tres datasets de trazas de "Fable-5": `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`, y después se comprimió a una tasa extrema de 0,10 bpw.

El propio autor advierte de forma explícita en la model card que se trata de una **demostración por impacto visual**: a 0,10 bits por peso el modelo no funciona como modelo de lenguaje sin técnicas adicionales que no se aplicaron. La perplejidad en held-out es de 16.915,1 frente a 86,4 del original (ratio 195,7), y la concordancia del token top-1 con el original cae al 17 %. El repositorio ocupa 1,7 GB e incluye pesos empaquetados y checkpoints densos para inspección.

Es relevante ahora porque documenta de forma cuantitativa el límite práctico de la cuantización binaria extrema en un transformer de 12B parámetros, y porque aporta mediciones de KL, concordancia top-1 y perplejidad que permiten evaluar el método LittleBit-2 sin necesidad de reproducir el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/gemma-4-12B-it); compresión LittleBit-2 block-wise con pesos binarios empaquetados |
| Parametros totales | 12B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LittleBit-2 a 0,10 bits por peso (block-wise); ficheros empaquetados `q4_0` (0,70 GB) y `q6_k` (0,96 GB); checkpoint denso convertible a GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado y denso), GGUF (generado a partir del denso) |

## Arquitectura y entrenamiento

El punto de partida es `google/gemma-4-12B-it`, un transformer de 12.000 millones de parámetros. Sobre él se aplicó un fine-tuning con LoRA que posteriormente se fusionó en los pesos, usando tres datasets de trazas de código y trazas de "Fable-5" (`PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace`, `armand0e/claude-fable-5-claude-code`). No se detalla el número de tokens de entrenamiento ni la composición exacta de los datasets.

Sobre el modelo fine-tuned se aplicó la compresión LittleBit-2, un método experimental de factorización binaria block-wise que reduce los pesos a 0,10 bits por peso de media. El proceso produce un fichero empaquetado que ningún motor de inferencia ejecuta directamente; para poder medirlo se convirtió a un checkpoint denso (`code/lb_dense.py`), después a GGUF y se evaluó con llama.cpp. El autor documenta que la ruta densa no es más pequeña ni más rápida que el original, porque reconstruye matrices ordinarias de bf16.

## Capacidades

- **Generación de texto: no operativa.** El autor indica explícitamente que el modelo comprimido no produce texto utilizable.
- **Razonamiento y matemáticas: no disponible.** No se han medido capacidades de razonamiento por separado.
- **Código:** el fine-tuning se hizo sobre datasets de trazas de código, pero a 0,10 bpw el modelo está a nivel de azar en los benchmarks de tarea medidos (HellaSwag y Winogrande).
- **Tool calling / function calling:** no disponible.
- **Agentes y razonamiento multi-paso:** no disponible.
- **Capacidades multilingües:** no disponible.
- **Capacidades especiales:** no se documentan vision, audio ni modo de razonamiento extendido.

## Casos de uso

- **Investigación sobre límites de cuantización binaria:** el artefacto sirve para inspeccionar la degradación de la distribución de salida (KL de 6,06 nats por token frente al original) y el error relativo del estado oculto por bloque (0,164 mínimo tras el bloque 15, 0,635 máximo tras el bloque 11), documentado en `blocks.jsonl`. Es el uso principal declarado por el autor.
- **Reproducción y auditoría de mediciones:** el repositorio incluye los ficheros `q4_0` y `q6_k` y los scripts para convertir a denso y GGUF, de modo que un investigador puede reproducir la perplejidad de 17.249,7 (q4_0) y 17.051,6 (q6_k) en llama.cpp build f4f6f2e.
- **Estudio de sensibilidad a ruido de cuantización en Gemma 4 12B-it:** la model card aporta mediciones de Q8_0 (perplejidad 84,80, KL 0,089, concordancia 0,909) y Q4_K_M (perplejidad 81,22, KL 0,643, concordancia 0,687) que sirven de línea base para comparar métodos de compresión más agresivos.
- **Comparación de series LittleBit:** permite contrastar 0,10 bpw con la variante `gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` (perplejidad 1.911,4 frente a 86,5 del original), también declarada no utilizable como modelo de lenguaje.
- **Validación de pipelines de conversión a GGUF:** el flujo empaquetado → denso → GGUF → llama.cpp permite probar herramientas de conversión y medir throughput (5.199,36 tok/s de prompt y 55,79 tok/s de generación en A100 80 GB con q4_0).
- **Docencia y divulgación técnica:** el caso ilustra por qué la perplejidad aislada es una señal pobre de calidad cuando hay ruido de cuantización, y por qué conviene leerla junto a KL y concordancia top-1.

## Benchmarks y rendimiento

| Medida (32 filas held-out x 1024 tokens) | Comprimido | Original |
|---|---|---|
| Pérdida next-token | 9,7360 | 4,4594 |
| Perplejidad | 16.915,1 | 86,4 |
| Concordancia top-1 con el token top del original | 0,1716 | 1 |
| KL (original a comprimido), nats por token | 6,0648 | 0 |

Resultados en motor (llama.cpp f4f6f2e 2026-11-23, A100 80 GB, GGUF denso de 23,83 GB):

| Fichero enviado | Dispositivo | GGUF denso | Fichero empaquetado | Perplejidad (original: 86,27) | Concordancia top-1 | KL (nats/token) | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|---|---|---|
| q4_0 | A100 80 GB | 23,83 GB | 0,70 GB | 17.249,7 | 0,1703 | 6,0935 | 5.199,36 | 55,79 |
| q6_k | A100 80 GB | 23,83 GB | 0,96 GB | 17.051,6 | 0,1707 | 6,0721 | 6.060,82 | 55,82 |

Referencia del original bf16 GGUF (23,83 GB) en el mismo motor: perplejidad 86,27, prompt 6.015,25 tok/s y generación 55,75 tok/s en A100 80 GB; en CPU de 44 núcleos, 78,90 tok/s de prompt y 3,23 tok/s de generación.

Benchmarks de tarea: el modelo está a nivel de azar en HellaSwag y Winogrande según la model card.

## Requisitos de hardware

- **VRAM para el fichero empaquetado:** 0,70 GB (q4_0) o 0,96 GB (q6_k) en disco, pero ningún motor ejecuta el formato empaquetado directamente.
- **VRAM para inferencia real:** el GGUF denso ocupa 23,83 GB, equivalente al original en bf16. Cabe en A100 80 GB, H100 y GPUs de 24 GB o más con margen limitado; no cabe en consumer de 16 GB o menos.
- **GPU recomendadas:** A100 80 GB (medido), H100; en consumer, RTX 4090 (24 GB) es el mínimo razonable para el GGUF denso.
- **Opciones de despliegue:** llama.cpp (f4f6f2e 2026-11-23, medido); no hay soporte de vLLM, TGI ni Ollama documentado para el formato empaquetado.
- **Latencia y throughput:** en A100 80 GB, 5.199,36 tok/s de prompt y 55,79 tok/s de generación (q4_0); 6.060,82 tok/s de prompt y 55,82 tok/s de generación (q6_k); en CPU de 44 núcleos, 78,90 tok/s de prompt y 3,23 tok/s de generación para el original, sin diferencia esperada para el denso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel | 12B | no disponible | 16.915,1 (q4_0: 17.249,7) | apache-2.0 | Hugging Face, 0 descargas |
| gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel | 12B | no disponible | 1.911,4 | no disponible | Hugging Face |
| google/gemma-4-12B-it (original fine-tuned) | 12B | no disponible | 86,4 | no disponible | Hugging Face |

## Limitaciones y advertencias

- **No es utilizable como modelo de lenguaje.** El autor lo declara explícitamente: la perplejidad es 195,7 veces la del original y el texto generado no es aprovechable.
- **Riesgo de alucinación total:** con concordancia top-1 del 17 % y KL de 6,06 nats por token, la distribución de salida está severamente desplazada respecto al original.
- **Benchmarks de tarea a nivel de azar** en HellaSwag y Winogrande.
- **Sin motor para el formato empaquetado:** solo se puede ejecutar la ruta densa, que no aporta ahorro de memoria ni de cómputo.
- **Idiomas no documentados:** la model card no lista idiomas soportados.
- **Sesgos:** no se documentan sesgos específicos, pero al no funcionar el modelo no son evaluables.
- **Licencia:** apache-2.0 en el artefacto, según los metadatos; conviene verificar la licencia del modelo base `google/gemma-4-12B-it` antes de cualquier uso derivado.
- **Artefacto de investigación:** publicado para inspección de mediciones, no para producción.

## Enlaces

- Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.10bpw-channel
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset `PawanKrd/claude-fable-5-code`: https://huggingface.co/datasets/PawanKrd/claude-fable-5-code
- Dataset `victor/fable-5-boeing-747-trace`: https://huggingface.co/datasets/victor/fable-5-boeing-747-trace
- Dataset `armand0e/claude-fable-5-claude-code`: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Variante de referencia de la serie: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel
