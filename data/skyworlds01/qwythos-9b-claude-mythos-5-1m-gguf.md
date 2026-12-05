# SkyWorlds01/Qwythos-9B-Claude-Mythos-5-1M-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-GGUF es la distribucion en formato GGUF del modelo empero-ai/Qwythos-9B-Claude-Mythos-5-1M, desarrollado por Empero AI. Se trata de un modelo de razonamiento de 8.950 millones de parametros derivado de Qwen3.5-9B, sometido a un post-entrenamiento de parametros completos sobre mas de 500 millones de tokens de trazas de cadena de pensamiento generadas internamente con la herramienta `rethink` de Empero. El autor de la cuantizacion es SkyWorlds01 y el repositorio incluye pesos en multiples precisiones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16), variantes con cabeza MTP para decodificacion especulativa y un proyector multimodal separado.

El modelo declara una ventana de contexto de 1.048.576 tokens (1M) mediante escalado de rope tipo YaRN activado por defecto, soporte nativo de function calling segun la especificacion de Qwen3.5 y capacidad de entrada de imagen heredada del modelo base Qwen3.5-9B, cuya torre de vision permanecio congelada durante el SFT. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Es relevante ahora porque combina un tamano contenido (apto para GPU de consumo en cuantizaciones Q4_K_M de unos 5,6 GB), contexto extremo y razonamiento explicito, lo que lo situa en el nicho de modelos locales para tareas agente y de analisis de documentos largos. Las cifras de mejora declaradas frente a Qwen3.5-9B son notables (+34 puntos en MMLU, +30 en gsm8k-strict, +19 en gsm8k-flex), aunque proceden del autor y no de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-9B, con cabeza MTP opcional y torre de vision CLIP-style congelada |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) mediante YaRN rope-scaling activado por defecto |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 (cada una en variante normal y variante con MTP) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF F16 separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con 8,95 mil millones de parametros, heredado de Qwen3.5-9B. Sobre esa base se realizo un post-entrenamiento de parametros completos (full-parameter) con mas de 500 millones de tokens de trazas de razonamiento de alta calidad generadas por la herramienta interna `rethink` de Empero AI, segun la model card. El modelo incluye una cabeza MTP (multi-token prediction) compatible con Qwen3.5 que puede restaurarse en los GGUF para habilitar decodificacion especulativa con llama.cpp (`--spec-type draft-mtp`), lo que acelera la generacion al proponer varios tokens por paso.

La torre de vision procede del modelo base Qwen3.5-9B y se mantuvo congelada durante el SFT, que fue exclusivamente de texto; por tanto, el comportamiento multimodal es identico al de Qwen3.5-9B. El proyector `mmproj` es intercambiable con cualquier `mmproj-*.gguf` de la comunidad para Qwen3.5-9B. No se detalla en la informacion disponible la composicion exacta del dataset, el uso de RLHF o DPO, ni el numero total de tokens de preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento explicito con cadena de pensamiento, entrenado sobre trazas de razonamiento de estilo Claude Mythos y Claude Fable.
- Razonamiento matematico: mejoras declaradas de +30 puntos en gsm8k-strict y +19 en gsm8k-flex frente a Qwen3.5-9B.
- Function calling nativo segun la especificacion de Qwen3.5.
- Capacidades agente y razonamiento multi-paso, con etiquetas think para separar el razonamiento de la respuesta.
- Entrada de imagen: descripcion detallada, OCR impreso y manuscrito, lectura de graficos y tablas, comprension de UI y documentos, razonamiento espacial basico (heredado de Qwen3.5-9B).
- Contexto largo de hasta 1M tokens para analisis de documentos extensos y conversaciones multi-turno.
- Dominios especializados declarados en los tags: ciberseguridad y biomedicina.
- Modelo marcado como "uncensored" por el autor.
- Multilingue: no disponible (solo ingles declarado).

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1M de tokens de contexto puede ingerir arboles de codigo completos o manuales tecnicos y responder preguntas cruzadas sin trocear el material.
- Agente de automatizacion con tool calling: al soportar function calling nativo segun la especificacion de Qwen3.5, puede integrarse en orquestadores que invoquen APIs, bases de datos o shells en flujos multi-paso.
- Asistente local de razonamiento matematico y cientifico: las mejoras declaradas en gsm8k lo hacen adecuado para resolucion de problemas paso a paso en entornos sin conexion, con cuantizacion Q4_K_M en GPU de consumo.
- Procesamiento de documentos escaneados: combinando el proyector multimodal con OCR y lectura de tablas, sirve para extraer datos de facturas, informes o formularios en pipelines por lotes.
- Analisis de seguridad y bioseguridad asistido: los tags de ciberseguridad y biomedicina y su caracter "uncensored" lo orientan a revision de informes tecnicos y explicaciones de mecanismos, siempre con supervision humana.
- Despliegue en estaciones de trabajo sin GPU dedicada de datacenter: los GGUF Q4_K_M (5,63 GB) caben en GPUs consumer y permiten servir una API compatible con OpenAI mediante llama-server.
- Prototipado de agentes con decodificacion especulativa: las variantes MTP con `--spec-type draft-mtp` reducen la latencia en bucles agente donde importa el throughput de tokens.

