# protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel

## Resumen

`protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` es un artefacto de investigación publicado por el usuario protoncracker que aplica una compresión extrema de pesos binarios (0,55 bits por peso, método LittleBit-2 con factorización por bloques) sobre una versión de `google/gemma-4-12B-it` previamente ajustada con LoRA y fusionada sobre tres datasets de trazas de código ("claude-fable-5"). El resultado es un repositorio de 2,9 GB que empaqueta los pesos comprimidos en un único fichero safetensors.

El propio autor advierte explícitamente de que **el modelo no funciona como modelo de lenguaje**: la perplejidad en held-out es de 1.911,4 frente a 86,5 del original (ratio 22,1), la concordancia top-1 con el token original es del 29,6 % y la divergencia KL es de 3,97 nats por token. El modelo se publica para que la medición pueda inspeccionarse, no para usarse.

Su relevancia es metodológica: documenta con detalle qué ocurre cuando se lleva la cuantización binaria por debajo de 1 bit por peso en un transformer de 12B, incluyendo la sensibilidad de Gemma 4 a ruido de cuantización convencional (Q8_0 y Q4_K_M) y el hecho de que la ruta de despliegue práctico (conversión a GGUF denso) elimina cualquier ahorro de tamaño o ganancia de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de google/gemma-4-12B-it), con pesos factorizados en binario por bloques (LittleBit-2) |
| Parametros totales | 12B (heredados del modelo base; el repositorio empaqueta la representación comprimida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | LittleBit-2 a 0,55 bits por peso; ficheros empaquetados `model-q4_0.safetensors` (1,32 GB) y `model-q6_k.safetensors` (1,58 GB) con tabla de embeddings Q4_0 / Q6_K |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado binario propietario); ruta de conversión a GGUF denso mediante `code/lb_dense.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-12B-it`, un transformer denso de 12.000 millones de parámetros. Sobre ese modelo base se aplicó primero un ajuste fino con LoRA (posteriormente fusionado) utilizando tres datasets de trazas: `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`. Después se aplicó la compresión LittleBit-2, un método experimental de factorización binaria por bloques que reduce los pesos a 0,55 bits por peso de media.

El proceso de compresión introduce un error relativo en el estado oculto que va de 0,175 tras el bloque 1 a 0,564 tras el bloque 41 (0,273 tras el bloque 0 y 0,409 tras el bloque 47), con el detalle por bloque en `blocks.jsonl`. El autor documenta además que Gemma 4 12B-it es sensible al ruido de cuantización: incluso Q8_0 y Q4_K_M del original alteran la distribución de salida (KL de 0,089 y 0,643 nats por token respectivamente, con concordancia top-1 de 0,909 y 0,687), y la perplejidad puede bajar bajo ruido de cuantización en este texto, por lo que la perplejidad aislada es una señal de calidad pobre.

## Capacidades

- **Generación de texto: no funcional.** El autor declara explícitamente que el modelo "no produce texto utilizable" y que está "a nivel de azar" en HellaSwag y Winogrande.
- **Razonamiento y matemáticas: no evaluadas ni utilizables** en este artefacto.
- **Código:** el ajuste fino se hizo sobre trazas de código, pero la compresión destruye la capacidad resultante (concordancia top-1 del 29,3 % con el original).
- **Tool calling / function calling:** no disponible en la información proporcionada.
- **Agentes y razonamiento multi-paso:** no disponible.
- **Capacidades multilingües:** no disponibles.
- **Capacidades especiales:** ninguna operativa; el valor del artefacto es la inspección de la medición de compresión.

## Casos de uso

