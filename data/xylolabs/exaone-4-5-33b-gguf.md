# Xylolabs/EXAONE-4.5-33B-GGUF

## Resumen

EXAONE-4.5-33B-GGUF es la version cuantizada en formato GGUF del modelo multimodal EXAONE 4.5 de 33.000 millones de parametros desarrollado por LG AI Research. Se trata del primer modelo de vision-lenguaje abierto de la compania surcoreana, que integra un codificador visual dedicado de 1.290 millones de parametros sobre la base del marco EXAONE 4.0. Esta cuantizacion concreta la publica Xylolabs con calibracion imatrix y un conjunto de archivos que cubren desde Q8_0 hasta Q3_K_M.

El modelo original combina un transformer causal de 31.700 millones de parametros con un encoder de vision, suma un total de 33.063.614.784 parametros y emplea una atencion hibrida con ventanas deslizantes de 4096 tokens alternadas con atencion global. La relevancia practica de esta version radica en que permite ejecutar un modelo de 33B con vision sobre hardware de consumo o estaciones de trabajo modestas mediante llama.cpp, manteniendo una fidelidad cuantificada documentada con metricas de divergencia KL frente a BF16.

La ficha cubre la cuantizacion GGUF de Xylolabs; las especificaciones de arquitectura provienen del modelo base EXAONE 4.5 de LG AI Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; atencion hibrida (3 ventanas deslizantes + 1 global), 64 capas principales + 1 capa MTP |
| Parametros totales | 33B (31,7B en modelo de lenguaje + 1,29B en encoder visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K con Q3_K_M en 24 GB; 64K con Q4_K_M en 32 GB y con Q8_0 en 48 GB+ |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_M (todas con imatrix) |
| Idiomas soportados | No disponible (la model card original destaca razonamiento contextual en coreano) |
| Licencia | EXAONE AI Model License Agreement 1.2 - NC (uso de investigacion y educativo) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales de configuracion: dimension oculta 5120, dimension intermedia 27392, 40 cabezas Q y 8 cabezas KV, dimension de cabeza 128, tamano de ventana deslizante 4096. Proyector de vision: `mmproj-EXAONE-4.5-33B-Q8_0.gguf` (1,38 GB).

## Arquitectura y entrenamiento

EXAONE 4.5 es un modelo causal de lenguaje mixto con encoder de vision que combina atencion global y atencion de ventana deslizante: 16 bloques repetidos de (3 capas de ventana deslizante + 1 capa global), ademas de una capa MTP (multi-token prediction). Emplea normalizacion reordenada (post-attention/MLP, antes de la conexion residual). Los pesos del lenguaje son de 31,7B y el encoder visual aporta 1,29B, sumando 33,06B en total segun los metadatos del Hub.

En cuanto a datos de entrenamiento, composicion del dataset, uso de RLHF/DPO o innovaciones adicionales como decodificacion especulativa, no se proporciona informacion en la model card de esta cuantizacion. La model card original de LG AI Research menciona que el modelo supera a modelos SOTA de tamano similar en comprension de documentos y razonamiento contextual en coreano, e incluye informes tecnicos y blog enlazados (ver seccion de enlaces).

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto).
- Comprension de documentos: la model card destaca rendimiento competitivo en comprension documental frente a modelos de tamano similar.
- Razonamiento contextual en coreano y capacidades multilingues heredadas de EXAONE 4.0.
- Conversacion multi-turno.
- Soporte de endpoints compatible con servidores de inferencia (etiqueta `endpoints_compatible`).
- Integracion con llama.cpp mediante `llama-mtmd-cli` para entrada de imagenes y texto.
- Tool calling / function calling y soporte de agentes: no disponible en la documentacion proporcionada.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion academica y educativa sobre modelos de vision-lenguaje: la licencia NC permite uso para investigacion y formacion; el GGUF facilita la ejecucion en laboratorios sin GPUs de datacenter.
- Analisis de documentos en coreano: la model card original cita rendimiento superior a modelos SOTA de tamano similar en razonamiento contextual en coreano, por lo que es adecuado para extraccion y comprension de documentos coreanos.
- Prototipado de asistentes visuales en local: con llama.cpp y el proyector mmproj, se puede desplegar un asistente de imagen-texto en un portatil con 32 GB de RAM o VRAM usando Q4_K_M (20 GB) y contexto de 64K.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas de divergencia KL frente a BF16 por cuantizacion, util para estudiar el compromiso precision-memoria en pipelines de cuantizacion imatrix.
- Procesamiento batch de imagenes en estacion de trabajo: con Q8_0 (35,14 GB) sobre GPU de 48 GB o superior se mantiene una fidelidad muy alta (98,97% top-1 frente a BF16), adecuada para tareas de anotacion o extraccion visual sin acceso a la nube.
- Integracion en flujos de agentes de codigo: la model card incluye instrucciones para que agentes de programacion lancen el modelo en llama.cpp, lo que facilita su uso en automatizacion de entornos de desarrollo (aunque tool calling no esta confirmado en la documentacion).

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion publicados por Xylolabs sobre NVIDIA DGX Spark (GB10) con llama.cpp b13270 (`-ngl 99`), medidos frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 35,14 GB | 0,00043 | 0,00388 | 0,00036 | 0,00156 | 98,97% |
| Q6_K | 28,09 GB | 0,00140 | 0,00528 | 0,00115 | 0,00261 | 98,42% |
| Q5_K_M | 24,84 GB | 0,00403 | 0,01052 | 0,00331 | 0,00595 | 97,19% |
| Q4_K_M | 20,05 GB | 0,01826 | 0,03105 | 0,01496 | 0,02142 | 94,19% |
| IQ4_NL | 19,59 GB | 0,02032 | 0,03236 | 0,01762 | 0,02344 | 94,24% |
| IQ4_XS | 18,19 GB | 0,02253 | 0,03531 | 0,01973 | 0,02585 | 94,02% |
| Q3_K_M | 16,08 GB | 0,05661 | 0,07363 | 0,05180 | 0,06068 | 90,22% |