## Benchmarks y rendimiento

| Benchmark | Qwythos-9B | Qwen3.5-9B (base) | Delta declarado |
|---|---|---|---|
| MMLU | no disponible (valor absoluto) | no disponible | +34 puntos |
| gsm8k-strict | no disponible (valor absoluto) | no disponible | +30 puntos |
| gsm8k-flex | no disponible (valor absoluto) | no disponible | +19 puntos |

La model card solo publica los deltas frente al modelo base, no los valores absolutos, y no se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos): Q4_K_M 5,63 GB; Q5_K_M 6,47 GB; Q6_K 7,36 GB; Q8_0 9,53 GB; BF16 17,92 GB. Las variantes MTP anaden entre 0,25 y 0,5 GB.
- Proyector de vision: 0,92 GB adicionales en F16 si se usa entrada de imagen.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q8_0 con contexto amplio; RTX 4070/4060 Ti (12-16 GB) para Q5_K_M o Q6_K; GPUs de 8 GB para Q4_K_M con contexto moderado. Para contexto de 1M completo se requiere offloading a RAM o GPUs de datacenter (A100, H100) por el coste de la cache KV.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M a Q8_0 segun VRAM disponible.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/empero-ai/...:Q4_K_M`), LM Studio, jan, KoboldCpp. Compatible con API OpenAI en llama-server.
- Latencia y throughput: no disponible; las variantes MTP con `--spec-draft-n-max 6` estan pensadas para reducir latencia mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M | 8,95B denso | 1M (YaRN) | Apache 2.0 | Razonamiento post-entrenado, vision heredada, MTP opcional |
| Qwen3.5-9B (base) | 9B denso | no disponible | no disponible | Modelo base; Qwythos declara +34 MMLU y +30 gsm8k-strict sobre el |
| Alternativas de ~9B con contexto largo | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria distintos del propio modelo base.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El contexto de 1M depende de YaRN activado por defecto; la calidad en la parte mas alta de la ventana no esta verificada y el coste de cache KV es elevado.
- Las cifras de mejora (+34 MMLU, +30 gsm8k-strict, +19 gsm8k-flex) proceden del autor y no de evaluacion independiente; no se publican valores absolutos.
- Riesgo de alucinacion inherente a modelos de razonamiento post-entrenados sobre trazas sinteticas; requiere verificacion en produccion.
- La etiqueta "uncensored" implica menor rechazo de contenido sensible; debe acompanarse de filtros y politicas de uso en despliegues publicos.
- La vision es la del Qwen3.5-9B base congelado: no ha sido afinada y hereda sus sesgos y errores de OCR.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion ni validacion de la comunidad.
- El repo ocupa 96,2 GB por incluir todas las variantes; conviene descargar solo el archivo necesario.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B subyacente antes de explotacion comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SkyWorlds01/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Organizacion Empero: https://empero.org
- llama.cpp: https://github.com/ggml-org/llama.cpp