- **Investigación en cuantización extrema:** el artefacto sirve como referencia reproducible para estudiar el límite práctico de la factorización binaria por debajo de 1 bit por peso en un transformer de 12B, comparando perplejidad, KL y concordancia top-1 con el original.
- **Validación de metodologías de evaluación de cuantización:** los datos del autor muestran que la perplejidad sola puede inducir a error (puede bajar bajo ruido de cuantización), por lo que el modelo es útil para calibrar métricas complementarias como KL y concordancia top-1.
- **Estudio de sensibilidad del modelo base:** permite analizar cómo Gemma 4 12B-it propaga el error de cuantización bloque a bloque (error relativo del estado oculto entre 0,175 y 0,564), útil para diseñar esquemas de cuantización mixta.
- **Reproducción de pipelines de conversión:** el script `code/lb_dense.py` y la ruta a GGUF documentan cómo convertir un checkpoint empaquetado en binario a un formato ejecutable en llama.cpp, útil para ingeniería de formatos.
- **Análisis de coste/beneficio de despliegue:** el modelo demuestra empíricamente que la ruta densa a GGUF no reduce tamaño ni mejora velocidad (23,83 GB y 55,83 tok/s en generación en A100 80 GB, idéntico al original dentro del margen de medida), lo que sirve para descartar enfoques de compresión que no tienen motor de ejecución nativo.
- **Docencia y divulgación técnica:** como ejemplo documentado de un resultado negativo en compresión de modelos, con cifras completas de perplejidad, KL, concordancia y benchmarks de tarea.

## Benchmarks y rendimiento

| Medida (32 filas held-out x 1024 tokens) | Comprimido | Original |
|---|---|---|
| Next-token loss | 7,5556 | 4,4607 |
| Perplejidad | 1.911,4 | 86,5 |
| Concordancia top-1 con el token original | 0,2956 | 1 |
| KL(original → comprimido), nats por token | 3,9743 | 0 |

| Cuantización del original (llama.cpp f4f6f2e 2026-11-23) | Perplejidad | KL al original sin cuantizar (nats/token) | Concordancia top-1 |
|---|---|---|---|
| Q8_0 | 84,80 | 0,089 | 0,909 |
| Q4_K_M | 81,22 | 0,643 | 0,687 |

| Fichero empaquetado | Dispositivo | GGUF denso | Fichero empaquetado | Perplejidad (original) | Concordancia top-1 | KL (nats/token) | pp512 (tok/s) | tg128 (tok/s) |
|---|---|---|---|---|---|---|---|---|
| q4_0 | A100 80 GB | 23,83 GB | 1,32 GB | 1.934,7 (86,27) | 0,2926 | 4,0058 | 6.327,28 | 55,83 |
| q6_k | A100 80 GB | 23,83 GB | 1,58 GB | 1.920,8 (86,27) | 0,2936 | 3,9829 | 6.317,56 | 55,80 |

Referencia del original en el mismo motor: bf16 GGUF de 23,83 GB en A100 80 GB, 6.015,25 tok/s en prompt processing y 55,75 tok/s en generación; en CPU de 44 núcleos, 78,90 tok/s en prompt y 3,23 tok/s en generación.

Benchmarks de tarea (scorers integrados de llama.cpp, build f4f6f2e 2026-11-23, sobre el GGUF denso del fichero Q6_K): HellaSwag (acc_norm, 400 tareas) 24,2 % con intervalo del 95 % de 20,3 a 28 (dato truncado en la información disponible); Winogrande (500 tareas) no disponible en la información proporcionada. El autor indica que el modelo está "a nivel de azar" en ambas.

## Requisitos de hardware

