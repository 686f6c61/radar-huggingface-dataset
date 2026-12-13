# noMushroom/samrpo-table6_adaptive-saw_s44

## Resumen

samrpo-table6_adaptive-saw_s44 es un checkpoint de investigación publicado por el usuario noMushroom como parte de los experimentos SA-MRPO (una variante de optimización de política con múltiples recompensas aplicada a razonamiento matemático). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de 7.615.616.512 parámetros, y se ha afinado mediante aprendizaje por refuerzo con una recompensa adaptativa que combina corrección de la respuesta y una penalización cuadrática de longitud entre 1024 y 2048 tokens.

El interés del checkpoint es fundamentalmente metodológico: documenta el efecto de una recompensa de longitud adaptativa sobre el equilibrio entre precisión y verbosidad en tareas de matemáticas. El autor lo vincula explícitamente a las tablas 4 y 6 y a las figuras 2-3 de su publicación de código, e incluye una evaluación externa con decodificación greedy sobre AIME24, AMC23, MATH500 y Minerva.

No se trata de un modelo de propósito general ni de un lanzamiento de producto: es un artefacto reproducible (semilla 44, configuración `samrpo/configs/table6_adaptive.yaml`) pensado para investigadores que quieran replicar o comparar el entrenamiento. La licencia MIT facilita su reutilización, pero su rendimiento en matemáticas (45,97 % de media) está por debajo del modelo base del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (límite de respuesta en entrenamiento y evaluación: 4096 tokens) |
| Tipos de cuantizacion | Pesos publicados en float32; no se documentan variantes GGUF, AWQ ni GPTQ |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del destilado DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros. Sobre esa base se aplica un ajuste fino por aprendizaje por refuerzo con el método SAW (una de las variantes del marco SA-MRPO), usando múltiples recompensas. En esta configuración concreta la recompensa combina la corrección de la respuesta con una penalización cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, es decir, un esquema de razonamiento adaptativo que desincentiva respuestas demasiado cortas o demasiado largas.

El entrenamiento consistió en una única época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de 4096 tokens por respuesta. La semilla empleada fue 44. No se documentan en la información disponible detalles sobre composición exacta del dataset, uso de DPO, RLHF adicional ni innovaciones de decodificación (por ejemplo, decodificación especulativa). El repositorio contiene la política final en float32.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con modo de razonamiento extendido heredado del destilado de DeepSeek-R1 (etiquetas think).
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con control de longitud de respuesta gracias a la recompensa adaptativa.
- Generación de cadenas de razonamiento acotadas: el entrenamiento favorece respuestas en el rango de 1024 a 2048 tokens.
- Conversación multi-turno: la etiqueta `conversational` figura entre las del modelo, aunque no se detalla el formato de plantilla.
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o multi-step tool use: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Investigación en aprendizaje por refuerzo con múltiples recompensas: el checkpoint sirve como referencia reproducible (semilla 44, configuración `table6_adaptive.yaml`) para comparar curvas de precisión frente a longitud de respuesta en experimentos SA-MRPO.
- Reproducción de resultados académicos: permite replicar las tablas 4 y 6 y las figuras 2-3 del código publicado ejecutando `python -m samrpo.evaluate --model noMushroom/samrpo-table6_adaptive-saw_s44`.
- Evaluación de control de verbosidad: útil para estudiar cómo una penalización cuadrática de longitud afecta a la precisión en MATH500 y Minerva, donde el modelo promedia 583 y 528 tokens por respuesta respectivamente.
- Generación de soluciones matemáticas paso a paso en entornos educativos: el modelo produce razonamientos estructurados con etiquetas think, adecuados para mostrar el proceso, no solo el resultado.
- Baseline para comparativas de destilados de razonamiento: sirve como punto de partida frente a otros checkpoints del mismo linaje Qwen2-7B en tareas de competición matemática.
- Prototipado de pipelines de evaluación con transformers y TGI: al ser compatible con text-generation-inference, puede desplegarse en un servicio de inferencia para pruebas internas de prompts matemáticos.
- Estudio de la relación entre longitud de respuesta y acierto: los datos de respuesta media por benchmark permiten analizar si el modelo "piensa de más" en problemas fáciles.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios por respuesta |
|---|---|---|---|
| AIME24 | 30 | 20,00 | 1428 |
| AMC23 | 83 | 61,45 | 857 |
| MATH500 | 500 | 75,20 | 583 |
| Minerva | 272 | 27,21 | 528 |
| Media | — | 45,97 | 849 |

No se han publicado en la información disponible resultados comparativos directos con el modelo base ni con otros checkpoints del mismo experimento.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más memoria para el contexto; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- En bfloat16 (conversión manual): alrededor de 15,2 GB de pesos, viable en una RTX 4090 (24 GB) o L40S con margen limitado para el KV cache.
- En cuantización de 8 bits: en torno a 8 GB; en 4 bits, en torno a 4-5 GB, lo que permitiría ejecución en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080). No se publican pesos cuantizados oficiales.
- Despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles. Para llama.cpp u Ollama sería necesario convertir los pesos a GGUF por cuenta propia.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el repositorio ocupa 30,5 GB, coherente con pesos en float32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media en benchmarks citados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-saw_s44 | 7,62 B | No disponible | 45,97 % (AIME24, AMC23, MATH500, Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,62 B | No disponible en la información proporcionada | No disponible en la información proporcionada | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | No disponible | No disponible | No disponible | MIT (presumible, no confirmado) | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables dentro de la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Rendimiento matemático moderado: 20 % en AIME24 y 27,21 % en Minerva indican que el ajuste RL no ha elevado la capacidad por encima de lo esperable en un destilado de 7B; no debe presentarse como un modelo de altas prestaciones.
- Posible degradación respecto al modelo base: al ser un checkpoint de investigación con una sola época y 149 pasos, no se garantiza que supere al DeepSeek-R1-Distill-Qwen-7B original; no se aportan datos que lo confirmen.
- Sesgos conocidos: no documentados en la información disponible; al heredar el corpus del modelo base, es probable que arrastre sesgos de este, pero no hay evidencia publicada en la ficha.
- Riesgo de alucinación: inherente a los modelos de razonamiento; las cadenas de pensamiento pueden contener pasos plausibles pero incorrectos, especialmente en problemas de competición.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se realizó sobre DeepScaleR-Preview, de orientación matemática en inglés, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: MIT, uso comercial permitido, pero sin garantías; conviene conservar el aviso de copyright y verificar la licencia del modelo base.
- Caveat de producción: pesos en float32 (30,5 GB), sin cuantizaciones oficiales; requiere conversión y validación propias antes de desplegar en infraestructura limitada.
- Ausencia de datos sobre tool calling, agentes y contexto máximo: no debe asumirse su disponibilidad sin verificación empírica.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de terceros sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-saw_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de código SA-MRPO: no disponible en la información proporcionada (la model card referencia `samrpo/configs/table6_adaptive.yaml` y el comando `python -m samrpo.evaluate`, pero no incluye URL)
- Paper o blog del método SA-MRPO: no disponible en la información proporcionada
