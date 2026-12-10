# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. Se trata de una conversión de pesos orientada a despliegue local que incluye, además de las cuantizaciones estándar (Q8_0 a IQ1_S), componentes adicionales como proyectores de visión multimodales (mmproj), pesos auxiliares MTP para decodificación especulativa y tablas de engranas (engram) intercambiables para repartir carga entre VRAM y RAM del sistema.

El modelo base es un modelo multimodal de tipo image-text-to-text de la familia Qwen4, con aproximadamente 20.480 millones de parámetros según los tensores reales en safetensors (el nombre comercial "35B-A3B" sugiere una arquitectura de mezcla de expertos con unos 3 mil millones de parámetros activos, aunque este dato no se confirma en la información disponible). La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

La relevancia de esta ficha radica en que el repositorio ofrece presets específicos para distintos presupuestos de VRAM (desde 12 GB hasta 32 GB con cero offload), lo que permite ejecutar un modelo de esta escala en hardware de consumo con distintos compromisos de precisión. El repositorio ocupa 806,2 GB e incluye 96.948 descargas, lo que indica una adopción considerable pese a tener solo 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE) segun nomenclatura A3B; detalles no confirmados |
| Parametros totales | 20.480.458.752 (dato real en safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, ademas de presets 32GB-VRAM-FULL, 24GB-VRAM-FULL, 32GB-VRAM-Q8E, 24GB-VRAM-Q8E, 16GB-VRAM-Q8E, 12GB-VRAM-Q8E y tablas ple-Q8_0 / ple-IQ4_NL |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en BF16 y Q8_0; sidecars MTP en BF16, Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B. La nomenclatura "35B-A3B" es coherente con un transformer de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones activos por token, aunque los tensores reales en safetensors suman 20.480 millones de parámetros, lo que introduce una discrepancia que no puede resolverse con los datos proporcionados. El pipeline image-text-to-text y la presencia de proyectores mmproj confirman capacidades multimodales de visión.

En cuanto al proceso de cuantización, Xylolabs indica que los pesos se generaron mediante Full-Hessian Block-OBS combinado con GPTQ intra-bloque aplicado sobre expertos enrutados, proyecciones densas y cabeza de salida, manteniendo tensores de control en precisión completa (norms, router, conv1d). La evaluación se realizó a GPU completa (-ngl 99) contra la referencia BF16 exacta en WikiText-2, chat retenido y fragmentos retenidos de coreano y código. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (soporte de plantilla Jinja con `--jinja`).
- Procesamiento de imágenes como entrada (image-text-to-text) mediante proyectores mmproj en BF16 o Q8_0.
- Decodificación especulativa nativa mediante pesos MTP (Multi-Token Prediction) en llama-server con `--spec-type draft-mtp`.
- Soporte multilingüe parcial: la evaluación incluye fragmentos en coreano e inglés, aunque no se publica la lista completa de idiomas.
- Capacidades de código: la evaluación de precisión incluye fragmentos de código retenidos.
- Gestión flexible de memoria mediante tablas de engranas (engram) intercambiables y presets de reparto VRAM/RAM.
- No se confirma soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: el preset 24GB-VRAM-FULL (21,42 GB) permite ejecutar el modelo completo con cero offload a RAM, adecuado para asistentes conversacionales locales con requisitos de privacidad.
- Servicio de chat multimodal en servidor con GPU de 32 GB: el preset 32GB-VRAM-FULL (29,32 GB) más mmproj-BF16 permite atender consultas que combinan texto e imagen sin degradar la precisión del cuerpo del modelo.
- Inferencia de baja latencia con decodificación especulativa: el uso de sidecars MTP (Q8_0 o Q4_K_M) en llama-server reduce el coste por token generado en cargas de trabajo de generación larga, como resumen de documentos.
- Equipos con 12-16 GB de VRAM: los presets 12GB-VRAM-Q8E y 16GB-VRAM-Q8E mantienen el cuerpo del modelo en GPU y descargan la tabla de engranas a CPU, permitiendo ejecutar el modelo en GPU de consumo con un compromiso controlado de precisión.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, el modelo puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en pipelines de extracción de información.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados por Xylolabs permiten seleccionar el nivel de cuantización óptimo para un presupuesto de memoria concreto antes de desplegar en producción.
- Prototipado de agentes conversacionales con plantilla Jinja: la integración con llama.cpp y `--jinja` facilita la construcción de aplicaciones de chat con formato de mensajes estructurado.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K no disponibles).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 59,890 GB | 0,028744 | 93,21% | 0,013705 | 0,030294 | 94,05% | 7/7 |
| Q6_K | 51,751 GB | 0,031585 | 92,77% | 0,013721 | 0,032931 | 93,73% | 7/7 |
| Q5_K_M | 42,366 GB | 0,034533 | 92,40% | 0,018050 | 0,039316 | 93,39% | 7/7 |
| Q4_K_M | 35,174 GB | 0,045978 | 91,76% | 0,024647 | 0,058253 | 91,85% | 7/7 |
| Q4_K_S | 33,997 GB | 0,051783 | 90,89% | 0,025724 | 0,063460 | 91,49% | 7/7 |
| IQ4_NL | 32,961 GB | 0,053540 | 90,66% | 0,027098 | 0,066892 | 91,07% | 7/7 |
| IQ4_XS | 31,954 GB | 0,060692 | 90,12% | 0,032506 | 0,075309 | 91,17% | 7/7 |
| Q3_K_M | 30,851 GB | 0,068516 | 89,33% | 0,033526 | 0,082097 | 90,22% | 7/7 |

