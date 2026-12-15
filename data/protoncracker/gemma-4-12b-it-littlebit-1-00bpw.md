# protoncracker/gemma-4-12b-it-littlebit-1.00bpw

## Resumen

`protoncracker/gemma-4-12b-it-littlebit-1.00bpw` es un artefacto de investigación publicado por el usuario protoncracker que aplica la técnica de cuantización binaria block-wise LittleBit-2 al modelo `google/gemma-4-12B-it` hasta un presupuesto de 1,00 bits por peso. No es un modelo afinado ni un modelo utilizable: el propio autor lo describe explícitamente como un resultado experimental destinado a ser inspeccionado, no a ser desplegado.

El interés de la publicación es metodológico. Sirve como referencia empírica sobre los límites de la cuantización extrema en modelos de 12B parámetros, mostrando cómo la perplejidad y otras métricas de calidad se degradan de forma catastrófica cuando se comprime por debajo de un bit por peso. El repositorio ocupa 4,1 GB e incluye tanto los pesos empaquetados en formato LittleBit como conversiones densas a GGUF para su evaluación en llama.cpp.

La relevancia actual es acotada: no compite con modelos de producción, sino que documenta un punto de fallo concreto que investigadores en compresión de modelos pueden usar como cota inferior de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Gemma 4 12B-it); pesos factorizados en binario block-wise mediante LittleBit-2 |
| Parámetros totales | 12B (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 1,00 bits por peso (LittleBit-2, block-wise); el archivo empaquetado ocupa 1,93 GB (variante q4_0) o 2,19 GB (variante q6_k) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetado (LittleBit) y GGUF denso derivado (Q4_0 y Q6_K para la tabla de embeddings) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` sin ningún tipo de ajuste fino posterior. Sobre esos pesos se aplica LittleBit-2, un método experimental de factorización binaria por bloques que comprime cada matriz de pesos a aproximadamente un bit por parámetro. El autor indica que el modelo base es sensible al ruido de cuantización y que, incluso con cuantizaciones convencionales de 8 y 4 bits, la distribución de salida ya se altera de forma medible.

No se ha realizado entrenamiento adicional, RLHF ni DPO en esta variante. La única innovación técnica es la propia factorización LittleBit-2, y el autor no proporciona detalles sobre el algoritmo de factorización más allá de la referencia al método. El repositorio incluye un script `code/lb_dense.py` que reconstruye un checkpoint denso a partir del archivo empaquetado, paso necesario porque ningún motor de inferencia ejecuta directamente el formato LittleBit.

## Capacidades

- El modelo no produce texto utilizable. El autor lo declara explícitamente: "This compressed model does not produce usable text".
- No se ha verificado soporte de tool calling, function calling ni razonamiento multi-paso en esta variante.
- No hay evidencia de capacidades multilingües funcionales tras la compresión.
- No se ha documentado ningún modo de razonamiento ni capacidad especial (visión, audio, etiquetas think) operativa en el artefacto comprimido.
- Las capacidades heredadas del modelo base (Gemma 4 12B-it) no son recuperables a este nivel de compresión, según las métricas publicadas.

## Casos de uso

Los casos de uso prácticos son muy limitados porque el modelo no genera texto utilizable. Los escenarios realistas son de investigación:

- Inspección de artefactos de cuantización extrema: investigadores que desarrollan métodos de compresión pueden cargar el archivo empaquetado y comparar métricas de perplejidad, KL y acuerdo top-1 frente a sus propios métodos, usando los números publicados como referencia.
- Reproducción de experimentos LittleBit-2: el script `code/lb_dense.py` permite reconstruir el checkpoint denso y verificar que las métricas del autor son reproducibles en llama.cpp con un build concreto (44d5087 de 2026-11-22).
- Estudio de sensibilidad a ruido de cuantización en Gemma 4 12B-it: la model card incluye una tabla comparativa con Q8_0 y Q4_K_M del modelo original, útil para calibrar cuánta degradación introduce cada nivel de compresión en este modelo base concreto.
- Benchmark de motores de inferencia: las mediciones de prompt processing (5.344 a 5.924 tok/s) y generación (55,76 a 55,79 tok/s) en A100 80 GB sirven para validar el rendimiento de llama.cpp en checkpoints densos de 23,83 GB.
- Docencia y divulgación: como ejemplo documentado de hasta dónde se puede comprimir un LLM antes de que deje de funcionar, con métricas de tarea (HellaSwag, Winogrande) que muestran el colapso hasta el nivel de azar.
- Análisis de error por bloque: el archivo `blocks.jsonl` del repositorio contiene el error relativo del estado oculto tras cada uno de los 48 bloques (mínimo 0,056 tras el bloque 15, máximo 0,522 tras el bloque 46), lo que permite estudiar qué capas son más sensibles a la factorización binaria.

## Benchmarks y rendimiento

Evaluación en texto reservado (32 filas reservadas x 1024 tokens), con la tabla de embeddings sin cuantizar:

| Medida | Comprimido | Original |
|---|---|---|
| Pérdida next-token | 9,8118 | 5,6389 |
| Perplejidad | 18.248,2 | 281,2 |
| Acuerdo top-1 con el token superior del original | 0,2460 | 1 |
| KL(original → comprimido), nats por token | 5,7553 | 0 |

Evaluación con la tabla de embeddings cuantizada del archivo enviado, convertido a GGUF denso y ejecutado en llama.cpp (build 44d5087, A100 80 GB):

| Archivo enviado | GGUF denso | Archivo empaquetado | Perplejidad (original: 281,28) | Acuerdo top-1 | KL (nats/token) | Prompt tok/s (pp512) | Generación tok/s (tg128) |
|---|---|---|---|---|---|---|---|
| q4_0 | 23,83 GB | 1,93 GB | 16.658,9 | 0,2471 | 5,7164 | 5.924,54 | 55,76 |
| q6_k | 23,83 GB | 2,19 GB | 18.053,5 | 0,2433 | 5,7633 | 5.344,32 | 55,79 |

Referencia del modelo original cuantizado en llama.cpp sobre el mismo texto reservado (perplejidad sin cuantizar: 281,28):

| Cuantización del original | Perplejidad | KL (nats/token) | Acuerdo top-1 |
|---|---|---|---|
| Q8_0 | 292,66 | 0,188 | 0,876 |
| Q4_K_M | 305,94 | 1,092 | 0,647 |

Benchmarks de tarea (llama.cpp, build 44d5087, GGUF denso del archivo enviado):

| Modelo | HellaSwag acc_norm | Winogrande | Tareas |
|---|---|---|---|
| Este modelo, archivo Q6_K (GGUF denso) | 26,0% (IC 95%: 21,9–30,5) | 49,2% (±2,2) | 400 / 500 |
| Original (GGUF bf16) | 51,2% (IC 95%: 46,4–56,1) | 57,0% (±2,2) | 400 / 500 |
| Original Q8_0 | 53,2% (IC 95%: 48,4–58,1) | 54,6% (±2,2) | 400 / 500 |
| Original Q4_K_M | 50,0% (IC 95%: 45,1–54,9) | 56,6% (±2,2) | 400 / 500 |
| Azar | 25% | 50% | — |

El modelo está en el nivel de azar en ambas tareas.

## Requisitos de hardware

- Archivo empaquetado: 1,93 GB (q4_0) o 2,19 GB (q6_k); cabe en cualquier GPU de consumo, pero ningún motor lo ejecuta directamente.
- Ruta densa (única vía de ejecución real): GGUF denso de 23,83 GB, equivalente al modelo original en tamaño y velocidad. Requiere al menos 24 GB de VRAM para bf16 completo; en A100 80 GB se midieron 5.344–5.924 tok/s de prompt processing y ~55,8 tok/s de generación.
- GPU recomendadas para la ruta densa: A100 80 GB (medido), H100, o GPUs de consumo de 24 GB con cuantización adicional del GGUF denso.
- En consumer GPU (RTX 4090, 24 GB) el GGUF denso cabe justo en bf16; con cuantización Q4/Q6 adicional cabría en GPUs de 16 GB, pero la calidad ya degradada empeoraría más.
- Opciones de despliegue: llama.cpp (build 44d5087 de 2026-11-22 es el usado en las mediciones). No hay soporte conocido en vLLM, Ollama ni TGI para el formato LittleBit empaquetado.
- Latencia y throughput: idénticos al modelo original en la ruta densa (55,76–55,79 tok/s de generación y 5.344–5.924 tok/s de prompt en A100 80 GB), porque la ruta densa no está comprimida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `protoncracker/gemma-4-12b-it-littlebit-1.00bpw` (este) | 12B | No disponible | Apache 2.0 | No utilizable (perplejidad 18.248,2) |
| `protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` | 12B | No disponible | No disponible | No utilizable (perplejidad 1.911,4 frente a 86,5 del original) |
| `google/gemma-4-12B-it` (original) | 12B | No disponible | Apache 2.0 | Utilizable (perplejidad 281,2) |
| `google/gemma-4-12B-it` Q4_K_M (llama.cpp) | 12B | No disponible | Apache 2.0 | Utilizable con degradación moderada (perplejidad 305,94, KL 1,092) |

La comparativa relevante es con el propio modelo base y sus cuantizaciones convencionales: a 1 bit por peso la perplejidad es 65 veces la del original, mientras que a 4 bits (Q4_K_M) la perplejidad apenas sube un 8,8%.

## Limitaciones y advertencias

- El modelo no produce texto utilizable; el autor lo declara explícitamente y las métricas lo confirman (HellaSwag y Winogrande en el nivel de azar).
- La perplejidad es un indicador pobre de calidad en este modelo base: el autor advierte que puede caer bajo ruido de cuantización, por lo que hay que leer KL y acuerdo top-1 junto a ella.
- El archivo empaquetado no se ejecuta en ningún motor estándar; la única ruta de ejecución real es la conversión a GGUF denso, que pierde toda la compresión (23,83 GB, igual que el original).
- El error relativo del estado oculto crece de 0,157 tras el bloque 0 a 0,396 tras el bloque 47, con un máximo de 0,522 tras el bloque 46; la degradación no es uniforme por capas.
- La licencia Apache 2.0 declarada por el autor no exime de las restricciones de uso del modelo base `google/gemma-4-12B-it`, cuyos términos propios deben respetarse al redistribuir derivados.
- No hay información sobre sesgos, idiomas o riesgos de alucinación específicos de esta variante; en cualquier caso, el modelo no es apto para producción.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso fuera del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/protoncracker/gemma-4-12b-it-littlebit-1.00bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante relacionada mencionada en la model card: `protoncracker/gemma-4-12b-it-fable5-sft-littlebit-0.55bpw-channel` (sin URL directa en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
