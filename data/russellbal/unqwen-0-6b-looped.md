# russellbal/unQwen-0.6B-Looped

## Resumen
unQwen-0.6B-Looped es una variante de los pesos base de Qwen3-0.6B-Base, publicada por el usuario russellbal (con referencias en la model card al proyecto uncloseai), que aplica una tecnica de profundidad recurrente (depth-recurrent / looped transformer) para incrementar el calculo en tiempo de inferencia sin anadir parametros nuevos. El modelo mantiene los 596.049.920 parametros del checkpoint original y reutiliza bloques concretos de la red (L03-06, L11-12 y L15-16) en multiples pasadas controladas por un parametro K.

La propuesta es relevante porque permite explorar test-time compute en un modelo denso pequeno (arquitectura Qwen3 de 28 capas con GQA) sin cambiar el numero de pesos ni el formato: K=1 reproduce la salida nativa con diferencia maxima 0.0, y K=2 mejora la puntuacion normalizada por longitud en el benchmark interno del autor frente al modelo base sin modificar. Es un experimento de investigacion orientado a evaluar si iterar capas seleccionadas mejora el rendimiento en tareas de conocimiento y razonamiento de opcion multiple con un coste computacional adicional moderado.

El modelo se distribuye en safetensors bajo licencia Apache 2.0, esta etiquetado solo para ingles y requiere un script auxiliar (unloop_runtime.py) para ejecutar las pasadas recursivas con K >= 2.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (28 capas), modificado con profundidad recurrente por bandas (looped transformer) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; la cuantizacion dependeria de herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-0.6B-Base, un transformer denso de 28 capas con atencion por grupos de consultas (GQA). Sobre esa base se aplica un esquema de "multi-band depth-recurrent": determinadas bandas de capas (por defecto L03-06, L11-12 y L15-16) se ejecutan de forma repetida K veces durante la inferencia. Con K=1 el comportamiento coincide exactamente con el modelo nativo (diferencia maxima 0.000000e+00); con K>=2 se emplea el runtime unloop_runtime.py, que gestiona la reutilizacion de capas mediante un VirtualSlotCache.

La model card no detalla el proceso de entrenamiento ni el volumen de datos utilizados; no se indica si hubo ajuste fino adicional, RLHF o DPO. El interes tecnico reside en el mecanismo de test-time compute: el coste de inferencia crece con K sin incrementar el numero de parametros almacenados. Segun las mediciones del autor, K=2 ofrece el mejor equilibrio (mejora en la puntuacion normalizada por longitud y en BPB sobre Wikipedia limpia), mientras que K=3 y K=4 degradan progresivamente el BPB.

## Capacidades
- Generacion de texto en ingles con el modelo base Qwen3-0.6B-Base.
- Razonamiento de opcion multiple y respuesta a preguntas factuales (evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag).
- Calculo adicional en tiempo de inferencia mediante repeticion controlada de bandas de capas (parametro K).
- Compatibilidad directa con la API de transformers para K=1 (salida identica al checkpoint base).
- Ejecucion con K>=2 mediante el script unloop_runtime.py y VirtualSlotCache.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso
- Investigacion sobre test-time compute: usar K=2 o K=3 para estudiar como escala el rendimiento al repetir capas sin anadir parametros, comparando curvas de BPB y exactitud en tareas de opcion multiple.
- Evaluacion comparativa de arquitecturas looped: replicar el benchmark interno del autor (250 preguntas por tarea de ARC-Easy, ARC-Challenge, PIQA y HellaSwag) para validar si la profundidad recurrente aporta ventajas frente al modelo base.
- Prototipado de modelos pequenos para entornos con recursos limitados: 596 millones de parametros permiten experimentar en GPU de consumo mientras se evalua el efecto de K en latencia y calidad.
- Analisis de eficiencia energetica y computacional: medir el trade-off entre pasadas adicionales (K) y mejora de metrica en un transformer denso de 28 capas.
- Base para experimentos de destilacion o ajuste fino: partir de los pesos looped como inicializacion en estudios sobre reutilizacion de capas.
- Validacion de infraestructura de inferencia personalizada: integrar unloop_runtime.py en pipelines de evaluacion propios para comprobar la reproducibilidad de K=1 frente a transformers nativo.

