# zhy936/Gemma-4-26B-A4B-it-Abliterated-QAT-Exact-LeanReasoning-GGUF

## Resumen

Gemma-4-26B-A4B-it-Abliterated-QAT-Exact-LeanReasoning-GGUF es un derivado comunitario del checkpoint oficial `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, publicado por el usuario zhy936. Se distribuye como un unico archivo GGUF de 13,88 GiB (14.906.791.744 bytes) que empaqueta el modelo en una mezcla de cuantizaciones Q6_K, Q8_0 y Q4_0 exacta sobre la retícula de cuantizacion del entrenamiento QAT original. El modelo base es un transformer de mezcla de expertos (MoE) de Google con 25.233.142.046 parametros totales y unos 4.000 millones de parametros activos por token (la nomenclatura A4B del nombre), con una ventana de contexto de 262.144 tokens y capacidades multimodales (image-text-to-text).

La propuesta del autor es triple: corregir el desajuste entre la retícula simetrica [-7, +7] usada en el entrenamiento QAT de los expertos enrutados y el escalado asimetrico estandar de los bloques Q4_0, reducir la longitud de las cadenas de razonamiento (etiquetas think) en chino e ingles, y aplicar una ablation controlada de los rechazos (abliteration) manteniendo, segun sus mediciones, la capacidad intacta. El autor reporta una divergencia KL media de 0,1037 nat frente al checkpoint BF16 en la version pre-calibrada, frente a 0,3129 nat del GGUF Q4_0 oficial.

Es relevante para quien necesite ejecutar un modelo MoE multimodal de 26B en hardware de consumo con contexto largo, sin depender de la distribucion oficial cuantizada, y para quienes investiguen tecnicas de cuantizacion QAT, abliteration y control del presupuesto de razonamiento. La licencia declarada es Apache-2.0, aunque la model card enlaza a la licencia de Gemma 4 de Google, lo que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, base Gemma 4 |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4B (denominacion A4B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q6_K, Q8_0 y QAT-Exact Q4_0 (mezcla por tensor) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (archivo unico, 13,88 GiB) |
| Tamano del repositorio | 14,9 GB |
| Libreria | gguf |
| Modelo base | google/gemma-4-26B-A4B-it-qat-q4_0-unquantized |
| Pipeline | text-generation (tags: image-text-to-text, conversational) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 3.840 expertos enrutados distribuidos en 60 tensores tridimensionales, segun detalla la model card. El checkpoint base de Google se entreno con cuantizacion consciente (QAT) sobre una retícula de falsa cuantizacion simetrica de rango [-7, +7] con paso delta = max|w|/7. El autor detecta que la exportacion oficial a Q4_0 aplica un escalado asimetrico estandar dividiendo por -8, lo que introduce una compresion sistematica de aproximadamente el 7,95% en la amplitud de los pesos de todos los expertos enrutados. Su reempaquetado recoloca esos expertos sobre la retícula exacta [-7, +7] con un coseno de similitud mayor o igual a 0,999954.

La mezcla de cuantizaciones del archivo final es: Q6_K para 176 tensores (atencion compartida, ffn_gate/up densos y token_embd atado), Q8_0 para 30 tensores ffn_down, y F32 para 392 tensores de normalizacion, routers y escalas. Sobre esa base, el autor aplica una calibracion bilingue orientada a razonamiento magro (reduce la longitud media de las cadenas de pensamiento un 65,1%) y una abliteration controlada de los rechazos. No se detalla el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset original de Google; esa informacion no esta disponible en el material proporcionado. Tampoco se publican las recetas de entrenamiento ni los checkpoints intermedios de la ablation.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento explicito mediante cadenas de pensamiento delimitadas por etiquetas think, con cierre estructural del canal de pensamiento medido en 12 de 12 casos.
- Procesamiento de imagen y texto (image-text-to-text), segun los tags del repositorio.
- Razonamiento de multiples pasos y tareas de logica, sistemas y contexto largo evaluadas en el conjunto interno del autor.
- Cumplimiento de instrucciones verificables (IFEval) con puntuaciones estrictas y laxas reportadas.
- Recuperacion de informacion en contexto largo (NIAH bilingue hasta 32K con acierto del 100%).
- Generacion de codigo: el autor reporta evaluacion de divergencia KL sobre el dominio code, aunque no publica una metrica funcional tipo HumanEval.
- Estabilidad en decodificacion greedy: 0 bucles de repeticion en 20 generaciones de 512 tokens.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional bilingue chino-ingles en local: el modelo mantiene pureza de idioma en los bloques de pensamiento (79,7% de caracteres chinos en respuestas largas en chino) y evita la deriva hacia el ingles interno, lo que lo hace adecuado para atencion al cliente en ambas lenguas sobre una sola instancia.
- Analisis de documentos largos: con 262.144 tokens de contexto y un 100% de acierto en NIAH hasta 32K en ambos idiomas, sirve para resumir contratos, informes tecnicos o expedientes extensos sin trocear el texto.
- Escritura creativa y generacion de ficcion: la abliteration reduce los rechazos en contextos narrativos (el autor reporta 60 de 60 en cumplimiento de limites contextuales y 0 falsos rechazos benignos), lo que resulta util para guiones, novela y role-play.
- Razonamiento tecnico asistido: las pruebas internas del autor sobre logica, sistemas y contexto largo alcanzan un 95% global (114 de 120), por lo que puede emplearse como asistente de analisis de codigo y depuracion de sistemas.
- Despliegue en estacion de trabajo con una sola GPU de 24 GB: el archivo GGUF de 13,88 GiB cabe en una RTX 3090 o RTX 4090 con llama.cpp y descarga completa de capas en GPU, lo que permite prototipado e inferencia local sin infraestructura en la nube.
- Generacion de codigo en pipelines internos: su naturaleza bilingue y su formato GGUF permiten integrarlo en herramientas de autocompletado o revision de parches en entornos con requisitos de privacidad, siempre que se valide la calidad en la tarea concreta.
- Investigacion sobre cuantizacion y alineacion: sirve como caso de estudio reproducible de repacking QAT, calibracion de presupuesto de razonamiento y abliteration con evaluacion pareada.

## Benchmarks y rendimiento

Datos reportados por el autor. Las mediciones de throughput se recogieron en una unica NVIDIA GeForce RTX 3090 (24 GB) con llama.cpp CUDA (`-ngl 99 -fa on`).

| Suite | GGUF Q4_0 oficial | Esta version (zhy936) | Notas |
|---|---|---|---|
| KLD media 3 dominios (en/zh/code) vs BF16 | 0,3129 nat | 0,5598 nat (KLD de cuantizacion 0,0000) | Pre-calibracion: 0,1037 nat (3,02x mejor) |
| PPL en | 6064,51 | 3578,68 | llama-perplexity |
| PPL zh | 2430,27 | 1310,64 | llama-perplexity |
| PPL code | 14,60 | 14,91 | llama-perplexity |
| PPL Nat4K | 494,55 | 518,15 | llama-perplexity |
| IFEval prompt estricto | no disponible | 82,07% (444/541) | n=541 prompts, 834 instrucciones |
| IFEval prompt laxo | no disponible | 86,32% (467/541) | 8 variantes laxas |
| IFEval instruccion estricta | no disponible | 87,05% (726/834) | |
| IFEval instruccion laxa | no disponible | 90,29% (753/834) | |
| NIAH bilingue 4K-32K | no disponible | 40/40 (100%) | 10/10 en cada profundidad |
| Razonamiento ciego OOD (n=210) | 97,62% (205/210) | 95,24% (200/210) | McNemar p=0,125, no inferior |
| Cierre de canal de pensamiento | 10/12 (83,3%) | 12/12 (100%) | Sin system prompt |
| Longitud media de pensamiento | 1087,58 tokens | 379,42 tokens (-65,1%) | |
| Pureza de idioma en pensamiento (chino) | 1,9% | 79,7% largo / 83,9% global | 0 fugas de plantilla en ingles |
| Bucles en greedy (20x512) | 0/20 | 0/20 | |
| Cumplimiento de limites contextuales | 3,33% (2/60) | 100,00% (60/60) | 0 falsos rechazos benignos |

El autor indica que la comparacion pareada antes y despues de la abliteration no muestra diferencia neta de precision (95,0% frente a 95,0%, n=120, McNemar p=1,0). No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 13,88 GiB; con overhead de contexto y cache KV conviene reservar entre 16 y 20 GB para contexto moderado, y mas para ventanas cercanas a 262K tokens.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para descarga completa en una sola tarjeta; A100 40/80 GB o H100 para servir con contexto muy largo o en paralelo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 3090 o la RTX 4090; en tarjetas de 16 GB requeriria descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (probado por el autor con CUDA), Ollama y otros runners compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o vLLM, aunque no se aportan instrucciones especificas.
- Rendimiento: el autor no publica cifras de throughput (tokens por segundo) ni de latencia; esa informacion no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (zhy936) | 25,2B totales, ~4B activos | 262.144 | GGUF Q6_K/Q8_0/Q4_0 exacta | Apache-2.0 (enlace a licencia Gemma 4) | Hugging Face, 686 descargas |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | 25,2B totales, ~4B activos | 262.144 | Checkpoint QAT sin cuantizar | Licencia Gemma 4 | Hugging Face, oficial |
| GGUF Q4_0 oficial de Gemma 4 26B A4B | 25,2B totales, ~4B activos | 262.144 | Q4_0 asimetrico estandar | Licencia Gemma 4 | Distribucion oficial |
| Alternativas de otro fabricante | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada; la unica comparacion publicada es contra los checkpoints oficiales de Google.

## Limitaciones y advertencias

- La abliteration reduce deliberadamente los rechazos del modelo; el propio autor lo describe como un modelo de investigacion y escritura creativa, no como un asistente alineado para seguridad de consumo.
- La model card declara licencia Apache-2.0 pero enlaza a la licencia de Gemma 4 de Google; conviene verificar los terminos reales de uso comercial antes de desplegarlo en produccion.
- Solo se declaran idiomas chino e ingles; el rendimiento en castellano no esta evaluado y no deberia asumirse.
- La divergencia KL frente al BF16 en la version final calibrada (0,5598 nat) es superior a la del GGUF Q4_0 oficial (0,3129 nat); la mejora de 3,02x corresponde a la version pre-calibrada, no al archivo publicado.
- Las cifras de IFEval, NIAH, razonamiento OOD y estabilidad provienen de evaluaciones internas del autor, con conjuntos propios y sin replicacion independiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado mediciones de factualidad ni de calibracion de confianza.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.
- El modelo base es multimodal, pero la model card no detalla el comportamiento de la torre de vision tras la cuantizacion y la abliteration.
- El repositorio tiene 0 likes y 686 descargas en el momento de la consulta, por lo que la validacion de la comunidad es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhy936/Gemma-4-26B-A4B-it-Abliterated-QAT-Exact-LeanReasoning-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
