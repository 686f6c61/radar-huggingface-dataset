# noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s44

## Resumen
samrpo-table6_adaptive-samrpo_g0.5_s44 es un checkpoint de investigacion derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. Se trata de un ajuste fino mediante aprendizaje por refuerzo con la metodologia SA-MRPO (multi-reward), en su variante adaptativa con gamma = 0.5 y semilla 44. El modelo hereda la arquitectura Qwen2 de 7.615.616.512 parametros y la ventana de contexto del modelo base.

El objetivo del entrenamiento es el razonamiento matematico con control de longitud: la recompensa combina correccion de la respuesta con una penalizacion cuadratica de longitud, con un rango objetivo de entre 1024 y 2048 tokens. El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt y 256 prompts por paso.

Su relevancia es fundamentalmente academica: sirve como punto de comparacion reproducible para estudiar como distintas funciones de recompensa afectan la precision en matematicas y la longitud de las respuestas generadas. No es un modelo de proposito general ni un lanzamiento comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2-7B usa 32.768 tokens, pero no se confirma para este checkpoint |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; cuantizaciones GGUF/AWQ/BnB no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento
El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer Qwen2 de 7.615.616.512 parametros ya destilado para razonamiento. Sobre esa base se aplica SA-MRPO (multi-reward policy optimization), una variante de RL con multiples recompensas: en este checkpoint la recompensa combina correccion de la respuesta y un termino cuadratico de longitud con (L_min, L_max) = (1024, 2048) tokens, lo que incentiva respuestas dentro de ese rango.

El entrenamiento se ejecuta durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de respuesta de 4096 tokens. El checkpoint corresponde a la configuracion `samrpo/configs/table6_adaptive.yaml` y se utiliza en la Tabla 6 y la Figura 2 (izquierda) del trabajo asociado. Los pesos finales se publican en float32, lo que explica el tamano del repositorio (30,5 GB).

## Capacidades
- Generacion de texto conversacional y de razonamiento paso a paso en el estilo del modelo base DeepSeek-R1.
- Resolucion de problemas matematicos de competicion (AIME, AMC, MATH, Minerva) con decodificacion greedy.
- Razonamiento de cadena larga con control de longitud aprendido mediante la recompensa cuadratica (objetivo 1024-2048 tokens).
- Generacion de codigo basicica heredada del modelo base, aunque no es el foco del ajuste.
- Soporte de tool calling: no documentado en la model card.
- Soporte de agentes y multi-step reasoning: no documentado especificamente; el modelo base tiene capacidades de razonamiento.
- Capacidades multilingues: no disponibles (el autor no declara idiomas).
- Capacidades especiales: ninguna adicional documentada (sin vision, audio ni thinking mode explicito en la model card).

## Casos de uso
- Investigacion en RL para LLM: sirve como referencia reproducible para comparar funciones de recompensa (SA-MRPO frente a PPO/GRPO) en tareas de matematicas, ya que el autor publica configuracion, semilla y pasos de entrenamiento.
- Evaluacion de control de longitud en razonamiento: permite estudiar el compromiso entre precision y tokens generados gracias a la recompensa (L_min, L_max) = (1024, 2048).
- Reproduccion de experimentos academicos: el codigo de evaluacion (`scripts/eval_math.py`) y el checkpoint permiten replicar la Tabla 6 y la Figura 2 del trabajo.
- Generacion de soluciones matematicas con presupuesto de tokens acotado: util en entornos donde el coste por token es critico y se necesita limitar la longitud de la cadena de razonamiento.
- Base para ajustes adicionales: al ser un Qwen2-7B destilado y con licencia MIT, puede servir como punto de partida para otro RL o SFT especifico.
- Comparativa de destilados de razonamiento: util para analizar el efecto de distintos esquemas de RL sobre un mismo modelo base DeepSeek-R1-Distill-Qwen-7B.
- Docencia y formacion: ejemplo practico de pipeline de RL multi-recompensa con configuracion abierta y metricas publicadas.

## Benchmarks y rendimiento
Evaluacion externa con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 971 |
| AMC23 | 83 | 59,04 | 713 |
| MATH500 | 500 | 71,60 | 498 |
| Minerva | 272 | 27,21 | 454 |
| Media | | 43,63 | 659 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en float32 los pesos ocupan unos 30,5 GB, lo que exige ~31 GB de VRAM mas overhead; en bfloat16 (si se convierte) serian ~15,2 GB; en cuantizacion 8 bits ~7,6 GB; en 4 bits ~3,8 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para float32 nativo; una RTX 4090 (24 GB) puede ejecutar el modelo en bfloat16 con overhead reducido, o en cuantizacion 8/4 bits con holgura.
- Cabe en GPU consumer: si, en RTX 4090 en bfloat16 o cuantizado; en GPUs de 16 GB como RTX 4080 seria necesario cuantizar a 8 bits o menos.
- Opciones de despliegue: transformers (soporte oficial, con `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles; el script de evaluacion del autor usa 4 GPUs por defecto (`--tp 4`), lo que sugiere que la evaluacion se realizo en multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media math | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.5_s44 | 7,6B | no disponible | 43,63 (media AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face, 86 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 32.768 (segun el modelo base Qwen2) | no disponible en esta ficha | MIT | Hugging Face, ampliamente descargado |
| Qwen/Qwen2.5-Math-7B | 7,6B | 4.096-32.768 segun variante | no disponible en esta ficha | Apache 2.0 (segun familia Qwen2.5) | Hugging Face |

La comparativa directa con el modelo base no es posible con los datos proporcionados: la model card no incluye la precision del base en los mismos benchmarks. El checkpoint de noMushroom esta pensado precisamente para cuantificar esa diferencia dentro del trabajo SA-MRPO.

## Limitaciones y advertencias
- Modelo de investigacion: es un checkpoint intermedio de un experimento academico, sin garantias de robustez en produccion.
- Riesgo de alucinacion: como cualquier LLM de 7B, puede generar razonamientos plausibles pero incorrectos; la precision en AIME24 (16,67%) indica margen amplio de error en matematicas de alta dificultad.
- Longitud de contexto: no confirmada en la model card; no asumir 32.768 tokens sin verificar con el tokenizer y el modelo base.
- Idiomas: el autor no declara idiomas soportados; el modelo base esta orientado principalmente a ingles y chino, pero no hay confirmacion para este checkpoint.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento (DeepScaleR-Preview) pueden tener sus propios terminos que conviene revisar.
- Formato float32: el repositorio pesa 30,5 GB, lo que complica el despliegue sin conversion a bfloat16 o cuantizacion.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Sin soporte documentado de tool calling, agentes ni vision: no debe asumirse en integraciones que requieran esas capacidades.
- Las metricas publicadas usan decodificacion greedy y un limite de 4096 tokens; el rendimiento con muestreo o con otros limites puede variar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo SA-MRPO: no se proporciona URL en la model card (se menciona `samrpo/configs/table6_adaptive.yaml` y `scripts/eval_math.py`)
- Paper asociado: no disponible en la informacion proporcionada
