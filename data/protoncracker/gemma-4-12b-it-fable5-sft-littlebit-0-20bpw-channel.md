# protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.20bpw-channel

## Resumen

`protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.20bpw-channel` es un artefacto de investigación publicado por el usuario protoncracker que aplica una cuantización binaria block-wise denominada LittleBit-2 a una versión fine-tuned (LoRA fusionado) de `google/gemma-4-12B-it`. El fine-tuning se realizó sobre tres datasets de trazas de código y trazas de razonamiento ("Fable-5"), y posteriormente se comprimió el modelo resultante a 0,20 bits por peso, lo que reduce el fichero empaquetado a unos 0,84 GB frente a los 23,83 GB del modelo original en bf16.

El propio autor advierte de forma explícita de que el modelo **no funciona como modelo de lenguaje**: la perplejidad en held-out es de 6.835,6 frente a 86,5 del original (ratio 79,0), la concordancia top-1 con el token original es del 21,8 % y la divergencia KL es de 5,20 nats por token. En benchmarks de tarea (HellaSwag y Winogrande) el resultado está al nivel del azar. Se publica únicamente para que la medición pueda inspeccionarse, no para su uso.

Su relevancia es metodológica: documenta con detalle el efecto de la factorización binaria a muy baja precisión sobre un modelo sensible a ruido de cuantización, y muestra que incluso cuantizaciones estándar (Q8_0, Q4_K_M) ya alteran de forma notable la distribución de salida de Gemma 4 12B-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-12B-it`), con pesos factorizados en binario block-wise (LittleBit-2) |
| Parametros totales | 12B (heredados del modelo base; no se detalla el recuento tras la factorización) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | LittleBit-2 a 0,20 bits por peso (block-wise); ficheros empaquetados `q4_0` (0,84 GB) y `q6_k` (1,10 GB); conversión a GGUF denso (23,83 GB) para evaluación en llama.cpp |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (empaquetado y denso) y GGUF (generado para evaluación) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer de 12.000 millones de parámetros. Sobre esa base se aplicó un fine-tuning con LoRA que posteriormente se fusionó, entrenado con tres datasets: `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica principal es la compresión LittleBit-2, una factorización binaria block-wise que lleva los pesos a 0,20 bits por peso. El autor reporta el error relativo del estado oculto por bloque: 0,443 tras el bloque 0, mínimo de 0,271 tras el bloque 2, máximo de 0,598 tras el bloque 41 y 0,447 tras el bloque 47. Para poder ejecutar el modelo en un motor estándar, el fichero empaquetado se convirtió a un checkpoint denso (`code/lb_dense.py`) y luego a GGUF; esa ruta densa no es más pequeña ni más rápida que el original, ya que reconstruye matrices ordinarias de bf16.

## Capacidades

- **Ninguna capacidad utilizable en producción.** El autor indica explícitamente que el modelo no produce texto usable y que su perplejidad es 79 veces la del original.
- Concordancia top-1 con el token original del 21,8 % en held-out (21,4 % en la evaluación con llama.cpp sobre el fichero `q4_0`), muy por debajo de un uso fiable.
- Resultados al nivel del azar en HellaSwag y Winogrande según el propio autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni multilingüismo en la información disponible.
- El modelo base `google/gemma-4-12B-it` sí soporta generación de texto, código y razonamiento, pero estas capacidades no se conservan tras la compresión a 0,20 bpw según las métricas reportadas.

## Casos de uso

- **Inspección de resultados de investigación**: el artefacto sirve para reproducir y auditar las métricas de perplejidad, KL y concordancia top-1 reportadas por el autor, así como el análisis por bloque (`blocks.jsonl`).
- **Estudio del impacto de la cuantización binaria**: permite comparar el efecto de LittleBit-2 a 0,20 bpw frente a cuantizaciones estándar (Q8_0, Q4_K_M) sobre un mismo modelo base sensible al ruido.
- **Validación de pipelines de conversión**: el flujo empaquetado → denso (`lb_dense.py`) → GGUF → llama.cpp sirve como referencia para probar herramientas de conversión de formatos.
- **Benchmarking de motores de inferencia**: los datos de rendimiento en A100 80 GB (5.302,56 tok/s de prompt y 55,75 tok/s de generación para `q4_0`; 6.209,22 y 55,75 para `q6_k`) permiten calibrar comparativas de llama.cpp.
- **Reproducción de mediciones de calidad**: útil para verificar que la perplejidad aislada es una señal pobre de calidad en modelos sensibles a cuantización, tal como argumenta el autor.
- **Docencia y divulgación técnica**: como ejemplo documentado de los límites de la compresión extrema de pesos en modelos de lenguaje.

No se recomienda ningún caso de uso en producción, atención al cliente, generación de código ni despliegue real, dado que el propio autor declara que el modelo no es utilizable.

## Benchmarks y rendimiento

Métricas en held-out (32 filas × 1024 tokens) reportadas por el autor:

