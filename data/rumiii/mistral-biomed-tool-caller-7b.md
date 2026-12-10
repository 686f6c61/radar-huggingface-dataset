# Rumiii/Mistral-BioMed-Tool-Caller-7B

## Resumen

Mistral-BioMed-Tool-Caller-7B es un ajuste fino de mistralai/Mistral-7B-Instruct-v0.3 especializado en la seleccion y generacion de llamadas a herramientas en el dominio biomedico. Lo desarrolla el usuario Rumiii y resuelve un problema concreto: dado un enunciado biomedico y un conjunto de esquemas de herramientas disponibles, el modelo debe elegir la herramienta correcta y emitir los argumentos en el formato nativo `[TOOL_CALLS]` de Mistral. Frente a un modelo generalista, que suele fallar en el formato y en la seleccion precisa de endpoints cientificos, este ajuste concentra su entrenamiento en 127 herramientas de tres familias de APIs biomedicas (NCBI E-utilities, UniProt REST y Ensembl REST).

El modelo parte de la arquitectura Mistral-7B (transformer denso, 7.248 millones de parametros) y se entrena mediante QLoRA de 4 bits con Unsloth sobre el dataset BioTool, con una mezcla de aproximadamente el 10% de datos de instrucciones generales para preservar la capacidad conversacional del modelo base. La relevancia actual es alta para pipelines de investigacion en genomica y proteomica que necesitan un enrutador de herramientas fiable y ligero, desplegable en hardware modesto, aunque con margen de mejora claro en la generacion exacta de argumentos.

El contexto heredado del modelo base es de 32.768 tokens, la licencia es Apache 2.0 y el modelo solo declara soporte de ingles. Su interes practico esta en la capa de orquestacion de agentes cientificos, no en la generacion de conocimiento biomedico de novo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; pesos publicados en safetensors (fp16/bf16); cuantizacion GGUF/AWQ/GPTQ no publicada oficialmente |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 14,8 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA de 4 bits sobre Mistral-7B-Instruct-v0.3, un transformer decoder-only denso con atencion de ventana deslizante y RoPE, sin componentes MoE ni SSM. El adaptador LoRA tiene rango 32 y alpha 32, con modulos objetivo q/k/v/o_proj y gate/up/down_proj, lo que supone 83.886.080 parametros entrenables (1,14% del total). El entrenamiento se ejecuto durante una sola epoca en una unica GPU Tesla T4 de Kaggle, con una perdida final de aproximadamente 0,27.

Los datos proceden de BioTool, un conjunto de 7.040 pares verificados manualmente de consulta a llamada de API, del cual se usaron 5.408 ejemplos tras el filtrado, mezclados con 540 ejemplos de instrucciones generales de HuggingFaceH4/no_robots (aproximadamente un 10% del total) para mitigar el olvido catastrofico. No se documenta una fase de RLHF ni DPO posterior; el ajuste es puramente supervisado sobre pares de instruccion y llamada. La innovacion practica no esta en la arquitectura sino en la cobertura: 127 herramientas de NCBI E-utilities (esearch, efetch, elink, BLAST), UniProt REST (proteinas, proteomas, taxonomia) y Ensembl REST (mapeo de coordenadas, prediccion de efectos de variantes, genomica comparativa).

## Capacidades

- Seleccion de herramienta a partir de un enunciado en lenguaje natural y un catalogo de esquemas JSON, con una precision reportada del 99,8% y del 100% en NCBI, Ensembl y UniProt.
- Generacion de argumentos de llamada en el formato nativo `[TOOL_CALLS]` de Mistral, con una precision de nombre de parametro del 90,4%.
- Soporte de function calling y tool calling compatible con `apply_chat_template` de Hugging Face y con el esquema `tools` de OpenAI.
- Razonamiento de un solo paso orientado a la emision de la llamada; no se documenta un modo de razonamiento extendido ni etiquetas think.
- Conversacion multi-turno basica preservada por la mezcla de datos generales, aunque el foco es la llamada a herramienta.
- Capacidades multilingues limitadas al ingles segun la model card.
- Sin vision, audio ni otras modalidades.

## Casos de uso

