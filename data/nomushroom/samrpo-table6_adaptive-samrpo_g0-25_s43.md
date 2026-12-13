# noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s43

## Resumen

samrpo-table6_adaptive-samrpo_g0.25_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas) aplicados sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino mediante RL sobre una base de 7.615.616.512 parametros con arquitectura Qwen2, orientado a tareas de razonamiento matematico.

El checkpoint corresponde a la configuracion adaptativa del metodo: recompensa por correccion combinada con una recompensa cuadratica de longitud con ventana (L_min, L_max) = (1024, 2048) tokens, factor gamma = 0.25 y semilla 43. Se entreno durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de 4096 tokens por respuesta.

Su relevancia es fundamentalmente academica: sirve como artefacto reproducible para la Tabla 6 y la Figura 2 del trabajo asociado a SA-MRPO, y permite a investigadores replicar o comparar el efecto de las recompensas de longitud sobre el comportamiento de razonamiento de un modelo destilado de R1. No esta pensado como modelo de produccion, y de hecho no cuenta con descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el limite de respuesta usado en entrenamiento y evaluacion es de 4096 tokens) |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32; al ser un modelo transformers estandar admite cuantizacion posterior con herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 con aproximadamente 7.600 millones de parametros. Sobre esa base, el checkpoint aplica SA-MRPO, un esquema de aprendizaje por refuerzo con multiples recompensas. En esta configuracion concreta, la recompensa combina un termino de correccion (verificacion de la respuesta final) con una recompensa cuadratica sobre la longitud de la respuesta, acotada a la ventana de 1024 a 2048 tokens con gamma = 0.25. El objetivo declarado del experimento es el razonamiento adaptativo: incentivar respuestas mas cortas cuando el problema lo permite sin penalizar la correccion.

El entrenamiento se realizo durante una sola epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso y una tasa de aprendizaje de 1e-6, con un limite de generacion de 4096 tokens. El repositorio contiene la politica final en float32. La model card no detalla la composicion completa del dataset, el esquema exacto de optimizacion ni si hubo fases adicionales de SFT o DPO; esa informacion no esta disponible.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredados del modelo destilado de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas de competicion (AIME, AMC, MATH, Minerva), que es el dominio objetivo del entrenamiento.
- Generacion de cadenas de razonamiento largas, con un comportamiento de longitud modulado por la recompensa de longitud del entrenamiento.
- Capacidad multilingue: no documentada en la model card; se desconoce el alcance real.
- Tool calling y function calling: no documentado ni verificado.
- Soporte de agentes y razonamiento multi-paso mas alla de la cadena de pensamiento interna: no documentado.
- Modo thinking: el modelo base emplea etiquetas think en sus salidas; este checkpoint conserva ese formato de razonamiento.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion en RL con multiples recompensas: el checkpoint sirve como punto de comparacion reproducible para estudiar como una recompensa de longitud acotada afecta a la precision y a la verbosidad en tareas de matematicas, usando el codigo de evaluacion `samrpo.evaluate`.
- Reproduccion de resultados academicos: permite regenerar las cifras de la Tabla 6 y la Figura 2 del trabajo SA-MRPO con la semilla 43 y la configuracion `table6_adaptive.yaml`.
- Analisis de eficiencia de razonamiento: con una media de 596 tokens de respuesta en la evaluacion externa, es util para estudiar el compromiso entre coste de inferencia y precision en modelos de razonamiento.
- Generacion de soluciones matematicas paso a paso en entornos educativos de investigacion: el modelo produce cadenas de razonamiento completas que pueden analizarse para detectar errores intermedios.
- Baseline para experimentos de destilacion o ajuste posterior: al estar publicado en float32 y con licencia MIT, puede servir como inicializacion para nuevos ciclos de RL o SFT.
- Evaluacion comparativa de estrategias de decodificacion: util para medir el efecto del decodificado voraz frente a muestreo en benchmarks de matematicas con limite de 4096 tokens.

## Benchmarks y rendimiento

Resultados de evaluacion externa publicados en la model card, con decodificado voraz y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 20,00 | 743 |
| AMC23 | 83 | 50,60 | 640 |
| MATH500 | 500 | 71,40 | 515 |
| Minerva | 272 | 23,90 | 485 |
| Media | | 41,48 | 596 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints SA-MRPO ni frente al modelo base en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 30 GB solo para los pesos (7.615.616.512 parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica requiere GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100).
- En bfloat16: aproximadamente 15 GB de pesos, viable en una RTX 4090 (24 GB) o L40S con margen para contexto moderado.
- En cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4-5 GB, lo que permite ejecucion en GPU consumer de 8-12 GB, aunque la cuantizacion no esta documentada por el autor y debe validarse empiricamente.
- Despliegue: compatible con transformers (uso indicado en la model card) y, al ser un modelo Qwen2 estandar, previsiblemente con vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF; estas ultimas rutas no estan verificadas por el autor.
- Latencia y throughput: no disponibles. Como referencia, la evaluacion publicada genera respuestas de 485 a 743 tokens de media con decodificado voraz, lo que condiciona el coste por consulta en tareas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.25_s43 | 7,6 B | no disponible | RL multi-recompensa sobre R1-Distill-Qwen-7B | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | no disponible en esta ficha | Destilacion de razonamiento de R1 sobre Qwen2 | MIT | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (ampliable) | SFT + preferencias, uso general | Apache 2.0 | Hugging Face |

La comparacion de rendimiento frente al modelo base y frente a Qwen2.5-7B-Instruct no esta disponible en la informacion proporcionada; la model card solo reporta los resultados absolutos de la tabla anterior.

## Limitaciones y advertencias

- Modelo de investigacion sin descargas ni validacion comunitaria: no hay evidencia externa de robustez en produccion.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados, especialmente fuera del dominio matematico para el que fue ajustado.
- El entrenamiento se limita a una epoca y 149 pasos sobre DeepScaleR-Preview; el ajuste RL puede haber degradado capacidades generales del modelo base no evaluadas en la model card.
- Idiomas soportados no documentados: no se recomienda asumir un rendimiento multilingue equivalente al del modelo base sin evaluacion propia.
- Longitud de contexto no especificada; el limite de 4096 tokens documentado corresponde a la generacion durante entrenamiento y evaluacion, no necesariamente a la ventana maxima del modelo.
- Sin datos sobre sesgos, filtrado de seguridad ni alineacion; el checkpoint no incorpora salvaguardas documentadas.
- Licencia MIT para los pesos, coherente con la del modelo base; aun asi, conviene verificar las condiciones del modelo base y del dataset DeepScaleR-Preview antes de un uso comercial.
- La recompensa de longitud puede inducir respuestas truncadas o excesivamente concisas en problemas que requieran razonamientos mas largos que L_max.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Codigo de evaluacion y configuracion: modulo `samrpo` y fichero `samrpo/configs/table6_adaptive.yaml` (referenciados en la model card; no se proporciona URL del repositorio)
- Paper, blog o demo de SA-MRPO: no disponibles en la informacion proporcionada
