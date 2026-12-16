# noMushroom/samrpo-table6_adaptive-saw_s44

## Resumen

samrpo-table6_adaptive-saw_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado mediante ajuste fino con refuerzo (RL) del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de un modelo de generacion de texto de 7.615.616.512 parametros, basado en la arquitectura Qwen2 de tipo transformer, entrenado con el metodo SA-MRPO (multi-reward reinforcement learning) en la variante SAW y con semilla 44.

El modelo forma parte de una familia de experimentos orientados a razonamiento matematico con control adaptativo de la longitud de respuesta: combina una recompensa de correctitud con una recompensa cuadratica de longitud acotada entre 1024 y 2048 tokens. Su interes radica en que permite estudiar el compromiso entre precision y coste computacional en tareas de matematicas, y se publica como material reproducible asociado a las tablas 4 y 6 y las figuras 2 y 3 de un articulo de investigacion.

El contexto original del modelo base (DeepSeek-R1-Distill-Qwen-7B) es de 131.072 tokens, aunque la model card no lo confirma explicitamente para este checkpoint. Se distribuye en formato safetensors en precision float32 y bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base soporta 131.072 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers/llama.cpp) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de 7.615.616.512 parametros. Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo multi-recompensa (SA-MRPO) en la variante SAW, con semilla 44. El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4.096 tokens por respuesta.

La innovacion principal es el esquema de recompensa adaptativa: se combina una recompensa de correctitud con una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, de modo que el modelo aprende a ajustar la extension de su razonamiento segun la dificultad del problema. La model card no detalla si se empleo RLHF, DPO ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento matematico de tipo cadena de pensamiento, heredado del modelo destilado de DeepSeek-R1.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con respuestas de longitud adaptativa.
- Control implicito de la longitud del razonamiento gracias a la recompensa cuadratica de longitud.
- Generacion de codigo y matematicas basicas como capacidades residuales del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito con etiquetas think: heredado del modelo base, aunque la model card no lo detalla.

## Casos de uso

- Evaluacion academica de metodos de RL: el checkpoint sirve como referencia reproducible para comparar SA-MRPO frente a otras variantes de recompensa en tareas de matematicas, usando los scripts `prepare_matheval.py` y `eval_math.py` del repositorio de codigo.
- Investigacion sobre eficiencia en el razonamiento: permite medir el compromiso entre precision y numero de tokens generados (849 tokens de media en la evaluacion externa) para disenar politicas de longitud adaptativa.
- Generacion de soluciones matematicas paso a paso en entornos educativos, con respuestas acotadas a rangos de 1024-2048 tokens que reducen coste frente a cadenas de pensamiento sin limite.
- Benchmarking interno de infraestructura de inferencia: al ser un modelo de 7.6B en float32, es util para validar pipelines de vLLM, TGI o transformers con tensor parallelism (`--tp`, 4 GPUs por defecto en el codigo de evaluacion).
- Base para ajuste fino posterior en dominios matematicos especificos, aprovechando que la licencia MIT permite uso comercial y modificacion.
- Estudio de estabilidad del entrenamiento RL: la semilla 44 y la configuracion `table6_adaptive.yaml` permiten reproducir el experimento y analizar varianza entre semillas.
- Prototipado de asistentes de resolucion de problemas con requisitos estrictos de presupuesto de tokens, donde el control de longitud es critico.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4.096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 20.00 | 1428 |
| AMC23 | 83 | 61.45 | 857 |
| MATH500 | 500 | 75.20 | 583 |
| Minerva | 272 | 27.21 | 528 |
| Media | - | 45.97 | 849 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30.5 GB solo para pesos (7.615.616.512 parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica requiere 2 GPUs de 24 GB o una GPU de 40-80 GB.
- En cuantizacion de 8 bits: aproximadamente 8 GB de pesos; en 4 bits: aproximadamente 4 GB, aunque la model card no publica checkpoints cuantizados.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con tensor parallelism (el codigo de evaluacion usa `--tp` con 4 GPUs por defecto).
- Cabe en GPU de consumo (RTX 4090 de 24 GB) solo tras cuantizacion a 8 o 4 bits; en float32 no cabe.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM, llama.cpp u Ollama tras conversion a GGUF, aunque no estan documentados en la model card.
- Latencia y throughput estimados: no disponibles. El tamano del repo es de 30.5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-saw_s44 | 7.615.616.512 | No disponible (base: 131.072) | Media 45.97% en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7.615.616.512 | 131.072 | No disponible en esta ficha | MIT | Hugging Face |
| Qwen2-7B (base arquitectura) | ~7.6B | 131.072 | No disponible en esta ficha | Apache 2.0 (segun modelo original) | Hugging Face |

La comparativa se limita al modelo base y a la arquitectura de origen, ya que la informacion proporcionada no incluye resultados de benchmarks de los modelos alternativos.

## Limitaciones y advertencias

- Es un checkpoint de investigacion (semilla 44 de una familia de experimentos), no un modelo afinado para produccion; su rendimiento puede variar entre semillas.
- Riesgo de alucinacion en razonamiento matematico: la precision media del 45.97% implica que mas de la mitad de las respuestas evaluadas son incorrectas en el conjunto combinado.
- La recompensa de longitud acotada a 1024-2048 tokens puede limitar la profundidad del razonamiento en problemas que requieran cadenas mas largas, como sugiere el 20% en AIME24.
- Idiomas soportados no documentados; se asume comportamiento del modelo base (principalmente ingles y chino), pero no esta confirmado.
- La longitud de contexto efectiva del checkpoint no se especifica; el limite de 4.096 tokens en la evaluacion sugiere que el entrenamiento se realizo con respuestas cortas.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base y los datos de entrenamiento (DeepScaleR-Preview) pueden tener condiciones propias que conviene verificar.
- El repositorio ocupa 30.5 GB en float32, lo que dificulta su despliegue en entornos con almacenamiento o ancho de banda limitados.
- No se documentan salvaguardas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-saw_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (repositorio de codigo no enlazado en la model card)
- Scripts de evaluacion citados: `scripts/prepare_matheval.py`, `scripts/eval_math.py` (repositorio de codigo no enlazado en la model card)