| Medida | Comprimido | Original |
|---|---|---|
| Pérdida next-token | 8,8299 | 4,4607 |
| Perplejidad | 6.835,6 | 86,5 |
| Concordancia top-1 con el token original | 0,2181 | 1 |
| KL (original → comprimido), nats por token | 5,2018 | 0 |

Evaluación en llama.cpp (build f4f6f2e 2026-11-23) sobre el GGUF denso del fichero empaquetado, en A100 80 GB:

| Fichero | GGUF denso | Empaquetado | Perplejidad (original) | Concordancia top-1 | KL (nats/token) | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|---|---|
| q4_0 | 23,83 GB | 0,84 GB | 6.905,2 (86,27) | 0,2139 | 5,2296 | 5.302,56 | 55,75 |
| q6_k | 23,83 GB | 1,10 GB | 6.867,0 (86,27) | 0,2151 | 5,2117 | 6.209,22 | 55,75 |

Referencia de cuantización del original en llama.cpp (perplejidad sin cuantizar: 86,27):

| Cuantización del original | Perplejidad | KL (nats/token) | Concordancia top-1 |
|---|---|---|---|
| Q8_0 | 84,80 | 0,089 | 0,909 |
| Q4_K_M | 81,22 | 0,643 | 0,687 |

Rendimiento del original en el mismo motor: 6.015,25 tok/s de prompt y 55,75 tok/s de generación en A100 80 GB; en CPU de 44 núcleos, 78,90 tok/s de prompt y 3,23 tok/s de generación. En HellaSwag y Winogrande el modelo comprimido queda al nivel del azar según el autor (la tabla de resultados de tareas aparece truncada en la información disponible).

## Requisitos de hardware

- **Fichero empaquetado**: 0,84 GB (`q4_0`) o 1,10 GB (`q6_k`), pero no existe ningún motor que ejecute directamente el formato empaquetado.
- **Ruta de ejecución real (GGUF denso)**: 23,83 GB, equivalente en tamaño y velocidad al original en bf16; no hay ahorro de VRAM ni de cómputo.
- **GPU recomendada**: A100 80 GB es la plataforma donde el autor midió el rendimiento. Cualquier GPU con al menos ~24 GB de VRAM podría alojar el GGUF denso, aunque no se han publicado mediciones en consumer GPUs.
- **CPU**: el original en bf16 se ejecuta en CPU de 44 núcleos a 78,90 tok/s de prompt y 3,23 tok/s de generación; el denso tiene las mismas formas y tamaño, por lo que se espera un rendimiento equivalente.
- **Opciones de despliegue**: llama.cpp (única ruta documentada). No se mencionan vLLM, TGI ni Ollama.
- **Latencia y throughput**: 55,75 tok/s de generación en A100 80 GB, idéntico al original; el prompt processing oscila entre 5.302,56 y 6.209,22 tok/s según el fichero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LittleBit-2, 0,20 bpw) | 12B (base) | No disponible | 6.835,6 | Apache 2.0 | Hugging Face (0 descargas) |
| `gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` | 12B (base) | No disponible | 1.911,4 | No disponible | Hugging Face (mismo autor) |
| `google/gemma-4-12B-it` (original bf16) | 12B | No disponible | 86,5 | No disponible | Hugging Face |
| Original cuantizado Q4_K_M (llama.cpp) | 12B | No disponible | 81,22 | No disponible | Conversión local |

Ninguno de los modelos comprimidos de la serie es utilizable como modelo de lenguaje según el autor; el original bf16 y su cuantización Q4_K_M son las alternativas prácticas.

## Limitaciones y advertencias

- **Modelo no utilizable**: el autor declara explícitamente que no produce texto usable y que su perplejidad es 79 veces la del original.
- **Rendimiento al azar** en HellaSwag y Winogrande.
- **La perplejidad aislada es una señal pobre** en este modelo base: el autor advierte que la perplejidad puede caer bajo ruido de cuantización, por lo que deben leerse conjuntamente KL y concordancia top-1.
- **Sin ahorro real en ejecución**: la única ruta de ejecución documentada (GGUF denso) ocupa 23,83 GB y rinde igual que el original; no existe motor que ejecute el formato empaquetado.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Idiomas**: no disponibles.
- **Licencia Apache 2.0**: permite uso comercial del artefacto, pero su calidad lo hace inadecuado para cualquier despliegue en producción.
- **Artefacto de investigación**: publicado para inspección de la medición, no para uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.20bpw-channel
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset `PawanKrd/claude-fable-5-code`: https://huggingface.co/datasets/PawanKrd/claude-fable-5-code
- Dataset `victor/fable-5-boeing-747-trace`: https://huggingface.co/datasets/victor/fable-5-boeing-747-trace
- Dataset `armand0e/claude-fable-5-claude-code`: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Modelo relacionado de la serie (0,55 bpw): https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel (referenciado en la model card; URL no verificada en la información proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
