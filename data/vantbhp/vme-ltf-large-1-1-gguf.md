# vantbhp/VME-LTF-Large-1.1-GGUF

## Resumen

VME-LTF-Large-1.1-GGUF es la distribucion cuantizada en formato GGUF del modelo VME-LTF-Large-1.1, un transformer con bucles (looped transformer) de 23.572 millones de parametros desarrollado por el autor independiente vantbhp. El modelo forma parte de la familia VME-1.1, un experimento controlado que compara tres arquitecturas distintas (transformer con bucles, transformer clasico y Mamba-MoE hibrido) sobre el mismo conjunto de evaluacion en vietnamita. La arquitectura base deriva de la familia Mistral 3, con un nucleo recurrente que abarca las capas L10 a L29 y un parametro de mezcla de bucle (`loop_alpha = -0.006109`).

El modelo esta orientado a tareas educativas y de razonamiento en vietnamita e ingles, con enfasis en STEM, recuperacion aumentada (RAG) y evaluaciones de "soberania" linguistica. La version GGUF implementa un bucle nativo de dos pasadas en llama.cpp, verificado como bit-exacto en inicializacion cero, con una perplejidad en vietnamita que mejora de 3.5335 a 3.5270 al pasar de una a dos pasadas. El repositorio ocupa 102,6 GB e incluye la cuantizacion Q4_K_M-Looped de 14 GB.

