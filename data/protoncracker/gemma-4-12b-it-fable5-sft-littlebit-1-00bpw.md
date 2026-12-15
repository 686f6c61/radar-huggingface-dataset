# protoncracker/gemma-4-12b-it-fable5-sft-littlebit-1.00bpw

## Resumen

`protoncracker/gemma-4-12b-it-fable5-sft-littlebit-1.00bpw` es un artefacto de investigación publicado por el usuario protoncracker que aplica la técnica de cuantización binaria experimental LittleBit-2 (block-wise, 1,00 bits por peso) sobre un fine-tune LoRA (fusionado) de `google/gemma-4-12B-it`. El fine-tune se realizó sobre tres datasets de trazas de código y razonamiento etiquetados como "fable-5": `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`.

El modelo no es funcional como modelo de lenguaje. El propio autor lo declara explícitamente: la perplejidad en held-out es de 2.294,8 frente a 86,5 del original (ratio 26,5), la concordancia top-1 con el token original es del 26,5 % y la divergencia KL es de 4,17 nats por token. El texto generado no es utilizable y el rendimiento en benchmarks de tarea (HellaSwag, Winogrande) está en el nivel del azar. Se publica para que la medición sea inspeccionable, no para su uso.

Su relevancia es metodológica: documenta con detalle el efecto de la cuantización binaria extrema sobre un modelo de 12B sensible al ruido de cuantización, e incluye comparativas con cuantizaciones convencionales (Q8_0, Q4_K_M) del mismo fine-tune. El repositorio ocupa 4,1 GB y contiene pesos empaquetados más tablas de embeddings cuantizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: google/gemma-4-12B-it); factorización binaria block-wise LittleBit-2 |
| Parámetros totales | 12B (modelo base; el artefacto empaquetado ocupa 1,93 GB en q4_0 y 2,19 GB en q6_k) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | LittleBit-2 a 1,00 bits por peso (block-wise); tablas de embeddings en Q4_0 y Q6_K; checkpoint denso convertible a GGUF |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetado (`model-q4_0.safetensors`, `model-q6_k.safetensors`) y GGUF denso derivado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de 12.000 millones de parámetros. Sobre él se aplicó un fine-tune con LoRA que posteriormente se fusionó, usando tres datasets de trazas: `PawanKrd/claude-fable-5-code`, `victor/fable-5-boeing-747-trace` y `armand0e/claude-fable-5-claude-code`. Después se aplicó la compresión LittleBit-2, un método experimental de factorización binaria por bloques que reduce los pesos a 1,00 bits por peso.

La model card reporta el error relativo del estado oculto por bloque: 0,159 tras el bloque 0, mínimo de 0,056 tras el bloque 15, máximo de 0,519 tras el bloque 41 y 0,404 tras el bloque 47. El detalle por bloque está en `blocks.jsonl`. No se especifican el número de tokens de entrenamiento, la composición detallada de los datasets ni si hubo RLHF o DPO.

Un punto técnico relevante: el archivo empaquetado no se ejecuta directamente en ningún motor. Para evaluarlo se convirtió a un checkpoint denso (`code/lb_dense.py`) y luego a GGUF. Ese GGUF denso tiene el mismo tamaño que el original (23,83 GB) porque cada peso vuelve a ser una matriz ordinaria en bf16; por tanto, no aporta ninguna ventaja de tamaño ni de velocidad en inferencia.

## Capacidades

- Generación de texto: nominalmente heredada del modelo base, pero en la práctica no utilizable (perplejidad 27 veces la del original; texto generado no usable según el autor).
- Razonamiento y código: el fine-tune se orientó a trazas de código, pero la compresión destruye la capacidad; no hay evidencia de que funcione.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no es funcional.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Inspección de metodología de cuantización: sí es su propósito real, con métricas de perplejidad, KL, concordancia top-1 y error relativo por bloque.

## Casos de uso

- Investigación sobre cuantización binaria extrema: el artefacto sirve para reproducir y auditar las métricas de LittleBit-2 a 1,00 bpw sobre un modelo de 12B, comparando perplejidad, KL y concordancia top-1 frente al original.
- Estudio de sensibilidad a ruido de cuantización: la model card incluye mediciones del original en Q8_0 (perplejidad 84,80, KL 0,089, concordancia 0,909) y Q4_K_M (perplejidad 81,22, KL 0,643, concordancia 0,687), útiles para calibrar umbrales de calidad.
- Análisis de error por bloque: `blocks.jsonl` permite estudiar cómo crece el error relativo del estado oculto a lo largo de las 48 capas y localizar los bloques más sensibles.
- Validación de pipelines de conversión: el flujo empaquetado → denso (`lb_dense.py`) → GGUF → llama.cpp sirve para probar herramientas de conversión y medición en motores estándar.
- Benchmarking de motores de inferencia: las mediciones en A100 40 GB (6.229,09 tok/s de prompt, 48,13 tok/s de generación) y A100 80 GB (5.479,36 tok/s de prompt, 55,76 tok/s de generación) permiten comparar builds de llama.cpp.
- Docencia y divulgación: ejemplo documentado de por qué la perplejidad aislada es una señal pobre de calidad cuando hay ruido de cuantización, y de por qué hay que leer KL y concordancia top-1 junto a ella.

## Benchmarks y rendimiento

Mediciones de held-out (32 filas × 1.024 tokens):