- **Fichero empaquetado:** 1,32 GB (q4_0) y 1,58 GB (q6_k) en disco, pero **no existe motor que ejecute el fichero empaquetado directamente**.
- **Ruta ejecutable (GGUF denso):** 23,83 GB, equivalente al original en bf16; requiere GPU de gama alta o descarga a CPU.
- **GPU recomendadas:** A100 80 GB (medido: 6.327 tok/s de prompt y 55,83 tok/s de generación en prompt processing/generación con llama.cpp). No se han publicado medidas en RTX 4090, H100 ni otras GPU en la información disponible.
- **GPU de consumo:** no se han publicado medidas; por tamaño del GGUF denso (23,83 GB) no cabe en GPUs de consumo de 24 GB sin descarga parcial a CPU.
- **CPU:** 44 núcleos con el original bf16 GGUF: 78,90 tok/s de prompt y 3,23 tok/s de generación; el GGUF denso de este modelo tiene las mismas formas y tamaño, por lo que no se espera diferencia.
- **Opciones de despliegue:** llama.cpp (build f4f6f2e 2026-11-23) tras conversión con `code/lb_dense.py`; no disponible para vLLM, TGI, Ollama ni otros motores en la información proporcionada.
- **Latencia y throughput:** equivalentes al original dentro del margen de medida (diferencia de como máximo dos desviaciones estándar o 1 %); el modelo no puede ser más rápido porque la ruta densa no está comprimida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LittleBit-2, 0,55 bpw) | 12B | No disponible | 1.911,4 (original: 86,5) | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-12B-it (original bf16) | 12B | No disponible | 86,5 | No disponible en la información | Modelo base |
| Original cuantizado Q8_0 (llama.cpp) | 12B | No disponible | 84,80 | apache-2.0 (del derivado) | Ruta estándar de cuantización |
| Original cuantizado Q4_K_M (llama.cpp) | 12B | No disponible | 81,22 | apache-2.0 (del derivado) | Ruta estándar de cuantización |

No se dispone de datos de otros modelos de compresión binaria comparables en la información proporcionada. La comparativa relevante es interna: el modelo comprimido tiene una perplejidad 22,1 veces la del original, mientras que Q8_0 y Q4_K_M se mantienen en el entorno de la perplejidad original con KL de 0,089 y 0,643 nats por token.

## Limitaciones y advertencias

- **El modelo no es utilizable como modelo de lenguaje.** El autor lo declara explícitamente: el texto generado no es utilizable y el rendimiento en HellaSwag y Winogrande está a nivel de azar.
- **Perplejidad 22,1 veces la del original** (1.911,4 frente a 86,5) y concordancia top-1 del 29,6 %; KL de 3,97 nats por token.
- **No existe motor que ejecute el fichero empaquetado**; la única ruta práctica es convertir a GGUF denso, con lo que se pierde todo el ahorro de tamaño (23,83 GB) y no se gana velocidad.
- **La perplejidad aislada es una señal de calidad pobre** para este modelo base: puede bajar bajo ruido de cuantización, por lo que deben leerse KL y concordancia top-1 junto a ella.
- **Gemma 4 12B-it es sensible al ruido de cuantización**, incluso en Q8_0 y Q4_K_M; la compresión binaria amplifica masivamente ese efecto.
- **Sesgos conocidos:** no disponibles en la información proporcionada; el ajuste fino sobre trazas de "claude-fable-5" podría introducir sesgos específicos del dataset, pero no se documentan.
- **Riesgo de alucinación:** irrelevante en la práctica porque la salida no es texto coherente; no debe desplegarse en producción bajo ninguna circunstancia.
- **Restricciones de licencia:** apache-2.0 en el repositorio derivado; deben verificarse las condiciones del modelo base `google/gemma-4-12B-it` antes de cualquier uso derivado.
- **Caveat de producción:** el artefacto es un resultado negativo de investigación; su único uso legítimo es la inspección de la medición de compresión.

## Enlaces

- [Hugging Face: protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel](https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel)
- Modelo base: `google/gemma-4-12B-it` (no se proporciona URL en la información disponible)
- Datasets de ajuste fino: `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace`, `armand0e/claude-fable-5-claude-code` (no se proporcionan URLs en la información disponible)
- Script de conversión a denso: `code/lb_dense.py` (dentro del repositorio)
- Detalle de error por bloque: `blocks.jsonl` (dentro del repositorio)
- Motor de evaluación: llama.cpp, builds f4f6f2e (2026-11-23) y 44d5087 (2026-11-22) (no se proporciona URL en la información disponible)
