# noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s44

## Resumen

samrpo-table6_adaptive-samrpo_g0.25_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de experimentos con SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.600 millones de parametros derivado de Qwen2 y destilado a partir de DeepSeek-R1, y se ha ajustado mediante RL para equilibrar correccion y longitud de razonamiento.

El checkpoint corresponde a la configuracion "adaptive reasoning" de la Tabla 6 y la Figura 2 del trabajo asociado: se entrena con una recompensa de correccion mas una recompensa cuadratica de longitud con ventana objetivo de entre 1024 y 2048 tokens. El hiperparametro gamma vale 0,25 y la semilla de entrenamiento es 44. Se trata de un artefacto de reproducibilidad cientifica mas que de un modelo orientado a produccion.

Su relevancia es acotada: sirve para estudiar como penalizaciones de longitud adaptativas afectan al comportamiento de un modelo de razonamiento matematico ya destilado. El modelo conserva la arquitectura Qwen2 del modelo base, con pesos en float32 y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base soporta 131.072 tokens; el entrenamiento uso respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; al ser Qwen2 es compatible con cuantizacion GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer denso con la arquitectura Qwen2 heredada de DeepSeek-R1-Distill-Qwen-7B. Sobre esa base se aplico SA-MRPO, un esquema de RL con multiples recompensas: una recompensa de correccion (verificacion de la respuesta final) y una recompensa cuadratica de longitud que empuja las respuestas hacia el rango de 1024 a 2048 tokens. El ajuste se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4.096 tokens. El checkpoint final se publica en float32.

La innovacion principal es el caracter adaptativo de la recompensa de longitud: en lugar de penalizar linealmente la extension, se usa una funcion cuadratica con una ventana objetivo, lo que induce al modelo a razonar de forma mas concisa sin sacrificar correccion. No se documentan en la informacion disponible detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, heredado del modelo base destilado de DeepSeek-R1.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con cadenas de razonamiento.
- Razonamiento conciso: el entrenamiento con recompensa de longitud reduce la extension media de respuesta (591 tokens de media en la evaluacion externa).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo base tiene capacidades limitadas en este terreno.
- Capacidades multilingues: no disponibles en la model card.
- Modo "thinking": el modelo base usa etiquetas think; no se especifica si el ajuste RL las preserva de forma explicita.
- Vision y audio: no soportados (modelo solo de texto).

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite replicar la Tabla 6 y la Figura 2 del trabajo SA-MRPO usando la configuracion `samrpo/configs/table6_adaptive.yaml` y el comando `python -m samrpo.evaluate`.
- Estudio de penalizaciones de longitud: util para analizar como una recompensa cuadratica con ventana (1024-2048 tokens) afecta a la verbosidad y a la precision en tareas matematicas.
- Baseline en investigacion sobre razonamiento eficiente: sirve como referencia frente a modelos destilados sin ajuste RL o con otras funciones de recompensa.
- Evaluacion comparativa de checkpoints: al compartir semilla e hiperparametros con otros checkpoints del mismo autor, facilita comparaciones controladas.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion, con respuestas mas cortas que el modelo base.
- Fine-tuning posterior: al estar en float32 y con licencia MIT, puede servir como punto de partida para ajustes supervisados o RL adicionales en dominios cientificos.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4.096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 798 |
| AMC23 | 83 | 55,42 | 651 |
| MATH500 | 500 | 74,20 | 456 |
| Minerva | 272 | 24,63 | 458 |
| Media | | 42,73 | 591 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 40-48 GB.
- En bfloat16: unos 15,2 GB de pesos; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones a partir del numero de parametros, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para float32; RTX 4090 (24 GB) suficiente en bf16 o cuantizado.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) si se carga en bf16 o cuantizado; en float32 no cabe en GPU de consumo.
- Opciones de despliegue: transformers (soporte nativo, `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.25_s44 | 7,6 mil millones | no disponible | MIT | Checkpoint RL de investigacion; media 42,73 % en 4 benchmarks matematicos |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6 mil millones | 131.072 tokens | MIT | Modelo destilado de R1; sin ajuste RL adicional |
| Qwen2.5-Math-7B | 7,6 mil millones | 4.096-32.768 tokens segun variante | Apache 2.0 | Especializado en matematicas, sin RL de longitud |

No se dispone de resultados de benchmarks del modelo base ni de Qwen2.5-Math-7B en la informacion proporcionada para una comparacion numerica directa.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de su comportamiento.
- Rendimiento modesto en AIME24 (16,67 %) y Minerva (24,63 %), lo que sugiere limitaciones en problemas de alta dificultad.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; el ajuste RL no lo elimina.
- Idiomas soportados no documentados; se asume un sesgo hacia el ingles por el dataset de entrenamiento (DeepScaleR-Preview).
- Longitud de contexto efectiva no especificada; el entrenamiento limita respuestas a 4.096 tokens, lo que puede degradar el comportamiento en contextos largos.
- Pesos en float32: el repositorio ocupa 30,5 GB, lo que encarece el almacenamiento y la carga.
- Sin garantias de robustez en produccion: no se documentan evaluaciones de seguridad, sesgos ni alineacion.
- La licencia MIT permite uso comercial, pero el modelo base conserva sus propias condiciones; conviene verificar la licencia de DeepSeek-R1-Distill-Qwen-7B antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Codigo de evaluacion: modulo `samrpo.evaluate` (repositorio no enlazado en la model card)
