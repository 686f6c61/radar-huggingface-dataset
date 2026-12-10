# Samarth123456789/BMG-2.0-Base-GGUF

## Resumen

BMG-2.0-Base-GGUF es un empaquetado para inferencia local con llama.cpp del checkpoint Baby-Mutant-Gorilla-2.0-Base, publicado por el usuario Samarth123456789 en Hugging Face. El modelo subyacente es el Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 56.376.690.560 parametros totales, sobre el que el autor ha aplicado un mapa de cuantizacion con proteccion de precision y una politica de runtime (muestreo, turnos de reparacion con verificador y muestreo en tiempo de test). No incluye adaptadores de la Stage 4A: segun la model card, los adaptadores DPO+OPSD de esa campana se midieron como una regresion y no se fusionaron.

El artefacto es relevante para desarrolladores que necesitan ejecutar un modelo de gran tamano con capacidades agenticas y de vision en hardware de consumo o estaciones de trabajo con una sola GPU, sin depender de infraestructura en la nube. El repositorio ocupa 130,5 GB e incluye cuatro variantes de cuantizacion GGUF (IQ4_XS, Q3_K_M, Q4_K_XL) mas un proyector multimodal BF16 y una plantilla de chat para harnesses agenticos.

La propuesta tecnica se apoya en tres pilares: una tabla N-gram de aproximadamente 20.500 millones de parametros que permanece en RAM del host, cabezas de atencion y enrutadores fijados en precision alta (F32 y Q8_0) en todas las variantes, y una cabeza de decodificacion especulativa MTP (multi-token prediction) opcional que acelera la generacion aunque no es bit a bit lossless. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen4-35B-A3B) con hyper-connections y cabeza MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura A3B del base sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de serving usa `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS, Q3_K_M, Q4_K_XL (GGUF); PLE en IQ4_NL o F16 segun variante |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | GGUF (safetensors para el conteo de parametros) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con enrutamiento por expertos (82 puertas de enrutador segun la auditoria de cuantizacion) y una tabla de embeddings por capa (PLE, per-layer embeddings) de aproximadamente 20.500 millones de parametros que se mantiene en RAM del host. Incorpora ademas hyper-connections y una cabeza de prediccion multi-token (MTP) en el bloque `blk.40` que actua como borrador para decodificacion especulativa. El empaquetado GGUF fija en todas las variantes las 82 puertas de enrutador en F32, la atencion y los expertos compartidos en Q8_0, la cabeza MTP en Q8_0 con normas F32, las hyper-connections en Q8_0 y la capa de salida en Q8_0; los expertos enrutados llevan el tipo de la variante mas promociones automaticas Q5_K en down-projections sensibles.

Sobre el entrenamiento no se proporciona informacion sobre volumen de tokens, composicion del dataset ni proceso de alineacion para este checkpoint concreto. La model card menciona que existio una campana Stage 4A con adaptadores DPO+OPSD, pero que se descartaron por medirse como regresion y no se fusionaron en este artefacto. La innovacion tecnica destacable es la politica de runtime: muestreo fijado (temperatura 1.0, top_p 0.95, top_k 20), turnos de reparacion con verificador y best-of-K en tiempo de test, que el autor presenta como parte integral del rendimiento medido.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de pensamiento mediante etiquetas think en la plantilla de chat.
- Generacion de codigo, con resultados internos de 44/48 en la suite de coding hard120 bajo configuracion K=4 con reparacion.
- Uso de herramientas (tool calling) y abstencion: la model card reporta 35/36 en la suite de tools y una prueba funcional de tool call con abstencion superada.
- Capacidades de vision mediante el proyector `mmproj-BMG-2.0-Base-BF16.gguf`, que se anade a cualquier variante de cuantizacion.
- Decodificacion especulativa opcional con la cabeza MTP, con aceptacion de borradores del 84-99 por ciento y una aceleracion aproximada de 1,5x.
- Soporte de harnesses agenticos mediante `chat_template.jinja`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local: con 44/48 en la suite interna de coding bajo K=4 y reparacion, el modelo puede integrarse en un IDE o pipeline de revision de parches ejecutandose en una GPU de 24 GB con la variante IQ4_XS, sin enviar codigo propietario a servicios externos.
- Agente con tool calling: la puntuacion de 35/36 en tools y la plantilla de chat para harnesses agenticos permiten construir agentes que invocan APIs, consultan bases de datos o ejecutan comandos en un bucle multi-paso.
- Procesamiento de documentos con vision: el proyector mmproj permite pasar imagenes junto al texto, util para extraccion de datos de facturas, capturas o diagramas en un flujo de back office.
- Razonamiento STEM asistido: con 36/36 en la suite STEM interna bajo K=4, es adecuado para tutoria tecnica o verificacion de calculos donde se pueda aplicar best-of-4 con turno de reparacion.
- Despliegue en estacion de trabajo con una sola GPU: la variante Q3_K_M de 30 GB esta pensada para GPUs de 16 GB manteniendo la tabla PLE en RAM del host, lo que permite prototipado local de agentes sin cluster.
- Auditoria y evaluacion reproducible: la variante Q4_K_XL con PLE en F16 y la recomendacion de desactivar MTP para auditorias permiten ejecutar comparaciones deterministas token a token.
- Servicio de inferencia autoalojado: con llama-server, flags de atencion flash y cache KV cuantizada q8_0, se puede montar un endpoint conversacional compatible con clientes OpenAI sobre hardware propio.

## Benchmarks y rendimiento

Los datos disponibles son de suites internas del autor, no de benchmarks publicos. Configuracion bloqueada: temperatura 1.0, top_p 0.95, top_k 20.

| Suite | Configuracion | Resultado |
|---|---|---|
| hard120 (120 prompts) | K=4 best-of-4 + 1 turno de reparacion | 115/120 (coding 44/48, tools 35/36, STEM 36/36) |
| hard120 | K=1 sin reparacion | 97/120 |
| frontier60 (60 prompts) | K=4 | 52/60 global; 34/40 en coding+STEM |
| frontier60 | K=1 | 26/40 en coding+STEM (ruido de ±4 entre ejecuciones) |

Rendimiento de inferencia medido en una A40: 94,7 tok/s sin MTP; con decodificacion especulativa rapida (`--spec-draft-n-max 2`) la aceptacion de borradores es del 84-99 por ciento y la aceleracion aproximada de 1,5x. GPQA-Diamond, LiveCodeBench, AIME25 y DeepSWE no se han medido para esta release, y la model card advierte explicitamente de no atribuir a este artefacto las puntuaciones del modelo base.

## Requisitos de hardware

- VRAM estimada: 32 GB para IQ4_XS (pensada para GPUs de 24 GB), 30 GB para Q3_K_M (GPUs de 16 GB), 61 GB para Q4_K_XL (32-48 GB, uso de auditoria). A esto se suma el proyector de vision de 0,9 GB si se usa.
- RAM del host: la tabla PLE de aproximadamente 20.500 millones de parametros debe residir en RAM del sistema mediante `-ot per_layer_token_embd=CPU`; conviene prever al menos 40-48 GB de RAM libre.
- GPUs recomendadas: A40 (medicion de referencia), A100 y H100 para las variantes mayores; RTX 4090 (24 GB) para IQ4_XS; GPUs de 16 GB para Q3_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 con IQ4_XS y en GPUs de 16 GB con Q3_K_M, siempre que se disponga de RAM de sistema suficiente para la tabla PLE.
- Opciones de despliegue: llama.cpp / llama-server con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --jinja`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estilo OpenAI. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 94,7 tok/s en A40 sin MTP; aproximadamente 1,5x con MTP a cambio de perder determinismo bit a bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BMG-2.0-Base-GGUF | 56,4B totales (MoE) | no disponible | Apache-2.0 | GGUF en HF | Cuantizacion con proteccion de precision, vision via mmproj, MTP opcional |
| Qwen4-35B-A3B (base) | ~35B (MoE, ~3B activos segun nomenclatura) | no disponible | Apache-2.0 | safetensors en HF | Modelo original; BMG hereda arquitectura y pesos |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