Los datos muestran una degradación progresiva y contenida de la fidelidad a medida que baja el número de bits por peso; por debajo de 4,5 bits por peso el autor advierte que son cuantizaciones para entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada: desde 12 GB (preset 12GB-VRAM-Q8E, 32,10 GB con engranas en CPU) hasta 32 GB (preset 32GB-VRAM-FULL, 29,32 GB con cero offload). Las cuantizaciones estándar requieren entre 21,27 GB (IQ1_S) y 59,89 GB (Q8_0).
- GPU recomendadas: A100 o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para el preset 24GB-VRAM-FULL o Q4_K_M con offload parcial; GPUs de 12-16 GB para los presets Q8E correspondientes.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con el preset 24GB-VRAM-FULL y en GPUs de 12-16 GB con los presets Q8E, a costa de descargar engranas a RAM.
- Opciones de despliegue: llama.cpp (build b12969 o superior, con soporte `--ple`), llama-cli, llama-server. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP con `--spec-draft-n-max 3` está soportada y orientada a mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras cuantizaciones ni con modelos de la competencia, y no se han publicado resultados de benchmarks de tareas que permitan situar el modelo frente a alternativas de su categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (Xylolabs) | 20.480 M (safetensors) | no disponible | apache-2.0 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El nombre comercial "35B-A3B" no coincide con los 20.480 millones de parámetros reales en safetensors; conviene verificar la arquitectura y el tamaño efectivo antes de dimensionar el hardware.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M e inferiores) degradan la fidelidad de forma notable (KL en WikiText-2 de 0,0685 frente a 0,0287 en Q8_0) y el autor las recomienda solo para entornos con memoria limitada.
- No se publican datos de sesgos, alucinación ni evaluaciones de seguridad; el riesgo de alucinación debe asumirse como el de cualquier modelo generativo sin verificación factual.
- La lista de idiomas soportados no está disponible; la evaluación solo cubre coreano e inglés, por lo que el rendimiento en castellano no está validado.
- La longitud de contexto no se especifica, lo que impide planificar cargas de trabajo con documentos largos.
- Requiere llama.cpp build b12969 o superior con soporte `--ple`; versiones anteriores no podrán cargar las tablas de engranas externas.
- El repositorio ocupa 806,2 GB, por lo que la descarga selectiva del archivo de cuantización deseado es imprescindible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales.
- El número de likes (1) frente a las descargas (96.948) sugiere poca validación comunitaria de la calidad de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del toolkit de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