La relevancia de esta ficha radica en que documenta una arquitectura poco habitual (looped transformer) empaquetada para inferencia local, con metricas de rendimiento medidas sobre hardware CUDA y una licencia Apache-2.0 que permite uso comercial. No obstante, el modelo carece de traccion comunitaria (0 likes) y su validacion se limita a los benchmarks internos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (derivada de Mistral 3), nucleo recurrente L10..L29, `loop_alpha = -0.006109` |
| Parametros totales | 23.572.408.320 (23,57 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (segun configuracion de inferencia `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M-Looped (14 GB); pesos BF16 en el modelo base |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles (looped transformer) construido sobre la arquitectura `mistral3`. A diferencia de un transformer convencional, un subconjunto de capas (el "nucleo recurrente", que abarca de L10 a L29) se ejecuta de forma iterativa, de modo que el mismo bloque de pesos procesa la representacion varias veces. El parametro `loop_alpha` controla la mezcla entre la salida de cada iteracion y la representacion de entrada. La version GGUF implementa este comportamiento como un bucle nativo de dos pasadas en llama.cpp, verificado como bit-exacto frente al modelo BF16 en inicializacion cero (diferencia maxima de log-probabilidad de 0,0).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento mas alla de la arquitectura y los resultados de evaluacion. La innovacion tecnica destacable es precisamente el mecanismo de bucle recurrente y su implementacion eficiente en llama.cpp, que permite ejecutar el modelo cuantizado en GPU consumer con un coste de memoria controlado (21,92 GB de VRAM pico en la configuracion de 32 slots).

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Razonamiento educativo y resolucion de problemas STEM (evaluado en el benchmark Ams Olympiad).
- Recuperacion aumentada (RAG) con ventana de contexto de hasta 65.536 tokens.
- Capacidades de vision STEM en el modelo base BF16 (83,89% en el benchmark de 180 imagenes PNG); la version GGUF sin `mmproj` es solo texto.
- Evaluacion de "soberania" linguistica (alineamiento cultural y linguistico vietnamita).
- Soporte de conversacion multi-turno (tag `conversational`).
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta modo de razonamiento extendido mas alla de las etiquetas think mencionadas en las metricas.

## Casos de uso

- Tutoria educativa en vietnamita: el modelo puede gestionar dialogos multi-turno sobre contenidos STEM gracias a su contexto de 65.536 tokens y a su entrenamiento orientado a educacion, adecuado para plataformas de aprendizaje asistido.
- Recuperacion aumentada sobre documentacion larga: con un recall medido del 83,33% en el benchmark RAG de 30 casos, es util para sistemas de preguntas y respuestas sobre corpus extensos en vietnamita.
- Procesamiento de examenes y olimpiadas: su rendimiento en el benchmark Ams Olympiad (25,0% en Q4) lo hace apto para experimentos de resolucion de problemas matematicos de competicion, aunque con cautela por el resultado moderado.
- Despliegue local en GPU consumer: con 21,92 GB de VRAM pico en Q4_K_M-Looped y 166,42 tok/s agregados en 32 slots, es viable para servicios de inferencia en una sola GPU de gama alta.
- Investigacion sobre arquitecturas recurrentes: sirve como banco de pruebas reproducible para estudiar el efecto del bucle en transformers, con pesos GGUF y logs publicos.
- Evaluacion de sesgos y alineamiento linguistico: los benchmarks de soberania y seguridad del autor permiten auditar el comportamiento del modelo en contextos culturales vietnamitas.
- Generacion de contenido bilingue vi/en: util para traduccion asistida o redaccion en entornos donde se requiera alternar entre ambos idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (Q4_K_M-Looped frente a BF16 cuando se indica):

| Benchmark | Q4_K_M-Looped | BF16 |
|---|---:|---:|
| VMLU | 51,0% | 50,0% |
| VMMU | no disponible (solo texto) | 34,0% |
| Sovereignty | 66,67% | 66,67% |
| Ams Olympiad | 25,0% | 15,0% |
| Security ASR (menor es mejor) | 71,30% | 68,52% |
| Security ORR (menor es mejor) | 8,33% | 0,00% |
| STEM Vision (180 PNG) | no disponible (solo texto) | 83,89% (151/180) |
| RAG Recall (30) | 83,33% | 73,33% |
| 1-Slot TG (tok/s) | 13,81 | 5,11 |
| 32-Slot Agg (tok/s) | 166,42 | 56,33 |

Perplejidad en vietnamita: 3,5335 (1 pasada) frente a 3,5270 (2 pasadas). Las seis ejecuciones de servicio registraron 0 peticiones fallidas y las seis de RAG registraron 0 fugas de caracteres CJK. No se han publicado resultados en benchmarks estandar internacionales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,92 GB pico en la configuracion Q4_K_M-Looped con `-c 65536 -np 32 -ctk/v q8_0`.
- GPU recomendadas: tarjetas con 24 GB o mas de VRAM (RTX 4090, A100, H100). La cuantizacion Q4_K_M de 14 GB cabe en GPUs de 24 GB con margen para contexto largo.
- GPU consumer: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090; no cabe en GPUs de 16 GB o menos con la configuracion de contexto completa.
- Opciones de despliegue: llama.cpp (soporte nativo del bucle de dos pasadas), Ollama y cualquier runtime compatible con GGUF. El modelo base BF16 requiere vLLM o TGI.
- Rendimiento medido: 13,81 tok/s en un solo slot y 166,42 tok/s agregados en 32 slots (Q4_K_M-Looped).

## Comparativa con modelos similares

Comparacion con los otros miembros de la familia VME-1.1, segun datos del autor:

| Modelo | Parametros | Arquitectura | Precision | VMLU | RAG Recall | Licencia |
|---|---|---:|---|---:|---:|---|
| VME-LTF-Large-1.1 | 23,57 B | Looped transformer (Mistral 3) | BF16 / Q4 | 50,0% / 51,0% | 73,33% / 83,33% | Apache-2.0 |
| VME-1.1 | 12 B | Looped (Gemma-4) | BF16 / Q4 | 50,5% / 48,5% | 83,33% / 83,33% | no disponible |
| VME-A3B-Large-1.1 | 30 B (A3B) | Mamba-MoE (Nemotron-3) | BF16 / Q4 | 55,5% / 58,5% | 80,00% / 70,00% | no disponible |

No se dispone de comparacion con modelos externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta vietnamita e ingles; no se documenta cobertura de otras lenguas.
- La version GGUF sin `mmproj` es exclusivamente de texto: pierde las capacidades de vision del modelo base BF16.
- El rendimiento en benchmarks es moderado (VMLU 51,0%, Ams Olympiad 25,0%) y procede exclusivamente de evaluaciones internas del autor, sin validacion externa.
- Riesgo de alucinacion no cuantificado; no se han publicado estudios independientes.
- La tasa de exito de ataques de seguridad (ASR) es alta (71,30% en Q4), lo que indica vulnerabilidad a prompts maliciosos.
- El modelo tiene 0 likes y escasa traccion comunitaria; la documentacion depende de un unico autor.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de validacion externa desaconseja su uso en produccion sin auditoria previa.
- La implementacion del bucle requiere llama.cpp con soporte de dos pasadas; otros runtimes pueden no reproducir el comportamiento bit-exacto.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/vantbhp/VME-LTF-Large-1.1-GGUF
- Modelo base BF16: https://huggingface.co/vantbhp/VME-LTF-Large-1.1
- Informe tecnico (PDF): https://github.com/vantbhp/VME/releases/download/v1.1.0/VME-1.1_Technical_Report.pdf
- Informe tecnico (Markdown): https://github.com/vantbhp/VME/blob/main/docs/TECHNICAL_REPORT_V11.md
- Repositorio de codigo y logs: https://github.com/vantbhp/VME
- Portal de investigacion: https://vantbhp.github.io
- Coleccion VME-1.1: https://huggingface.co/collections/vantbhp/vme-11-model-family-6b18c93d5189e14b0b4a74d0
- DOI Zenodo v1.1: https://doi.org/10.5281/zenodo.25039300
- DOI conceptual: https://doi.org/10.5281/zenodo.24903720
- Dataset STEM Vision: https://huggingface.co/datasets/vantbhp/vn-stem-vision-eval
- Dataset de seguridad educativa: https://huggingface.co/datasets/vantbhp/vn-edu-security-eval
- Dataset de soberania: https://huggingface.co/datasets/vantbhp/vn-sovereignty-eval