La comparacion con otras familias MoE de tamano similar (Mixtral, DeepSeek, Qwen3-MoE) no puede sustentarse con datos de la informacion disponible; cualquier cifra seria especulativa.

## Limitaciones y advertencias

- Los benchmarks reportados son suites internas del autor (hard120, frontier60) y no equivalen a MMLU, HumanEval, GPQA-Diamond, LiveCodeBench, AIME25 ni DeepSWE; no deben citarse como resultados de benchmarks publicos.
- MTP no es bit a bit lossless en esta build: con decodificacion greedy, 2 de 5 prompts de prueba produjeron texto distinto con MTP tanto a n-max 1 como a n-max 2. Para auditorias debe usarse sin MTP.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- No se especifican idiomas soportados; el rendimiento multilingue es desconocido.
- La longitud de contexto no esta declarada; el ejemplo de serving usa 16384 tokens y no hay garantia de contexto nativo mayor.
- La tabla PLE de ~20,5B parametros en RAM del host implica que el modelo no es completamente autonomo en GPU; un host con RAM insuficiente degradara el rendimiento o fallara.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card incluye abstencion como capacidad verificada, pero no cuantifica tasas de alucinacion.
- Sesgos conocidos: no disponible.
- La licencia Apache-2.0 permite uso comercial, pero al derivar del Qwen4-35B-A3B conviene revisar los terminos del modelo base y la procedencia de los pesos antes de un despliegue comercial.
- La variante Q4_K_XL de 61 GB puede no caber en GPUs de 32 GB si se suma el proyector de vision y la cache KV; verificar el presupuesto de VRAM antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samarth123456789/BMG-2.0-Base-GGUF
- Modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Paper, blog o repositorio del autor: no disponible en la informacion proporcionada
- Demo o espacio de inferencia: no disponible en la informacion proporcionada