| Medida | Comprimido | Original |
|---|---|---|
| Pérdida next-token | 7,7384 | 4,4607 |
| Perplejidad | 2.294,8 | 86,5 |
| Concordancia top-1 con el token original | 0,2654 | 1 |
| KL(original → comprimido), nats por token | 4,1715 | 0 |

Mediciones en llama.cpp sobre el GGUF denso del archivo publicado:

| Archivo | Dispositivo | GGUF denso | Archivo empaquetado | Perplejidad (original) | Concordancia top-1 | KL (nats/token) | Build | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|---|---|---|---|
| q4_0 | A100 40 GB | 23,83 GB | 1,93 GB | 2.334,9 (86,27) | 0,2651 | 4,2036 | c212d25 2026-11-23 | 6.229,09 | 48,13 |
| q6_k | A100 80 GB | 23,83 GB | 2,19 GB | 2.291,9 (86,27) | 0,2621 | 4,1757 | f4f6f2e 2026-11-23 | 5.479,36 | 55,76 |

Cuantización del original fine-tune en llama.cpp (build f4f6f2e 2026-11-23):

| Cuantización del original | Perplejidad | KL al original sin cuantizar (nats/token) | Concordancia top-1 |
|---|---|---|---|
| Q8_0 | 84,80 | 0,089 | 0,909 |
| Q4_K_M | 81,22 | 0,643 | 0,687 |

Benchmarks de tarea: medidos con los scorers integrados de llama.cpp (`llama-perplexity --hellaswag` y `--winogrande`), el modelo está en el nivel del azar tanto en HellaSwag (400 tareas) como en Winogrande (500 tareas). La tabla de resultados numéricos aparece truncada en la información disponible.

Referencia de velocidad del original en el mismo motor: en A100 40 GB, el GGUF bf16 original (23,83 GB) da 6.014,33 tok/s de prompt y 48,14 tok/s de generación; en A100 80 GB, 6.015,25 y 55,75 tok/s. En CPU de 44 núcleos, el original da 78,90 tok/s de prompt y 3,23 tok/s de generación.

## Requisitos de hardware

- VRAM para inferencia: el archivo empaquetado ocupa 1,93 GB (q4_0) o 2,19 GB (q6_k), pero no existe motor que lo ejecute directamente; el GGUF denso necesario ocupa 23,83 GB.
- GPU recomendadas: A100 40 GB y A100 80 GB son las configuraciones medidas. El GGUF denso de 23,83 GB cabe en GPUs con 24 GB o más de VRAM (por ejemplo RTX 3090/4090) si se deja margen para el contexto.
- GPU de consumo: el archivo empaquetado no es ejecutable en su forma actual; el denso requiere al menos 24 GB de VRAM para cargar los pesos.
- Opciones de despliegue: llama.cpp (probado con builds c212d25, f4f6f2e y 44d5087); vLLM, Ollama y TGI no están reportados en la información disponible.
- Latencia y throughput: en A100 40 GB, 6.229,09 tok/s de prompt y 48,13 tok/s de generación; en A100 80 GB, 5.479,36 tok/s de prompt y 55,76 tok/s de generación. Son cifras idénticas a las del original, porque la ruta densa no comprime nada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad held-out | Licencia | Estado |
|---|---|---|---|---|---|
| gemma-4-12b-it-fable5-sft-littlebit-1.00bpw | 12B | no disponible | 2.294,8 | apache-2.0 | Experimental, no usable |
| gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel | 12B | no disponible | 1.911,4 | no disponible | Experimental, no usable (referenciado en la model card) |
| google/gemma-4-12B-it (original) | 12B | no disponible | 86,5 | no disponible en la información | Funcional |
| Fine-tune original sin comprimir | 12B | no disponible | 86,27 | no disponible en la información | Funcional |

La model card indica que el modelo comprimido de esta serie con menor perplejidad held-out es `gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel`, con 1.911,4 frente a 86,5 de su original, y que tampoco es utilizable como modelo de lenguaje.

## Limitaciones y advertencias

- El modelo no funciona como modelo de lenguaje: perplejidad 27 veces la del original, concordancia top-1 del 26,5 % y texto generado no utilizable.
- Está en el nivel del azar en HellaSwag y Winogrande.
- El archivo empaquetado no se puede ejecutar en ningún motor; solo la ruta densa (23,83 GB) es ejecutable, y no ofrece ventajas de tamaño ni velocidad.
- La perplejidad aislada es una señal pobre de calidad en este modelo: puede bajar bajo ruido de cuantización, por lo que hay que leer KL y concordancia top-1 junto a ella.
- Gemma 4 12B-it es sensible al ruido de cuantización; incluso Q8_0 y Q4_K_M alteran la distribución de salida.
- Riesgo de alucinación: no aplica en sentido práctico, ya que la salida no es coherente.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: apache-2.0 según la model card, pero el modelo base puede tener términos adicionales no reflejados en la información proporcionada.
- Es un artefacto de investigación: no debe desplegarse en producción bajo ninguna circunstancia.
- No hay información sobre sesgos, contexto máximo ni composición detallada de los datasets de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-fable5-sft-littlebit-1.00bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset `PawanKrd/claude-fable-5-code`
- Dataset `victor/fable-5-boeing-747-trace`
- Dataset `armand0e/claude-fable-5-claude-code`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
