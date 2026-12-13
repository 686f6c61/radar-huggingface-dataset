# noMushroom/samrpo-table6_adaptive-samrpo_g1_s44

## Resumen

samrpo-table6_adaptive-samrpo_g1_s44 es un checkpoint experimental de investigacion publicado por el usuario noMushroom en Hugging Face, resultado de los experimentos SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas) aplicados sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. No es un modelo nuevo entrenado desde cero, sino un ajuste fino por RL del modelo destilado de DeepSeek-R1 sobre Qwen2 de 7.600 millones de parametros, orientado especificamente a razonamiento matematico.

El objetivo del experimento es el control adaptativo de la longitud de razonamiento: la politica se entrena con una recompensa compuesta de correccion mas una recompensa cuadratica de longitud con ventana objetivo de entre 1024 y 2048 tokens, de modo que el modelo aprenda a razonar de forma mas concisa sin perder precision. El checkpoint corresponde a la configuracion gamma = 1, semilla 44, y se referencia como el resultado de la Tabla 6 y la Figura 2 (izquierda) del trabajo.

Es relevante ahora porque ejemplifica una linea activa de investigacion en RL para LLM: sustituir el sesgo hacia cadenas de razonamiento cada vez mas largas por un control explicito del coste de inferencia. El modelo se publica en float32 y con licencia MIT, lo que facilita su reproduccion, aunque su naturaleza de checkpoint de investigacion implica que no debe tratarse como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado por RL sobre un destilado de DeepSeek-R1 |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el limite de respuesta usado en entrenamiento y evaluacion es de 4096 tokens |
| Tipos de cuantizacion | no disponible (el repositorio se publica en float32; al derivar de Qwen2 es compatible con cuantizaciones estandar en safetensors/GGUF, pero el autor no las documenta) |
| Idiomas soportados | no disponible (heredados del modelo base, no documentados) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | SA-MRPO con gamma = 1, semilla 44 |
| Dataset de entrenamiento | DeepScaleR-Preview |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2 en configuracion de 7,6 mil millones de parametros, heredada de DeepSeek-R1-Distill-Qwen-7B, un modelo destilado que incorpora el comportamiento de razonamiento de DeepSeek-R1. Sobre esa base, el autor aplica SA-MRPO, un esquema de aprendizaje por refuerzo con multiples recompensas. En esta configuracion concreta la recompensa combina una senal de correccion con una recompensa cuadratica de longitud que penaliza las respuestas fuera de la ventana (L_min, L_max) = (1024, 2048) tokens.

El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4096 tokens. El checkpoint publicado contiene la politica final en float32. No se documentan en la informacion disponible detalles sobre la composicion exacta del dataset, el uso de DPO/RLHF adicional ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el estilo del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Razonamiento matematico: es la capacidad objetivo del ajuste, evaluada en AIME24, AMC23, MATH500 y Minerva.
- Razonamiento adaptativo en longitud: el entrenamiento con recompensa de longitud busca producir cadenas de razonamiento mas cortas (media de 831 tokens en evaluacion) manteniendo la correccion.
- Generacion de codigo: capacidad heredada del modelo base, no evaluada ni documentada en la model card.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modelo base tiene capacidades de razonamiento, pero este checkpoint no las declara.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio, thinking mode explicito): no documentadas; el modelo base emplea etiquetas think, pero la model card no las describe para este checkpoint.

## Casos de uso

- Investigacion en RL para LLM: reproducir el experimento SA-MRPO con la configuracion `samrpo/configs/table6_adaptive.yaml` y comparar con otros checkpoints de la misma serie (gamma, semillas y ventanas de longitud distintas).
- Estudio del control de longitud de razonamiento: analizar como la recompensa cuadratica de longitud afecta a la precision y al numero medio de tokens en benchmarks como MATH500 o AMC23.
- Evaluacion de destilados de razonamiento en matematicas: usar el checkpoint como referencia de un destilado de DeepSeek-R1 de 7,6 mil millones ajustado por RL frente al modelo base sin ajuste.
- Prototipado de asistentes matematicos con presupuesto de tokens: aprovechar la tendencia a respuestas mas concisas (media de 596 tokens en MATH500) para escenarios donde el coste de inferencia importa.
- Reproducibilidad academica: servir como artefacto verificable de la Tabla 6 y la Figura 2 del trabajo, con semilla y configuracion documentadas.
- Base para experimentos de ajuste adicional: partir de estos pesos (licencia MIT) para probar otras funciones de recompensa o ventanas de longitud en un pipeline de RL.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 36,67 | 1318 |
| AMC23 | 83 | 62,65 | 890 |
| MATH500 | 500 | 75,40 | 596 |
| Minerva | 272 | 29,04 | 519 |
| Media | — | 50,94 | 831 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base ni frente a otros checkpoints de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30 GB solo para los pesos, mas memoria para el contexto y el estado de atencion; requiere GPU con 40 GB o mas (A100 40/80 GB, H100).
- En bfloat16 (si se convierte el checkpoint): unos 15,2 GB de pesos, viable en una RTX 4090 de 24 GB con margen limitado para contexto largo.
- En cuantizacion de 8 bits: en torno a 8 GB; en 4 bits, en torno a 4-5 GB, lo que permitiria ejecucion en GPUs de consumo como RTX 3060/4060 Ti o superiores, siempre que se genere la cuantizacion a partir de los pesos safetensors (el autor no publica versiones cuantizadas).
- Opciones de despliegue: transformers (soporte declarado con text-generation-inference y endpoints compatibles); vLLM, llama.cpp u Ollama requeririan conversion previa, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g1_s44 | 7,6 mil millones | no disponible (limite de respuesta 4096) | RL con multiples recompensas sobre destilado de R1 | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 mil millones | no disponible en esta ficha | Destilado de razonamiento de DeepSeek-R1 | MIT | Hugging Face |
| Qwen2.5-Math-7B | 7,6 mil millones | no disponible en esta ficha | Modelo matematico especializado de la familia Qwen | no disponible en esta ficha | Hugging Face |

La comparacion cuantitativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada; solo se dispone de la evaluacion propia del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo validado para produccion; no hay documentacion de robustez, sesgos ni comportamiento fuera del dominio matematico.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; no se han realizado evaluaciones de factualidad.
- El ajuste esta orientado a matematicas (DeepScaleR-Preview); el rendimiento en otras tareas puede degradarse respecto al modelo base y no esta medido.
- Idiomas soportados no documentados; el comportamiento multilingue no esta evaluado.
- La longitud de contexto nativa no se especifica en la model card; el limite de 4096 tokens corresponde a la generacion durante entrenamiento y evaluacion, no necesariamente al maximo del modelo.
- El repositorio ocupa 30,5 GB por publicarse en float32, lo que encarece el almacenamiento y la descarga.
- Aunque la licencia es MIT, se heredan las condiciones del modelo base; conviene verificar la licencia de DeepSeek-R1-Distill-Qwen-7B antes de un uso comercial.
- No hay garantia de mantenimiento ni soporte por parte del autor; el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g1_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion del experimento en el codigo: `samrpo/configs/table6_adaptive.yaml` (repositorio de codigo no enlazado en la model card)
- Paper, blog o demo del metodo SA-MRPO: no disponibles en la informacion proporcionada
