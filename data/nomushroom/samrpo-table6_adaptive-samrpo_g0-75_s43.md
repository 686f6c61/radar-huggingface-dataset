# noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s43

## Resumen

samrpo-table6_adaptive-samrpo_g0.75_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un metodo de aprendizaje por refuerzo con multiples recompensas). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parametros, y se ha afinado con una politica de razonamiento adaptativo que combina una recompensa de correccion con una recompensa cuadratica de longitud, fijando el objetivo entre 1024 y 2048 tokens de respuesta.

El objetivo del trabajo es controlar la longitud de las cadenas de razonamiento sin sacrificar precision: en lugar de generar siempre respuestas largas, el modelo aprende a ajustar el numero de tokens segun la dificultad del problema. Esto es relevante para despliegues en produccion donde el coste por token y la latencia importan, y para la investigacion sobre reward shaping en modelos de razonamiento.

Se trata de un artefacto de investigacion reproducible (semilla 43, configuracion `table6_adaptive.yaml`), no de un modelo listo para producto: el repositorio ocupa 30,5 GB en float32, tiene cero descargas y no incluye model card con detalles de sesgos, idiomas o limitaciones. Su interes es principalmente metodologico y comparativo dentro del ecosistema de modelos de razonamiento de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2, via DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base admite contextos largos; el entrenamiento uso un limite de respuesta de 4096 tokens) |
| Tipos de cuantizacion | no se publican pesos cuantizados; al ser un transformer estandar es compatible con cuantizacion GPTQ, AWQ, bitsandbytes y GGUF mediante conversion |
| Idiomas soportados | no disponible (heredados del modelo base, sin listado oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | SA-MRPO con gamma = 0.75, semilla 43 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer decoder-only denso de la familia Qwen2 con 7.615.616.512 parametros, destilado originalmente por DeepSeek a partir de R1 sobre Qwen2-7B. Sobre esa base, el autor aplica SA-MRPO, un esquema de RL con multiples recompensas: una recompensa de correccion (verificacion de la respuesta final) y una recompensa cuadratica de longitud con intervalo objetivo (L_min, L_max) = (1024, 2048) tokens, en la modalidad de razonamiento adaptativo.

El entrenamiento consistio en una sola epoca de 149 pasos sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4096 tokens. El checkpoint publicado es la politica final en float32, sin fusion ni cuantizacion. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, uso de DPO/RLHF adicional, tecnicas de decodificacion especulativa ni innovaciones de atencion.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, heredado del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Razonamiento adaptativo en longitud: el entrenamiento con recompensa cuadratica de longitud busca ajustar el numero de tokens de respuesta al problema.
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con decodificacion greedy y limite de 4096 tokens.
- Generacion conversacional (tag `conversational` en el repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning mas alla del razonamiento interno: no documentadas.
- Capacidades multilingues: no documentadas; dependen del modelo base.
- Vision, audio o modos especiales: no disponibles.

## Casos de uso

- Evaluacion comparativa de metodos de RL: el checkpoint sirve como referencia reproducible (semilla 43, configuracion table6_adaptive.yaml) para replicar los resultados de la Tabla 6 del paper de SA-MRPO y comparar con otras variantes de reward shaping.
- Investigacion sobre control de longitud en cadenas de razonamiento: util para estudiar como una recompensa cuadratica de longitud afecta la precision en MATH500 o Minerva frente a modelos que generan respuestas mas largas.
- Generacion de soluciones matematicas en entornos educativos: el modelo produce razonamientos paso a paso verificables en problemas de nivel de competicion, con una media de 559 tokens en MATH500 y 1586 en AIME24.
- Baselines en pipelines de evaluacion de razonamiento: al ser un modelo de 7B en float32, puede integrarse en scripts de evaluacion con `python -m samrpo.evaluate` para medir accuracy y longitud media de respuesta.
- Prototipado de asistentes de matematicas con presupuesto de tokens: el entrenamiento con limite (1024, 2048) lo hace adecuado para escenarios donde se quiere acotar el coste de inferencia sin perder demasiada precision.
- Fine-tuning posterior y experimentos de destilacion: al estar publicado en safetensors float32 y con licencia MIT, sirve como punto de partida para nuevos ajustes o para destilar el comportamiento en modelos mas pequenos.
- Analisis de eficiencia tokens/precision: comparar su media de 868 tokens con la de otros checkpoints SA-MRPO permite estudiar la frontera de Pareto entre coste y exactitud.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 33,33 | 1586 |
| AMC23 | 83 | 67,47 | 827 |
| MATH500 | 500 | 76,20 | 559 |
| Minerva | 272 | 28,68 | 501 |
| Media | — | 51,42 | 868 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints SA-MRPO ni con el modelo base en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere GPUs de 40 GB o superiores (A100 40 GB, A100 80 GB, H100).
- En bfloat16: unos 15,3 GB de pesos; cabe en una RTX 4090 (24 GB) con margen limitado para contexto largo.
- En cuantizacion de 8 bits: unos 7,6 GB; viable en RTX 3090, RTX 4070 Ti o superiores.
- En cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): unos 4 GB; cabe en GPUs consumer de 8 GB o mas, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF. No se documentan pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.75_s43 | 7,62B | no disponible | MIT | Checkpoint de investigacion SA-MRPO; media 51,42% en 4 benchmarks |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,62B | no disponible | MIT | Modelo base; sin datos de benchmark en esta ficha |
| Qwen2-7B | 7,62B | 32.768 tokens (segun documentacion publica de Qwen2) | Apache 2.0 (segun documentacion publica) | Modelo generalista sin entrenamiento de razonamiento especifico |
| Otros checkpoints SA-MRPO del mismo autor | no disponible | no disponible | MIT | Variantes con distintos gamma y semillas; sin datos publicados aqui |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; solo se dispone de los resultados del propio checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con cero descargas y sin model card extendida: no hay documentacion sobre sesgos, datos de entrenamiento completos ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; no se han publicado evaluaciones de factualidad.
- La precision en AIME24 (33,33%) y Minerva (28,68%) es moderada; no es adecuado para tareas que exijan alta exactitud sin verificacion posterior.
- El entrenamiento se limita a una epoca y 149 pasos sobre DeepScaleR-Preview: el ajuste es acotado y puede no generalizar fuera de dominios matematicos.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y no ha sido evaluado.
- Licencia MIT, lo que permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base antes de produccion.
- El repositorio en float32 ocupa 30,5 GB, lo que encarece el almacenamiento y el despliegue sin cuantizar.
- No se publican pesos cuantizados ni versiones GGUF; la conversion corre por cuenta del usuario.
- El limite de respuesta de 4096 tokens en evaluacion condiciona los resultados; usos con contextos mas largos no estan validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio del autor (noMushroom): https://huggingface.co/noMushroom
- Paper, blog o repositorio de codigo de SA-MRPO: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada
