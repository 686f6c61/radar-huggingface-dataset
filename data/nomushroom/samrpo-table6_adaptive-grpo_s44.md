# noMushroom/samrpo-table6_adaptive-grpo_s44

## Resumen

samrpo-table6_adaptive-grpo_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de optimizacion de politicas con multiples recompensas). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parametros (~7,6 mil millones) construido sobre la arquitectura Qwen2, y aplica un ajuste por refuerzo con GRPO sobre el dataset DeepScaleR-Preview para mejorar el razonamiento matematico y adaptar la longitud de las respuestas.

La relevancia de esta ficha es acotada: no se trata de un modelo de proposito general listo para produccion, sino de un artefacto reproducible de un articulo de investigacion sobre entrenamiento por refuerzo. La configuracion concreta de este checkpoint es la de "razonamiento adaptativo", con una recompensa de correctitud combinada con una recompensa cuadratica de longitud que penaliza respuestas fuera del rango (L_min, L_max) = (1024, 2048) tokens. El entrenamiento se realizo durante una epoca (149 pasos) con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de respuesta de 4096 tokens.

El checkpoint corresponde a la segunda ejecucion de esta configuracion (semilla 44); los pesos de la primera ejecucion, de los que proceden los numeros publicados en el articulo, ya no estan disponibles. El repositorio ocupa 30,5 GB y distribuye los pesos finales en float32 bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajustado con GRPO |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base DeepSeek-R1-Distill-Qwen-7B emplea 128K tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en float32); al derivar de Qwen2 admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo decoder-only con la arquitectura Qwen2, heredada del modelo base DeepSeek-R1-Distill-Qwen-7B. Sobre esa base se aplico un ajuste por refuerzo con GRPO (Group Relative Policy Optimization) implementado en verl, usando la recompensa escalarizada de verl, que incluye la recompensa de formato y un termino KL a nivel de recompensa con coeficiente 0.001. El autor advierte explicitamente que, por este motivo, el objetivo de optimizacion no es identico al de los demas metodos comparados en el articulo.

El entrenamiento se ejecuto durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de respuesta de 4096 tokens. La recompensa combina correctitud con una penalizacion cuadratica de longitud respecto al intervalo (1024, 2048) tokens, lo que empuja al modelo a producir razonamientos de longitud acotada. El checkpoint publicado es la segunda ejecucion de esta configuracion con semilla 44; la variabilidad del muestreo de rollouts hace que los resultados difieran de los de la primera ejecucion reportados en el articulo.

## Capacidades

- Generacion de texto y razonamiento matematico de tipo cadena de pensamiento, heredado de DeepSeek-R1-Distill-Qwen-7B.
- Resolucion de problemas de competicion matematica (AIME, AMC, MATH, Minerva) con respuestas de longitud controlada por la recompensa de entrenamiento.
- Generacion de codigo basica, heredada del modelo base (no evaluada en la model card).
- Conversacion multi-turno: el tag "conversational" aparece en los metadatos del repositorio.
- Modo de razonamiento con etiquetas think, segun el formato del modelo base DeepSeek-R1.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingues: no documentadas; los idiomas figuran como no disponibles.

## Casos de uso

- Investigacion en RL para LLM: reproducir o comparar el efecto de recompensas de longitud adaptativa frente a recompensas de correctitud puras, usando este checkpoint como referencia de la configuracion table6_adaptive.
- Evaluacion de razonamiento matematico: banco de pruebas para medir precision y longitud media de respuesta en AIME24, AMC23, MATH500 y Minerva con decodificacion greedy y limite de 4096 tokens.
- Analisis de eficiencia de tokens de razonamiento: el modelo esta entrenado para mantenerse en el rango 1024-2048 tokens, lo que permite estudiar el compromiso entre precision y coste de inferencia.
- Generacion de soluciones paso a paso en entornos educativos de matematicas, con cadenas de razonamiento acotadas y verificables.
- Baseline en experimentos de destilacion o ajuste posterior: al partir de un modelo de 7,6B parametros y licencia MIT, sirve como punto de partida para fine-tuning supervisado o nuevas rondas de RL.
- Despliegue en laboratorio con transformers y device_map="auto" para pruebas internas de calidad de razonamiento, no recomendado como servicio de produccion sin evaluacion adicional.

## Benchmarks y rendimiento

Evaluacion externa publicada por el autor, con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 13,33 | 990 |
| AMC23 | 83 | 45,78 | 851 |
| MATH500 | 500 | 58,00 | 746 |
| Minerva | 272 | 18,38 | 697 |
| Media | | 33,87 | 821 |

No se han publicado en la informacion disponible resultados comparativos con el modelo base ni con los demas metodos del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica requiere GPU de 40 GB o superior (A100 40GB/80GB, H100).
- En bfloat16: unos 15,3 GB de pesos, viable en una RTX 4090 (24 GB) con margen limitado para contexto largo.
- Cuantizacion a 8 bits: aproximadamente 7,6 GB; a 4 bits: aproximadamente 3,8 GB, lo que permite ejecucion en GPU consumer de 8-12 GB mediante herramientas externas (llama.cpp, GPTQ, AWQ).
- Opciones de despliegue: transformers (soporte nativo, tag text-generation-inference y endpoints_compatible en los metadatos), vLLM y TGI para servir el checkpoint; llama.cpp u Ollama solo tras conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-grpo_s44 | 7,6B | no disponible | RL con GRPO y recompensa de longitud adaptativa | MIT | Hugging Face, pesos float32 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 128K (modelo base) | Destilacion de R1 sobre Qwen2 | MIT | Hugging Face |
| Qwen2.5-7B | 7,6B | 128K | Preentrenamiento + post-entrenamiento generalista | Apache 2.0 (Qwen2.5) | Hugging Face |

La comparacion de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada; el checkpoint solo publica sus propias metricas en cuatro benchmarks matematicos.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo pulido para produccion; el autor no documenta evaluaciones de seguridad, sesgos ni robustez.
- Riesgo de alucinacion en razonamiento matematico y en cualquier dominio fuera de las matematicas de competicion.
- Los resultados publicados corresponden a una primera ejecucion cuyos pesos ya no existen; este checkpoint es una segunda ejecucion con muestreo de rollouts no deterministico, por lo que sus numeros pueden diferir de los del articulo.
- El objetivo de GRPO usado incluye la recompensa escalarizada de verl con recompensa de formato y termino KL (coeficiente 0.001), lo que lo hace no equivalente a los demas metodos comparados.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue consistente.
- Longitud de contexto no confirmada para este checkpoint; no asumir los 128K del modelo base sin verificacion.
- Pesos en float32 (30,5 GB), lo que encarece el despliegue sin conversion previa.
- Licencia MIT permite uso comercial, pero al derivar de DeepSeek-R1-Distill-Qwen-7B conviene revisar las condiciones del modelo base y de los datos de entrenamiento.
- Sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-grpo_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo del proyecto: no disponible como enlace directo (la model card menciona `samrpo/configs/table6_adaptive.yaml` y el comando `python -m samrpo.evaluate`)
- Articulo o paper asociado: no disponible
- Demo: no disponible
