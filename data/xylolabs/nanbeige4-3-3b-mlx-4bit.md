# Xylolabs/Nanbeige4.3-3B-MLX-4bit

## Resumen

Nanbeige4.3-3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base, desarrollado por Nanbeige, es un modelo compacto de tipo agente construido sobre Nanbeige4.2-3B, con una arquitectura de transformer con bucles (Looped Transformer) y aproximadamente 3.000 millones de parametros no de embedding. El checkpoint cuantizado contiene 4.169.800.704 parametros totales segun los safetensors.

El modelo base esta disenado para tareas de codigo, uso de herramientas (tool calling), trabajo de oficina profesional, investigacion profunda y razonamiento, y segun su model card supera a todas las lineas base de hasta 4B y lidera frente a modelos de 9B-15B en el conjunto de tareas evaluadas. Incorpora un modo Non-Thinking rapido para flujos de trabajo locales con baja latencia, ademas de un modo de razonamiento con etiquetas think.

La relevancia de esta publicacion concreta reside en su empaquetado: ofrece una version de 2,49 GB (4,776 bits por peso de media) que cabe en equipos con memoria unificada modesta y permite ejecutar el modelo en Mac mediante MLX. La cuantizacion se realizo con un inicializador de 4 bits refinado mediante Full-Hessian block OBS y reconstruccion por bloques, con un KL medio de tres textos de 0,162959 frente al checkpoint BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (Looped Transformer), 22 capas que se ejecutan dos veces por token |
| Parametros totales | 4.169.800.704 (safetensors); 3B no de embedding segun la model card del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (4,776 bits por peso de media); atencion 4-bit g128 (84 tensores) y 6-bit g128 (4), MLP 4-bit g128 (66), embedding 4-bit g128 (1), LM head 8-bit g128 (1) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con bucles: sus 22 capas se ejecutan dos veces por token, lo que permite aumentar la profundidad efectiva de computo sin incrementar el numero de capas. Esta particularidad se refleja en el proceso de cuantizacion, ya que las matrices de Hessian cubren ambas pasadas por las 22 capas. El modelo cuenta con aproximadamente 3.000 millones de parametros no de embedding y se construye sobre Nanbeige4.2-3B.

El entrenamiento del modelo base introduce On-Policy Distillation (OPD) desde Nanbeige4.3-33B, situada entre las fases de SFT y RL. Esta tecnica combina alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, y centra la curacion de datos en turnos criticos, dificiles y propensos a errores donde el modelo profesor destaca y el estudiante aun falla. La cuantizacion de Xylolabs parte de la revision upstream 3c941ac5 (identica byte a byte a la revision e46ac262 usada para calibracion) y aplica cuantizacion afin MLX con reconstruccion por bloques.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento explicito mediante etiquetas think y un modo Non-Thinking rapido para respuestas de baja latencia.
- Generacion de codigo y tareas de programacion, segun la model card del modelo base.
- Uso de herramientas (tool calling) y comportamiento agentico en distintos arneses de agentes.
- Razonamiento multi-paso y flujos de agente con multiples turnos.
- Tareas de trabajo de oficina profesional y de investigacion profunda (deep research).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y completar codigo directamente en un Mac mediante mlx-lm, sin depender de servicios en la nube, gracias a su tamano de 2,49 GB y a su entrenamiento orientado a programacion.
- Agente con tool calling en flujos de automatizacion: su soporte de uso de herramientas y su comportamiento agentico permiten integrarlo en pipelines que invocan APIs, ejecutan comandos o consultan bases de datos en varios pasos.
- Investigacion profunda asistida: el modo de razonamiento con etiquetas think resulta adecuado para tareas de sintesis y analisis que requieren descomposicion en pasos intermedios.
- Prototipado rapido en Apple Silicon: al estar empaquetado en MLX 4-bit, permite validar ideas y prompts en equipos de sobremesa o portatiles Apple antes de escalar a un modelo mayor.
- Procesamiento por lotes de documentos y tareas de oficina: el modelo base esta orientado a trabajo de oficina profesional, por lo que puede emplearse para redactar, resumir y transformar documentos en lotes locales.
- Despliegue en entornos con recursos limitados: con 2,49 GB de pesos, cabe en equipos con memoria unificada reducida y sirve para demos, pruebas de integracion y entornos de desarrollo sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al existir versiones 6-bit y 8-bit del mismo autor, esta variante permite medir el compromiso entre calidad y tamano en un pipeline concreto.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al checkpoint BF16, no resultados de tareas estandar:

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

Las mediciones se realizaron frente al mismo checkpoint en BF16 bajo CUDA MLX (mlx 0.32.5, mlx-lm 0.32.2), con 33 prompts normales y 7 de razonamiento con thinking activado, decodificacion greedy. La version 4-bit pierde 2 de las 30 respuestas que BF16 acierta. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 2,5 GB para los pesos en 4-bit, mas el overhead de activaciones y cache KV.
- Hardware objetivo: Apple Silicon con MLX; el autor midio la referencia BF16 bajo CUDA MLX, pero el paquete esta pensado para mlx-lm.
- GPU dedicadas: no se especifican requisitos para A100, H100 o RTX 4090 en la informacion disponible; el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo y en equipos Apple con memoria unificada de 8 GB o superior, dado el tamano del repositorio de 2,5 GB.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`), con instalacion previa mediante `pip install mlx-lm`. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para este formato; existe una version GGUF separada publicada por el mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-4bit (este) | 4.169.800.704 | no disponible | apache-2.0 | safetensors MLX 4-bit | 2,49 GB, KL medio 0,162959 |
| Nanbeige4.3-3B-MLX-6bit | mismo base | no disponible | apache-2.0 | safetensors MLX 6-bit | 3,39 GB, KL medio 0,023394 |
| Nanbeige4.3-3B-MLX-8bit | mismo base | no disponible | apache-2.0 | safetensors MLX 8-bit | 4,40 GB, KL medio 0,005864 |
| Nanbeige4.3-3B-GGUF | mismo base | no disponible | apache-2.0 | GGUF | Alternativa para llama.cpp publicada por Xylolabs |

La model card del modelo base afirma que supera a todas las lineas base de hasta 4B y lidera frente a modelos de 9B-15B en su conjunto de tareas, pero no se aportan nombres ni cifras concretas de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida de fidelidad medible: KL medio de 0,162959 y top-1 del 82,04% en held-out, con 2 de 30 respuestas perdidas respecto a BF16. Para tareas sensibles a la precision conviene valorar las versiones 6-bit u 8-bit.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas concretas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado fuera de los idiomas de entrenamiento del modelo base.
- Longitud de contexto: no disponible, lo que impide planificar el uso en conversaciones o documentos largos sin verificacion previa.
- Licencia apache-2.0, que permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del autor de la cuantizacion.
- El formato MLX limita el despliegue a entornos Apple Silicon con mlx-lm; para otros entornos debe usarse la version GGUF o el modelo base.
- El modelo base ejecuta sus capas dos veces por token, lo que incrementa el coste de computo respecto a un transformer de 22 capas convencional del mismo tamano.
- No se han publicado resultados de benchmarks de tareas en la informacion disponible, por lo que las afirmaciones de rendimiento del modelo base no se pueden verificar de forma independiente con estos datos.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Version GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Version MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo profesor Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo predecesor Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
