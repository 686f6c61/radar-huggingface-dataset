# protoncracker/gemma-4-12b-it-littlebit-0.55bpw

## Resumen

`protoncracker/gemma-4-12b-it-littlebit-0.55bpw` es un artefacto de investigación publicado por el usuario protoncracker que aplica la técnica de cuantización experimental LittleBit-2 (factorización binaria por bloques) al modelo base `google/gemma-4-12B-it`, comprimiéndolo hasta 0,55 bits por peso. El resultado es un fichero empaquetado de 1,32-1,58 GB que, según la propia model card, **no produce texto utilizable**: la perplejidad en held-out se multiplica por 126 respecto al original y el acuerdo top-1 cae al 21%.

El valor de esta publicación no es práctico sino metodológico: documenta de forma exhaustiva qué ocurre cuando se empuja una cuantización binaria por debajo de 1 bit por peso sobre un modelo sensible al ruido de cuantización como Gemma 4 12B-it. Incluye mediciones de perplejidad, KL, acuerdo top-1, error relativo por bloque y benchmarks de tareas (HellaSwag, Winogrande) tanto del fichero empaquetado como de su conversión a GGUF denso evaluada en llama.cpp.

Es relevante ahora porque sirve como referencia negativa reproducible en el campo de la compresión extrema de LLM: demuestra que la ruta de cuantización binaria a 0,55 bpw destruye la capacidad del modelo y que, además, no existe todavía un motor que ejecute el fichero empaquetado directamente, obligando a densificarlo de vuelta a bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 12B-it), pesos factorizados en binario por bloques (LittleBit-2) |
| Parámetros totales | 12B (heredados del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | LittleBit-2 a 0,55 bits por peso; ficheros empaquetados `q4_0` (1,32 GB) y `q6_k` (1,58 GB) para la tabla de embeddings; conversión a GGUF denso (23,83 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (`model-q4_0.safetensors`, `model-q6_k.safetensors`); conversión a GGUF denso mediante `code/lb_dense.py` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` sin fine-tuning adicional: se comprime tal cual se publicó. La técnica LittleBit-2 factoriza las matrices de pesos en factores binarios organizados por bloques, alcanzando una tasa efectiva de 0,55 bits por peso. El repositorio incluye un script (`code/lb_dense.py`) que reconstruye un checkpoint denso a partir del fichero empaquetado, y un `blocks.jsonl` con el error relativo del estado oculto por bloque (0,211 tras el bloque 0; mínimo de 0,066 tras el bloque 16; máximo de 0,558 tras el bloque 46; 0,412 tras el bloque 47).

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO, ya que el autor no reentrena el modelo base. La innovación técnica es exclusivamente la compresión LittleBit-2, que el propio autor califica de experimental. La model card advierte que Gemma 4 12B-it es especialmente sensible al ruido de cuantización: incluso Q8_0 y Q4_K_M en llama.cpp alteran la distribución de salida de forma medible (KL de 0,188 y 1,092 nats por token respectivamente, con acuerdos top-1 de 0,876 y 0,647).

## Capacidades

- **No produce texto utilizable.** La model card lo declara explícitamente: "this compressed model does not produce usable text".
- Generación de texto: degradada hasta el punto de ser inservible (perplejidad 126 veces la del original).
- Razonamiento, código, matemáticas: no evaluables por la degradación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.
- Evaluación de tareas: HellaSwag al nivel del azar (26,2% frente a 25% de azar) y Winogrande al nivel del azar (50,0% ± 2,2 frente a 50% de azar).

## Casos de uso

- **Investigación en compresión extrema de LLM**: el modelo sirve como referencia reproducible para medir el límite práctico de la cuantización binaria por debajo de 1 bit por peso, comparando perplejidad, KL y acuerdo top-1 frente al original.
- **Validación de métodos de cuantización**: investigadores que desarrollen técnicas alternativas (por ejemplo, cuantización por canales o mixta) pueden usar estas métricas como línea base negativa para demostrar mejoras.
- **Estudio de sensibilidad al ruido de cuantización**: los datos por bloque (`blocks.jsonl`) permiten analizar en qué capas se concentra la degradación y diseñar esquemas de protección selectiva de bloques.
- **Auditoría de artefactos publicados en Hugging Face**: útil para quienes diseñan pipelines de filtrado que detecten modelos etiquetados como "research" o "experimental" y no aptos para producción.
- **Benchmarking de motores de inferencia**: la comparación entre fichero empaquetado (1,32-1,58 GB) y GGUF denso (23,83 GB) en llama.cpp documenta el coste de densificar y la ausencia de motores que ejecuten el formato empaquetado directamente.
- **Docencia y formación**: ejemplo claro de cómo una métrica aislada (perplejidad) puede ser engañosa y por qué conviene leerla junto a KL y acuerdo top-1.

## Benchmarks y rendimiento

Mediciones en held-out (32 filas × 1024 tokens) del fichero empaquetado frente al original:

| Medida held-out | Comprimido | Original |
|---|---|---|
| Pérdida next-token | 10,4841 | 5,6469 |
| Perplejidad | 35.741,5 | 283,4 |
| Acuerdo top-1 con el token top del original | 0,2113 | 1 |
| KL (original → comprimido), nats por token | 6,4847 | 0 |

Resultados en motor (llama.cpp build 44d5087 del 2026-11-22, A100 80 GB, GGUF denso):

| Fichero | Dispositivo | GGUF denso | Fichero empaquetado | Perplejidad (original) | Acuerdo top-1 | KL (nats/token) | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|---|---|---|
| q4_0 | A100 80 GB | 23,83 GB | 1,32 GB | 33.521,0 (281,28) | 0,2055 | 6,4801 | 6.109,67 | 55,71 |
| q6_k | A100 80 GB | 23,83 GB | 1,58 GB | 35.652,1 (281,28) | 0,2091 | 6,5038 | 6.010,73 | 55,80 |

Comparación de velocidad con el original bf16 GGUF (23,83 GB) en el mismo motor: prompt 5.868,30 tok/s y generación 55,72 tok/s. El modelo comprimido densificado no es más rápido ni más pequeño, porque todos los pesos vuelven a ser matrices bf16 ordinarias.

Benchmarks de tareas (scorers integrados de llama.cpp, build 44d5087):

| Modelo | HellaSwag acc_norm | Winogrande | Tareas (HellaSwag / Winogrande) |
|---|---|---|---|
| Este modelo, fichero Q6_K (GGUF denso) | 26,2% (IC 95%: 22,2-30,8) | 50,0% (±2,2) | 400 / 500 |
| Original (GGUF bf16) | 51,2% (IC 95%: 46,4-56,1) | 57,0% (±2,2) | 400 / 500 |
| Original, Q8_0 | 53,2% (IC 95%: 48,4-58,1) | 54,6% (±2,2) | 400 / 500 |
| Original, Q4_K_M | 50,0% (IC 95%: 45,1-54,9) | 56,6% (±2,2) | 400 / 500 |
| Azar | 25% | 50% | — |

## Requisitos de hardware

- **VRAM para inferencia del fichero empaquetado**: no existe motor que ejecute el formato LittleBit-2 empaquetado directamente; los 1,32-1,58 GB del fichero no son utilizables en inferencia sin densificar.
- **VRAM para inferencia del GGUF denso**: 23,83 GB, equivalente al modelo original en bf16.
- **GPU recomendadas**: A100 80 GB es la GPU usada en las mediciones del autor; una RTX 4090 (24 GB) queda en el límite para el GGUF denso y no permite margen para contexto.
- **Consumer GPU**: el fichero empaquetado cabe en cualquier GPU consumer, pero no es ejecutable; el GGUF denso no cabe cómodamente en GPUs de 16 GB o menos.
- **Opciones de despliegue**: llama.cpp (build 44d5087 del 2026-11-22) para el GGUF denso tras aplicar `code/lb_dense.py`. vLLM, Ollama y TGI no están documentados para este artefacto.
- **Latencia y throughput**: en A100 80 GB con llama.cpp, 6.010-6.110 tok/s de prompt y 55,7-55,8 tok/s de generación; idéntico al original bf16 dentro del margen de medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LittleBit-2, 0,55 bpw) | 12B | No disponible | 35.741,5 | Apache 2.0 | Hugging Face (artefacto de investigación) |
| `gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` | 12B | No disponible | 1.911,4 (original: 86,5) | No disponible | Hugging Face |
| `google/gemma-4-12B-it` (original bf16) | 12B | No disponible | 283,4 | Licencia de Gemma | Hugging Face |
| `google/gemma-4-12B-it` en Q4_K_M (llama.cpp) | 12B | No disponible | 305,94 (KL 1,092; acuerdo 0,647) | Licencia de Gemma | Hugging Face / GGUF comunitarios |

El modelo de esta ficha es el peor de la serie en perplejidad held-out. Incluso el mejor comprimido de la serie (1.911,4) sigue siendo inservible como modelo de lenguaje según el autor.

## Limitaciones y advertencias

- **No es utilizable como modelo de lenguaje**: la model card lo declara explícitamente y lo respalda con métricas (perplejidad 126× el original, acuerdo top-1 del 21%, HellaSwag y Winogrande al nivel del azar).
- **Riesgo de alucinación**: máximo, ya que la salida no está correlacionada de forma fiable con la distribución del original (KL de 6,48 nats por token).
- **Sesgos conocidos**: no evaluados; la degradación hace que cualquier análisis de sesgo carezca de sentido.
- **Limitaciones de contexto e idioma**: no documentadas; el modelo base tiene su propia ventana e idiomas, pero el comprimido no es funcional.
- **Restricciones de licencia**: el artefacto se publica como Apache 2.0, pero el modelo base `google/gemma-4-12B-it` tiene su propia licencia de Gemma, que puede imponer condiciones adicionales al uso derivado.
- **Caveat de producción**: no debe desplegarse en producción bajo ninguna circunstancia. Es un artefacto de investigación publicado para inspección.
- **Ausencia de motor de ejecución**: no existe ningún motor que ejecute el fichero empaquetado directamente; la única vía es densificarlo a bf16, con lo que se pierde toda la ventaja de tamaño.
- **Perplejidad como métrica engañosa**: el autor advierte que en este modelo la perplejidad puede caer bajo ruido de cuantización, por lo que debe leerse junto a KL y acuerdo top-1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-littlebit-0.55bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo de la misma serie con menor perplejidad: `gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` (referenciado en la model card, sin URL directa en la información proporcionada)
- Repositorio llama.cpp (build 44d5087 del 2026-11-22, referenciado en la model card): no disponible como URL en la información proporcionada
- Paper o blog de LittleBit-2: no disponible en la información proporcionada