- Enrutador de herramientas en un agente bioinformatico: el modelo recibe la pregunta del investigador y el catalogo de endpoints de NCBI, UniProt y Ensembl, y devuelve la llamada concreta que el orquestador ejecutara. Su alta precision de seleccion (99,8%) lo hace adecuado como primera etapa de un pipeline agentico.
- Busqueda bibliografica automatizada en PubMed: con la herramienta esearch expuesta, el modelo traduce consultas como "articulos sobre mutaciones BRCA1" en llamadas con los parametros `db` y `term` correctos, reduciendo el trabajo de construir consultas Entrez manualmente.
- Extraccion de secuencias y registros: integrado en un servicio que encadena esearch y efetch para recuperar registros de GenBank o proteinas de UniProt a partir de una descripcion en lenguaje natural.
- Mapeo de coordenadas genomicas: uso de los endpoints de Ensembl para convertir posiciones entre ensamblados o entre identificadores de transcrito, con el modelo generando los parametros de la llamada.
- Prediccion de efectos de variantes: delegacion en la API de Ensembl VEP a traves de una llamada generada por el modelo, util en pipelines de anotacion de variantes.
- Prototipado rapido de asistentes cientificos: al ser un modelo de 7B con licencia Apache 2.0, se puede desplegar en una unica GPU para validar flujos de tool calling antes de invertir en modelos mayores.
- Evaluacion y generacion de datos sinteticos de llamadas: el modelo puede usarse para etiquetar pares consulta-herramienta en la construccion de nuevos datasets de function calling biomedico.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son metricas internas de tool calling sobre el conjunto de evaluacion del autor:

| Metrica | Resultado |
|---|---|
| Precision de seleccion de herramienta | 99,8% |
| Precision de nombre de parametro | 90,4% |
| Precision de valor de parametro | 65,1% |
| Correccion de llamada completa | 53,1% |
| Coincidencia exacta con la llamada de referencia | 34,7% |
| Precision de seleccion en NCBI | 100% |
| Precision de seleccion en Ensembl | 100% |
| Precision de seleccion en UniProt | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otros modelos en las mismas metricas.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 14,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 16 y 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB; en 4 bits (bitsandbytes o GGUF Q4), alrededor de 4,5 a 5,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servir en fp16 con concurrencia alta; L40S o A10G para produccion moderada; RTX 4090 (24 GB) para fp16 en una sola tarjeta.
- Consumer GPU: cabe en RTX 4090 y RTX 3090 en fp16; en RTX 4070 Ti, RTX 4060 Ti 16 GB o similares requiere cuantizacion a 8 o 4 bits.
- Despliegue: transformers con `device_map="auto"`, vLLM y TGI (el modelo esta etiquetado como `text-generation-inference` y `endpoints_compatible`), llama.cpp u Ollama si se generan pesos GGUF, y Unsloth para reentrenamiento o ajuste adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un 7B denso, el rendimiento esperado es el tipico de Mistral-7B en el hardware indicado, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-BioMed-Tool-Caller-7B | 7,25B | 32.768 | Tool calling biomedico (NCBI, UniProt, Ensembl) | Apache 2.0 | Hugging Face, 23 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 | Instrucciones generales, function calling generico | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Modelos de tool calling generalistas de 7B (p. ej. variantes de Qwen o Llama ajustadas para function calling) | 7-8B | Variable | Function calling generico, sin cobertura de APIs cientificas | Variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible: el autor no publica resultados frente al modelo base ni frente a otros ajustes en las mismas metricas de tool calling biomedico. La ventaja diferencial frente a Mistral-7B-Instruct-v0.3 es la cobertura especifica de 127 herramientas cientificas y el formato de llamada consistente; la desventaja es el estrecho dominio y el bajo volumen de adopcion (23 descargas, 0 likes), lo que implica poca validacion externa.

## Limitaciones y advertencias

- La correccion de llamada completa es del 53,1% y la coincidencia exacta del 34,7%: los valores de parametro fallan con frecuencia (65,1% de precision), por lo que en produccion es necesario validar y reparar argumentos antes de ejecutar la llamada.
- Cobertura limitada a tres familias de APIs (NCBI, UniProt, Ensembl); no cubre ICD-10, bases de datos de farmacos ni registros de ensayos clinicos, segun admite el autor.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente degradara la calidad de los argumentos.
- Entrenado con una sola epoca y 5.408 ejemplos en una T4: el propio autor indica que se necesita mas experimentacion sobre estrategia y duracion del entrenamiento.
- Riesgo de alucinacion en nombres de parametros y valores (identificadores de genes, accesiones, coordenadas), especialmente fuera de la distribucion de BioTool.
- Sesgos no documentados: no hay evaluacion de sesgos de dominio, geograficos ni de representacion de organismos en el dataset.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset BioTool deben verificarse por separado; el dataset se cita como arXiv 2605.05758 sin detalle de licencia en la informacion disponible.
- Adopcion muy baja (23 descargas, 0 likes) y creado en agosto de 2026: no hay evidencia de uso en produccion ni auditorias independientes.
- No se publican pesos cuantizados oficiales; cualquier GGUF o AWQ disponible seria de terceros y sin validacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Mistral-BioMed-Tool-Caller-7B
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Dataset BioTool: https://huggingface.co/datasets/gxx27/BioTool
- Paper BioTool: https://arxiv.org/abs/2605.05758
- Dataset de instrucciones generales: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
