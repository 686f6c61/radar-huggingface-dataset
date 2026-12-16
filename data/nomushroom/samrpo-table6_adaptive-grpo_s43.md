# noMushroom/samrpo-table6_adaptive-grpo_s43

## Resumen

samrpo-table6_adaptive-grpo_s43 es un checkpoint experimental de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. Forma parte de los experimentos SA-MRPO (un metodo de optimizacion de politicas con multiples recompensas) y corresponde a la configuracion "adaptive reasoning" de la Tabla 6 del trabajo asociado, con semilla de entrenamiento 43.

El modelo conserva la arquitectura Qwen2 del modelo base (7.615.616.512 parametros en float32) y se ha entrenado una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de respuesta de 4096 tokens. La recompensa combina correccion, una recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens, una recompensa de formato y un termino KL a nivel de recompensa con coeficiente 0,001.

Su relevancia es fundamentalmente de investigacion: permite reproducir y comparar el comportamiento de GRPO con recompensas escalarizadas frente a otros metodos de RL para razonamiento matematico. No es un modelo orientado a produccion, sino un artefacto de evaluacion con licencia MIT y disponibilidad publica en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de respuesta en evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers/GGUF por conversion) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer denso de la familia Qwen2 con 7.615.616.512 parametros. El checkpoint se obtiene por ajuste fino con GRPO (Group Relative Policy Optimization) implementado en la libreria verl, usando una recompensa escalarizada que agrega correccion de la respuesta, una penalizacion/recompensa cuadratica de longitud con intervalo objetivo (1024, 2048) tokens, una recompensa de formato y un termino KL a nivel de recompensa con coeficiente 0,001.

El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de generacion de 4096 tokens. La configuracion corresponde a `samrpo/configs/table6_adaptive.yaml` del repositorio de codigo del proyecto. El autor advierte explicitamente que el objetivo de GRPO con recompensa escalarizada de verl no es identico al de los otros metodos comparados en el estudio, lo que condiciona cualquier comparacion directa.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, heredado del modelo base destilado de R1.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con cadenas de razonamiento largas.
- Modo de razonamiento con etiquetas think, propio de la familia DeepSeek-R1 destilada.
- Generacion de codigo y matematicas basicas como capacidades secundarias del modelo base.
- Soporte conversacional (tag `conversational` en el Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite replicar la Tabla 6, Tabla 4 y Figuras 2-3 del trabajo SA-MRPO ejecutando `scripts/eval_math.py` con `--ckpt noMushroom/samrpo-table6_adaptive-grpo_s43`, lo que facilita comparar GRPO con recompensa escalarizada frente a otros metodos.
- Estudio del efecto de recompensas de longitud: al haberse entrenado con una recompensa cuadratica en (1024, 2048) tokens, sirve para analizar como penalizaciones de longitud afectan la precision en MATH500 o AIME24 y la media de tokens por respuesta.
- Evaluacion de destilados de R1: como variante ajustada de DeepSeek-R1-Distill-Qwen-7B, permite medir cuanto mejora o degrada el RL sobre el modelo base en tareas de matemáticas de competicion.
- Investigacion academica en optimizacion de politicas: util como punto de partida para estudiar estabilidad de GRPO con semilla 43 y comparar varianza entre semillas.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: el modelo produce cadenas de razonamiento con una media de 852 tokens por respuesta en evaluacion, adecuado para analizar trazas de razonamiento.
- Benchmarking interno de infraestructura de inferencia: al publicarse en float32 y ser compatible con text-generation-inference y transformers, sirve para validar pipelines de evaluacion con `--tp` (4 GPUs por defecto en el script del autor).

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios por respuesta |
|---|---|---|---|
| AIME24 | 30 | 10,00 | 1057 |
| AMC23 | 83 | 40,96 | 893 |
| MATH500 | 500 | 59,40 | 744 |
| Minerva | 272 | 20,22 | 712 |
| Media | | 32,65 | 852 |

No se han publicado en la informacion disponible resultados comparativos con otros checkpoints del mismo estudio ni con el modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 30,5 GB solo para pesos (7.615.616.512 parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica requiere al menos 40 GB para inferencia comoda.
- En bfloat16: unos 15,2 GB de pesos; en cuantizacion de 8 bits, unos 7,6 GB; en 4 bits, unos 3,8 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para float32; A100 40 GB, L40S o RTX 4090 (24 GB) para bfloat16; consumer GPU de 16-24 GB con cuantizacion de 8 o 4 bits.
- El script de evaluacion del autor usa `--tp` con 4 GPUs por defecto.
- Opciones de despliegue: transformers (soporte nativo, `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y conversiones a GGUF para llama.cpp/Ollama no documentadas por el autor pero viables al ser arquitectura Qwen2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-grpo_s43 | 7,62 B | no disponible | Media 32,65 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (34 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,62 B | no disponible en esta ficha | no disponible en la informacion proporcionada | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | no disponible | no disponible | no disponible | MIT (presumible) | no disponible en la informacion proporcionada |

La comparacion cuantitativa con el modelo base y con otros metodos del estudio no esta disponible en la informacion proporcionada; el autor solo reporta la tabla de evaluacion externa del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 34 descargas y 0 likes: no hay validacion comunitaria ni garantias de robustez en produccion.
- El objetivo de entrenamiento (GRPO con recompensa escalarizada de verl, con recompensa de formato y termino KL de 0,001) no es identico al de los otros metodos comparados, por lo que las comparaciones directas pueden ser enganosas.
- La precision en AIME24 es baja (10,00 %) y la media global (32,65 %) indica que el modelo falla en una proporcion importante de problemas de competicion.
- La recompensa de longitud con intervalo (1024, 2048) puede sesgar las respuestas hacia esa franja de tokens, con posible truncamiento en problemas que requieran razonamientos mas largos (limite de 4096 tokens).
- Idiomas soportados no documentados; el entrenamiento se realizo sobre un dataset matematico en ingles (DeepScaleR-Preview), por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en razonamientos matematicos largos, comun en destilados de R1 de 7 B.
- Licencia MIT: permite uso comercial, pero el modelo no esta disenado ni validado para aplicaciones de produccion.
- El repositorio ocupa 30,5 GB por almacenar los pesos en float32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-grpo_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo SA-MRPO (referenciado en la model card, ruta `samrpo/configs/table6_adaptive.yaml`): no disponible como URL en la informacion proporcionada
- Paper o blog del proyecto SA-MRPO: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