## Benchmarks y rendimiento
El autor publica un benchmark interno con n=1.000 preguntas (250 de ARC-Easy test, 250 de ARC-Challenge test, 250 de PIQA validation con formato Question:/Answer: y 250 de HellaSwag validation con prefijo activity_label:), indices 600..849 y BOS nativo, mas cuatro extractos de prosa de Wikipedia limpia para medir BPB.

| Configuracion | Raw (/1000) | Normalizado por longitud (/1000) | BPB Wikipedia limpia |
|---|---:|---:|---:|
| Base sin modificar (Qwen/Qwen3-0.6B-Base, K=1) | 502 | 546 | No disponible |
| Checkpoint de partida (unQwen3-0.6B-Base v3, K=1) | 543 | 569 | 0.7298 |
| unQwen3-0.6B-Base (K=1) | 542 | 582 | 0.7279 |
| unQwen3-0.6B-Base (K=2) | 542 | 594 | 0.7266 |
| unQwen3-0.6B-Base (K=3) | 530 | 595 | 0.7383 |
| unQwen3-0.6B-Base (K=4) | 505 | 562 | 0.7591 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones del autor en un conjunto propio y no son directamente comparables con evaluaciones publicas de terceros.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 596 millones de parametros en bfloat16, el peso del modelo ocupa aproximadamente 1,2 GB, a lo que hay que sumar la cache KV y el overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es viable en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en A100/H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en bfloat16 (estimacion no confirmada por el autor).
- Opciones de despliegue: transformers (K=1 nativo); para K>=2 es necesario cargar unloop_runtime.py y usar generate_looped con el VirtualSlotCache. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cualitativamente, el coste aumenta con K al repetir bandas de capas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unQwen-0.6B-Looped | 596.049.920 | No disponible | Transformer denso con profundidad recurrente (K configurable) | Apache 2.0 | Hugging Face (russellbal/unQwen-0.6B-Looped) |
| Qwen/Qwen3-0.6B-Base | 596.049.920 | No disponible en la informacion proporcionada | Transformer denso GQA de 28 capas | Apache 2.0 | Hugging Face |
| unQwen3-0.6B-Base (v3, K=1) | No disponible | No disponible | Checkpoint previo de la misma linea | Apache 2.0 (segun la model card citada) | Repositorio uncloseai/unQwen3-0.6B-Base segun la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles segun la etiqueta de idioma del repositorio; el rendimiento en castellano no esta documentado.
- El benchmark publicado es interno, con n=1.000 y mediciones del propio autor; no sustituye a evaluaciones estandarizadas como MMLU o GSM8K.
- K=3 y K=4 empeoran el BPB (0.7383 y 0.7591 frente a 0.7266 con K=2), por lo que el beneficio de la recursion no es monotono.
- Para K>=2 es obligatorio usar unloop_runtime.py; no hay integracion documentada con servidores de inferencia habituales (vLLM, TGI, llama.cpp).
- Riesgo de alucinacion inherente a un modelo base de 0,6B sin ajuste instructivo documentado.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-0.6B-Base hereda los del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse LICENSE y NOTICE segun indica la model card.
- El repositorio tiene pocas descargas (46) y likes (2), y fue creado el 28 de diciembre de 2026; se trata de un experimento reciente y poco validado por la comunidad.
- La model card cita el repositorio uncloseai/unQwen3-0.6B-Base en el ejemplo de codigo, distinto del ID russellbal/unQwen-0.6B-Looped; conviene verificar que pesos y script se cargan desde el repositorio correcto.

## Enlaces
- Hugging Face: https://huggingface.co/russellbal/unQwen-0.6B-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio citado en la model card para el ejemplo de codigo: https://huggingface.co/uncloseai/unQwen3-0.6B-Base