No hay resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) publicados en la informacion proporcionada; la documentacion remite a BENCHMARKS.md y al informe tecnico del modelo base.

## Requisitos de hardware

- Q3_K_M (16,1 GB): cabe en 24 GB con contexto de 32K; apto para GPU de consumo de gama alta (RTX 4090 24 GB) y Mac con memoria unificada de 24 GB o mas.
- Q4_K_M (20,0 GB): requiere 32 GB con contexto de 64K; adecuado para RTX 5090, A6000 o Mac 32 GB+.
- Q8_0 (35,1 GB): necesita 48 GB o mas; GPU A6000 48 GB, A100 40/80 GB (con 40 GB puede ajustar), H100, o Mac Studio de 64 GB+.
- La tabla de memoria incluye KV cache, proyector visual y 1 GB de buffers.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`) y servidores compatibles con GGUF; despliegue en vLLM, TGI u Ollama no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles (las mediciones publicadas se refieren a fidelidad KL, no a velocidad).

## Comparativa con modelos similares

El modelo base EXAONE 4.5 compite con otros modelos de vision-lenguaje de ~30-35B como Qwen2.5-VL-32B o Gemma 3 27B. No obstante, los datos comparativos detallados de estos modelos no estan incluidos en la informacion proporcionada; la model card remite a un fichero BENCHMARKS.md con "full rival table" no disponible en el texto facilitado.

| Modelo | Parametros | Contexto | Formato disponible | Licencia |
|---|---|---|---|---|
| EXAONE-4.5-33B-GGUF (Xylolabs) | 33B | 32K/64K segun cuantizacion | GGUF cuantizado | EXAONE NC (no comercial) |
| EXAONE-4.5-33B (LG AI Research) | 33B | no disponible en informacion | Safetensors | EXAONE NC |
| Alternativas de ~30B VL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no comercial: EXAONE AI Model License Agreement 1.2 - NC restringe el uso a investigacion y educacion; no permite uso comercial sin acuerdo adicional.
- La nomenclatura derivada debe conservar el prefijo EXAONE.
- Riesgo de alucinacion inherente a modelos de lenguaje de 33B; no hay datos de mitigacion publicados en esta cuantizacion.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M) muestran una perdida de fidelidad notable: top-1 de 90,22% en Q3_K_M frente a 98,97% en Q8_0.
- La informacion sobre sesgos conocidos, idiomas soportados de forma oficial y limitaciones de contexto por idioma no esta disponible en la documentacion proporcionada.
- Al ser una cuantizacion GGUF, la fidelidad depende del backend de inferencia y de la version de llama.cpp; las mediciones publicadas usan llama.cpp b13270.
- El modelo base combina encoder visual e idioma; para tareas sin imagen el coste del proyector sigue presente si se carga el mmproj.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/EXAONE-4.5-33B-GGUF
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.5-33B
- Coleccion EXAONE 4.5: https://huggingface.co/collections/LGAI-EXAONE/exaone-45
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/exaone-4.5-33b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe tecnico (arXiv): http://arxiv.org/abs/2604.08644
- Blog de LG AI Research: https://www.lgresearch.ai/blog/view?seq=641
- GitHub EXAONE 4.5: https://github.com/LG-AI-EXAONE/EXAONE-4.5
- Licencia: LICENSE incluida en el repositorio
- Metricas de cuantizacion: BENCHMARKS.md y accuracy-by-size.csv en el repositorio
