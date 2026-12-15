# protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.33bpw-channel

## Resumen

`protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.33bpw-channel` es un artefacto de investigación publicado por el usuario protoncracker que aplica una cuantización binaria block-wise LittleBit-2 a 0,33 bits por peso sobre una versión previamente ajustada con LoRA (fusionada) de `google/gemma-4-12B-it`. El ajuste fino se realizó sobre tres datasets de trazas: `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`.

El propio autor declara explícitamente que el modelo **no produce texto utilizable** y que se publica únicamente para que el resultado de la compresión pueda inspeccionarse. La perplejidad en held-out es de 3.899,7 frente a 86,5 del original (ratio 45,1), y la concordancia top-1 con el token más probable del original es del 25,2 %. En benchmarks de tarea (HellaSwag y Winogrande) el modelo está a nivel de azar.

Su relevancia es metodológica, no práctica: documenta con mediciones detalladas (KL por token, error relativo del hidden state por bloque, comparación con cuantizaciones Q8_0 y Q4_K_M del original) hasta dónde puede llevarse la factorización binaria en un transformer de 12B sensible al ruido de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base: google/gemma-4-12B-it) con cuantización binaria block-wise LittleBit-2 |
| Parámetros totales | 12B (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | LittleBit-2 a 0,33 bits por peso (block-wise); ficheros empaquetados `q4_0` y `q6_k` para la tabla de embeddings; conversión a GGUF denso para evaluación |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model-q4_0.safetensors`, `model-q6_k.safetensors`); conversión a GGUF denso para llama.cpp |
| Tamaño del repositorio | 2,3 GB |
| Fichero empaquetado | 1,02 GB (q4_0) / 1,28 GB (q6_k) |
| Modelo base | google/gemma-4-12B-it (fine-tune LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer de 12.000 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA que posteriormente se fusionó, usando tres datasets de trazas de conversación y código (`PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace`, `armand0e/claude-fable-5-claude-code`). Después se aplicó la compresión LittleBit-2, un método experimental de factorización binaria por bloques que lleva los pesos a 0,33 bits por peso.

El autor documenta el error relativo del hidden state bloque a bloque: 0,350 tras el bloque 0, 0,430 tras el bloque 47, mínimo de 0,221 tras el bloque 2 y máximo de 0,586 tras el bloque 41. El fichero empaquetado se convierte a un checkpoint denso (`code/lb_dense.py`) y luego a GGUF para poder ejecutarse en llama.cpp; esa ruta densa no es más pequeña ni más rápida que el original, porque cada peso vuelve a ser una matriz ordinaria en bf16 (23,83 GB). No existe un motor que ejecute directamente el fichero empaquetado.

## Capacidades

- **Generación de texto: no funcional.** El autor indica explícitamente que el modelo no produce texto utilizable y que se publica solo para inspección del resultado.
- **Razonamiento, código y matemáticas: no evaluables.** El artefacto está a nivel de azar en HellaSwag y Winogrande.
- **Tool calling / function calling:** no disponible.
- **Agentes y razonamiento multi-paso:** no disponible.
- **Capacidades multilingües:** no disponible.
- **Capacidades especiales:** ninguna; es un artefacto de investigación sobre compresión, no un modelo desplegable.

## Casos de uso

- **Inspección de métodos de cuantización extrema:** el modelo sirve como referencia reproducible para estudiar el comportamiento de LittleBit-2 a 0,33 bpw sobre un transformer de 12B, comparando perplejidad, KL y concordancia top-1 frente al original.
- **Validación de pipelines de conversión a GGUF:** el flujo `lb_dense.py` → GGUF → llama.cpp permite verificar que el proceso de desempaquetado y conversión produce tensores con las formas correctas y que el motor los ejecuta sin errores.
- **Estudio de sensibilidad al ruido de cuantización:** las tablas del autor (Q8_0 con perplejidad 84,80 y KL 0,089; Q4_K_M con perplejidad 81,22 y KL 0,643) permiten calibrar cuánto degrada cada nivel de compresión en Gemma 4 12B-it.
- **Benchmarking de motores de inferencia:** los datos de throughput en A100 80 GB (5.056,94 tok/s de prompt y 55,80 tok/s de generación para q4_0; 5.954,47 y 55,82 para q6_k) sirven como línea base para comparar builds de llama.cpp.
- **Reproducción académica de resultados negativos:** documentar públicamente que una compresión a 0,33 bpw no es viable en esta arquitectura, con métricas completas por bloque en `blocks.jsonl`.
- **Auditoría de metodología de evaluación:** el autor advierte que la perplejidad puede bajar bajo ruido de cuantización en este texto, por lo que el artefacto ilustra por qué conviene leer KL y concordancia top-1 junto a la perplejidad.

## Benchmarks y rendimiento

Medidas en held-out (32 filas × 1024 tokens) para el modelo comprimido frente al original:

| Medida held-out | Comprimido | Original |
|---|---|---|
| Next-token loss | 8,2686 | 4,4607 |
| Perplejidad | 3.899,7 | 86,5 |
| Concordancia top-1 con el token más probable del original | 0,2520 | 1 |
| KL(original → comprimido), nats por token | 4,6784 | 0 |

Resultados en motor (llama.cpp f4f6f2e 2026-11-23, A100 80 GB, GGUF denso de 23,83 GB):

| Fichero empaquetado | Perplejidad (original: 86,27) | Concordancia top-1 | KL (nats/token) | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|
| q4_0 | 3.936,8 | 0,2495 | 4,7044 | 5.056,94 | 55,80 |
| q6_k | 3.921,7 | 0,2492 | 4,6875 | 5.954,47 | 55,82 |

Referencia del original cuantizado en el mismo motor (perplejidad sin cuantizar: 86,27):

| Cuantización del original | Perplejidad | KL (nats/token) | Concordancia top-1 |
|---|---|---|---|
| Q8_0 | 84,80 | 0,089 | 0,909 |
| Q4_K_M | 81,22 | 0,643 | 0,687 |

Velocidad comparada con el original bf16 GGUF (23,83 GB) en el mismo motor: prompt 6.015,25 tok/s y generación 55,75 tok/s en A100 80 GB. La diferencia con el modelo comprimido está dentro de la dispersión medida. En CPU de 44 núcleos, el original bf16 GGUF rinde 78,90 tok/s de prompt y 3,23 tok/s de generación; no se listan resultados del modelo comprimido en esa configuración.

Benchmarks de tarea: el autor indica que el modelo está a nivel de azar en HellaSwag (400 tareas) y Winogrande (500 tareas), medidas con los scorers integrados de llama.cpp.

## Requisitos de hardware

- **Fichero empaquetado:** 1,02 GB (q4_0) y 1,28 GB (q6_k), pero no existe motor que lo ejecute directamente.
- **GGUF denso (ruta de ejecución real):** 23,83 GB, idéntico en tamaño al original en bf16.
- **VRAM estimada:** al menos ~24 GB para cargar el GGUF denso en bf16; en la práctica requiere GPU de 40 GB o más para trabajar con holgura.
- **GPU recomendadas:** A100 80 GB son las únicas con mediciones publicadas (5.056,94 / 55,80 tok/s para q4_0; 5.954,47 / 55,82 tok/s para q6_k).
- **Consumer GPU:** no cabe en GPUs de consumo de 24 GB o menos en la ruta densa; el fichero empaquetado no es ejecutable.
- **Opciones de despliegue:** llama.cpp (build f4f6f2e 2026-11-23 para las mediciones publicadas) tras conversión con `code/lb_dense.py`. No se documentan vLLM, Ollama ni TGI.
- **Latencia y throughput:** generación de ~55,8 tok/s en A100 80 GB, equivalente al original bf16 en el mismo motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma-4-12b-it-fable5-sft-littlebit-0.33bpw-channel` (este) | 12B | no disponible | 3.899,7 (ratio 45,1) | apache-2.0 | Hugging Face |
| `gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` | 12B | no disponible | 1.911,4 (no utilizable como LM) | no disponible | Hugging Face |
| `google/gemma-4-12B-it` (original) | 12B | no disponible | 86,5 | no disponible | Hugging Face |

El autor señala que el modelo de la serie con menor perplejidad held-out es el de 0,55 bpw (1.911,4 frente a 86,5), que tampoco es utilizable como modelo de lenguaje.

## Limitaciones y advertencias

- **No es utilizable como modelo de lenguaje.** El autor lo declara explícitamente: el texto generado no es aprovechable y se publica solo para inspección.
- **Perplejidad 45 veces superior al original** (3.899,7 frente a 86,5) y concordancia top-1 del 25,2 % con el token más probable del original.
- **A nivel de azar en HellaSwag y Winogrande**, por lo que no puede usarse en tareas de razonamiento o comprensión.
- **El fichero empaquetado no se ejecuta en ningún motor conocido**; la única ruta de ejecución es la conversión a GGUF denso, que elimina la ganancia de compresión.
- **La ruta densa no es más pequeña ni más rápida** que el original: ocupa 23,83 GB y rinde igual dentro de la dispersión medida.
- **La perplejidad es una señal de calidad poco fiable en este modelo base:** el autor advierte que puede bajar bajo ruido de cuantización, por lo que deben leerse KL y concordancia top-1 junto a ella.
- **Sesgos y riesgos de alucinación:** no se documentan sesgos específicos, pero al no producir texto coherente cualquier salida debe considerarse no fiable.
- **Idiomas:** no disponible; no hay información sobre cobertura lingüística.
- **Restricciones de licencia:** apache-2.0 según la metadata del repositorio; el modelo base es de Google y su licencia específica no se detalla en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.33bpw-channel
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset `PawanKrd/claude-fable-5-code`: https://huggingface.co/datasets/PawanKrd/claude-fable-5-code
- Dataset `victor/fable-5-boeing-747-trace`: https://huggingface.co/datasets/victor/fable-5-boeing-747-trace
- Dataset `armand0e/claude-fable-5-claude-code`: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Modelo relacionado de la serie: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel
