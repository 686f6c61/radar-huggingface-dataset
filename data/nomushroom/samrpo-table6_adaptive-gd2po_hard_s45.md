# noMushroom/samrpo-table6_adaptive-gd2po_hard_s45

## Resumen

`samrpo-table6_adaptive-gd2po_hard_s45` es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (multi-reward reinforcement learning). Parte del modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, un transformer denso de 7.615.616.512 parametros derivado de la familia Qwen2 y destilado con trazas de razonamiento de DeepSeek-R1. El checkpoint aplica un ajuste fino con RL multiobjetivo, concretamente el metodo GD²PO con mascara hard, combinando una recompensa de correccion con una recompensa cuadratica de longitud.

La relevancia de este checkpoint es metodologica: forma parte del conjunto de resultados de un articulo sobre razonamiento adaptativo, donde se controla explicitamente la longitud de la respuesta (L_min = 1024, L_max = 2048 tokens) sin sacrificar precision en tareas matematicas. El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de 4.096 tokens por respuesta. Los pesos se distribuyen en float32 bajo licencia MIT.

Se trata de un modelo orientado a generacion de texto y razonamiento matematico, con etiquetas think heredadas del proceso de destilacion del modelo base, y pensado para reproducir las tablas y figuras del trabajo de investigacion asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), derivado de DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2-7B soporta 32.768 tokens; el entrenamiento uso respuestas de hasta 4.096 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers/GGUF si se convierte) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint `DeepSeek-R1-Distill-Qwen-7B`: transformer decoder-only denso con atencion causal estandar y 7.615.616.512 parametros. Sobre esa base se aplico un ajuste fino por aprendizaje por refuerzo con recompensas multiples (SA-MRPO). La variante concreta de este checkpoint es GD²PO con mascara hard, semilla de entrenamiento 45, en configuracion de razonamiento adaptativo: recompensa de correccion mas recompensa cuadratica de longitud con ventana (L_min, L_max) = (1024, 2048) tokens.

El entrenamiento consistio en una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de 4.096 tokens por respuesta. La configuracion corresponde a `samrpo/configs/table6_adaptive.yaml` en el codigo liberado, y el checkpoint alimenta las Tablas 4 y 6 y las Figuras 2-3 del trabajo. No se documentan innovaciones arquitectonicas adicionales mas alla del procedimiento de RL; el interes esta en el esquema de recompensas que modula la longitud de la cadena de razonamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas no documentados explicitamente).
- Razonamiento matematico multi-paso con cadenas de pensamiento, heredado de la destilacion de DeepSeek-R1 (etiquetas think).
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con control de longitud de respuesta.
- Razonamiento adaptativo: el esquema de recompensa penaliza respuestas fuera de la ventana 1024-2048 tokens, favoreciendo cadenas mas concisas que el modelo base.
- Generacion de codigo y tareas generales de texto (capacidad heredada del base, no evaluada en la model card).
- Compatible con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Evaluacion reproducible de metodos de RL multiobjetivo: el checkpoint permite replicar las cifras de las Tablas 4 y 6 del articulo SA-MRPO ejecutando `scripts/eval_math.py` con el codigo liberado, sirviendo como referencia para comparar variantes de recompensa.
- Investigacion sobre control de longitud en razonamiento: util para estudiar el compromiso entre precision y numero de tokens generados en tareas de matemáticas, gracias a la ventana explicita (1024, 2048) impuesta durante el entrenamiento.
- Generacion de soluciones matematicas concisas en produccion: con una media de 418-559 tokens por respuesta en los benchmarks evaluados, es adecuado para entornos donde el coste por token importa y no se requiere una cadena de razonamiento extensa.
- Destilacion o fine-tuning posterior: al ser un checkpoint MIT de 7.6B en safetensors, puede usarse como punto de partida para ajustes con SFT o DPO en dominios matematicos especificos.
- Banco de pruebas para pipelines de evaluacion matematica: integrable en scripts que preparan MATH500, AIME24, AMC23 o Minerva mediante `scripts/prepare_matheval.py`.
- Servicio de inferencia ligero con TGI: las etiquetas `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en infraestructura de endpoints gestionados para pruebas internas de investigacion.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4.096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios por respuesta |
|---|---|---|---|
| AIME24 | 30 | 20,00 | 559 |
| AMC23 | 83 | 46,99 | 534 |
| MATH500 | 500 | 68,40 | 418 |
| Minerva | 272 | 25,00 | 375 |
| Media | - | 40,10 | 471 |

No se proporcionan resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB de pesos, mas overhead de activaciones y KV cache; se recomienda al menos 40 GB para comodidad.
- En bfloat16 el peso ronda los 15,2 GB; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para float32 y bfloat16; RTX 4090 (24 GB) viable en bfloat16 o cuantizado; GPUs consumer de 8-12 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta del Hub), vLLM y llama.cpp/Ollama tras conversion a GGUF (no documentadas por el autor).
- El script de evaluacion usa tensor parallelism con `--tp` (4 GPUs por defecto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia |
|---|---|---|---|---|
| samrpo-table6_adaptive-gd2po_hard_s45 | 7,6B | No disponible (base 32K) | Media 40,10% en AIME24/AMC23/MATH500/Minerva | MIT |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | 32.768 (segun modelo base) | No disponible en esta ficha | MIT |
| Qwen2-7B | 7,6B | 32.768 | No disponible en esta ficha | Apache 2.0 |

La comparativa se limita a senalar el linaje y la licencia; no hay datos de benchmarks de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigacion con 42 descargas y 0 likes: no hay evidencia de validacion en produccion ni de mantenimiento continuado.
- Solo se han publicado resultados en cuatro benchmarks matematicos; el rendimiento en codigo, razonamiento general o tareas multilingues no esta evaluado.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados, especialmente fuera del dominio matematico.
- El esquema de recompensa de longitud puede degradar la precision en problemas que requieren cadenas de razonamiento mas largas que 2048 tokens.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre DeepScaleR-Preview, un dataset en ingles.
- Los pesos se distribuyen en float32 (30,5 GB de repo), lo que complica el despliegue en GPUs consumer sin conversion previa.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su funcionamiento.
- Licencia MIT heredada del modelo base; verificar las condiciones del modelo base DeepSeek-R1-Distill-Qwen-7B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gd2po_hard_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio de codigo SA-MRPO: no disponible como enlace directo en la informacion proporcionada (la model card referencia `samrpo/configs/table6_adaptive.yaml` y los scripts `scripts/prepare_matheval.py` y `scripts/eval_math.py`).
