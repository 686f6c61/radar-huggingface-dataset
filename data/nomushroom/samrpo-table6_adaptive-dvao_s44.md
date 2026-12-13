# noMushroom/samrpo-table6_adaptive-dvao_s44

## Resumen

samrpo-table6_adaptive-dvao_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, una destilacion de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2 de 7.000 millones de parametros, y ha sido ajustado con un esquema de recompensa que combina correccion de la respuesta y una penalizacion cuadratica de longitud para fomentar un razonamiento adaptativo (entre 1024 y 2048 tokens).

El interes de este checkpoint no reside en su rendimiento absoluto, sino en su valor metodologico: documenta el efecto de una politica de recompensas multiobjetivo (DVAO, con semilla 44) sobre un modelo de razonamiento matematico ya destilado. El autor lo vincula explicitamente a las Tablas 4 y 6 y a las Figuras 2-3 de su publicacion de codigo, y proporciona una evaluacion externa con decodificacion greedy y limite de 4096 tokens.

Se trata de un artefacto de investigacion (0 descargas, 0 likes en el momento de la consulta), no de un modelo listo para produccion. Su licencia MIT y su compatibilidad con el ecosistema transformers y text-generation-inference lo hacen facilmente reproducible, pero sus cifras de exactitud en benchmarks de matematicas son modestas en terminos absolutos y deben interpretarse en el contexto del experimento de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), base DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de respuesta usado en entrenamiento y evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar del ecosistema transformers) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | RL con multiples recompensas (SA-MRPO, variante DVAO) |
| Semilla de entrenamiento | 44 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only denso de la familia Qwen2 con 7.615.616.512 parametros, destilado por DeepSeek a partir de su modelo de razonamiento R1. Sobre esta base, el autor aplica un ajuste por aprendizaje por refuerzo con multiples recompensas (SA-MRPO) en la variante DVAO, con la semilla 44.

El entrenamiento consistio en una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta. La configuracion de recompensa es de razonamiento adaptativo: se premia la correccion y se aplica una recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens, es decir, se incentiva que el modelo razone dentro de esa banda de longitud. El checkpoint final se publica en float32 y corresponde a `samrpo/configs/table6_adaptive.yaml` en la release de codigo. No se detalla en la informacion disponible la composicion completa del dataset ni si hubo etapas adicionales de DPO o RLHF mas alla de este entrenamiento con recompensas.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredado de la destilacion de DeepSeek-R1.
- Razonamiento adaptativo: el entrenamiento con recompensa de longitud busca respuestas correctas con un presupuesto de tokens controlado (banda 1024-2048 tokens durante el entrenamiento).
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) segun la evaluacion externa publicada.
- Generacion conversacional (tag `conversational` en el repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito mas alla del razonamiento textual del modelo base.

## Casos de uso

- Investigacion en RL con multiples recompensas: reproducir el experimento SA-MRPO usando la configuracion `table6_adaptive.yaml` y comparar la semilla 44 con otras semillas para estudiar la varianza del entrenamiento.
- Estudio de control de longitud en razonamiento: analizar como la recompensa cuadratica de longitud (L_min, L_max) = (1024, 2048) afecta a la precision frente al numero de tokens generados, usando la tabla de evaluacion externa como referencia.
- Baseline para tecnicas de razonamiento adaptativo: servir como punto de comparacion frente a otros checkpoints de la misma familia (por ejemplo, variantes sin penalizacion de longitud) en entornos de investigacion.
- Evaluacion de destilaciones de R1: medir el impacto del ajuste RL sobre un modelo destilado en benchmarks de matematicas con decodificacion greedy y limite de 4096 tokens.
- Docencia y experimentacion en laboratorio: al ser un modelo de 7.6B con licencia MIT y pesos en safetensors, es adecuado para practicas de evaluacion de modelos y analisis de curvas de recompensa.
- Generacion de soluciones matematicas con presupuesto de tokens acotado: en escenarios donde se necesita una respuesta razonada pero con latencia controlada, el entrenamiento adaptativo puede reducir la verbosidad frente a modelos de razonamiento sin restriccion de longitud.

## Benchmarks y rendimiento

Evaluacion externa publicada por el autor, con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Exactitud (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 10,00 | 652 |
| AMC23 | 83 | 53,01 | 540 |
| MATH500 | 500 | 71,80 | 421 |
| Minerva | 272 | 25,74 | 409 |
| Media | - | 40,14 | 505 |

No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K) ni tablas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo de pesos, mas overhead de activaciones y cache KV; requiere GPUs de 40 GB o mas (A100 40/80 GB, H100).
- En bf16/fp16: unos 15,2 GB de pesos, viable en A100 40 GB, H100 y RTX 4090 (24 GB) con margen limitado.
- En cuantizacion de 8 bits: alrededor de 8 GB; en 4 bits, alrededor de 4-5 GB, lo que permite ejecucion en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference`), y herramientas compatibles con safetensors como vLLM o llama.cpp/Ollama previa conversion a GGUF (no documentada en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada. La longitud media de respuesta en evaluacion (505 tokens) da una referencia del coste tipico por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-dvao_s44 | 7,6B | no disponible | Media 40,14% en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | no disponible en esta ficha | no disponible en esta ficha | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | 7,6B | no disponible | no disponible | MIT | Hugging Face |

No se dispone en la informacion proporcionada de cifras de benchmarks de los modelos comparables para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Es un checkpoint de investigacion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente conocida.
- Exactitud absoluta modesta: 10,00% en AIME24 y 25,74% en Minerva, lo que limita su uso en produccion para tareas de matematicas de alta dificultad.
- Riesgo de alucinacion inherente a los modelos de lenguaje y al razonamiento generado; no se documentan mecanismos de verificacion.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue mas alla del comportamiento del modelo base.
- Longitud de contexto no documentada; el entrenamiento y la evaluacion usan un limite de 4096 tokens por respuesta, lo que puede degradar el rendimiento en contextos mas largos.
- Pesos en float32 (30,5 GB): requiere cuantizacion para desplegar en GPUs de consumo, con la consiguiente perdida potencial de precision.
- Licencia MIT, lo que permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base y del dataset DeepScaleR-Preview antes de un uso comercial.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-dvao_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
