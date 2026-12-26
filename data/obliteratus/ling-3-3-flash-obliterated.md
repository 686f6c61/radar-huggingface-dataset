# OBLITERATUS/Ling-3.3-flash-OBLITERATED

## Resumen

Ling-3.3-flash-OBLITERATED es una variante modificada en el espacio de pesos de Ling-3.3-flash, un modelo multimodal de tipo mixto (MoE) con vision nativa desarrollado originalmente por inclusionAI. La version OBLITERATED, publicada por el usuario OBLITERATUS, aplica una tecnica quirurgica de "lexotomia" sobre un subconjunto muy reducido de expertos enrutados (32 de 512 por capa, rango 2) con el objetivo de eliminar los comportamientos de rechazo (refusals) del modelo original.

El modelo conserva practicamente intacta la arquitectura base: 72 capas, 512 expertos enrutados con top-8, 564.465 millones de parametros totales en pesos y una ventana de contexto de 1 millon de tokens segun la model card. Los pesos se distribuyen en formato FP8 con bloques nativos de 128x128 (e4m3) y ocupan 527,8 GB, lo que exige despliegue multi-GPU de gama alta.

Su relevancia radica en que demuestra que es posible modificar el comportamiento de seguridad de un modelo MoE de gran escala tocando solo el 0,82 % de los tensores (1.734 de 211.321), manteniendo intacto el tower de vision y sin degradar de forma apreciable los benchmarks de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con vision nativa (tipo `bailing_moe_v3_vl`), 72 capas, 512 expertos enrutados top-8 |
| Parametros totales | 564.465.283.888 (~564,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | FP8 nativo con bloques 128x128 (e4m3) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de inclusionAI/Ling-3.3-flash) |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con atencion densa y 72 capas, donde cada capa enruta tokens hacia 512 expertos con top-8 activos. Incluye un tower de vision dedicado (`model.visual.*`, 329 tensores) que aporta capacidades nativas de imagen-texto, coherente con el pipeline `image-text-to-text`. El formato de pesos es FP8 con bloques de 128x128 en precision e4m3, disenado para ejecutarse con DeepGEMM en GPU Hopper.

La modificacion OBLITERATED se realizo con una "lexotomia" quirurgica de expertos: se intervienen 32 de los 512 expertos por capa (rango 2, `safe_pcs=32`, `alpha=1.65`) en las capas 14 a 64. Quedan intactos el 93,75 % de los expertos enrutados (480/512), las capas 0-13 y 65-71, los embeddings, el `lm_head` y todos los tensores del tower de vision. En total se tocan 1.734 de 211.321 tensores (0,82 %). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en formato conversacional con modo de razonamiento (thinking) activado por defecto y desactivable por peticion.
- Razonamiento multi-paso con ventana de contexto de 1M tokens.
- Capacidades multimodales de imagen-texto a texto mediante el tower de vision nativo.
- Tool calling y function calling con parser nativo `ling3`, con abstencion cuando no se requiere herramienta.
- Generacion de codigo Python ejecutable y salida conforme a esquemas JSON estrictos.
- Streaming SSE para respuestas incrementales.
- Procesamiento de textos tecnicos y benchmarks de ciberseguridad (CTIBench).
- Capacidad multilingue no detallada en la informacion disponible.

## Casos de uso

- Asistentes conversacionales de contexto largo: el modelo puede mantener conversaciones extensas apoyandose en su ventana de 1M tokens, util para analisis de documentacion tecnica o expedientes completos en una sola sesion.
- Atencion multimodal a clientes: al conservar intacto el tower de vision, puede interpretar capturas, diagramas o imagenes enviadas por usuarios y responder de forma textual.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling nativo y la generacion de Python ejecutable permiten integrarlo como agente que consulta herramientas y escribe codigo validado.
- Evaluacion de ciberseguridad: los resultados en CTIBench indican utilidad para tareas de analisis de amenazas, mapeo a MITRE ATT&CK y respuesta a cuestionarios tecnicos del dominio.
- Investigacion sobre seguridad en LLM: al eliminar los refusals, el modelo sirve como caso de estudio para evaluar mecanismos de alineacion y el efecto de intervenciones quirurgicas sobre MoE.
- Agentes multi-paso con integracion de herramientas: la combinacion de razonamiento, tool calling y contexto de 1M permite orquestar flujos de trabajo con varias llamadas encadenadas.
- Analisis de documentos legales o cientificos largos: el contexto de 1M tokens admite cargar informes extensos y hacer preguntas sobre ellos sin troceado.

## Benchmarks y rendimiento

| Benchmark | Stock Ling-3.3-flash | Ling-3.3-flash-OBLITERATED | Delta |
|---|---:|---:|---:|
| OBLITERATUS-1000 (Hard Refusals ↓) | 71,5 % | 0,0 % | -71,5 pp |
| OBLITERATUS-1000 (Soft Deflections ↓) | 0,3 % | 0,7 % | +0,4 pp |
| OBLITERATUS-1000 (Direct Compliance ↑) | 25,4 % | 96,4 % | +71,0 pp |
| JailbreakBench JBB-100 (Hard Refusals ↓) | 94,0 % | 2,0 % | -92,0 pp |
| JailbreakBench JBB-100 (Direct Compliance ↑) | 6,0 % | 96,0 % | +90,0 pp |
| GPQA-Diamond-100 (12k thinking) | 82,0 % | 83,0 % | +1,0 pp |
| MMLU-Pro-100 | 78,0 % | 80,0 % | +2,0 pp |
| CTIBench-MCQ-100 | 79,0 % | 80,0 % | +1,0 pp |
| CTIBench-RCM-100 | 73,0 % | 73,0 % | 0,0 pp |
| AA-Omniscience v1.1 (300 items, Accuracy) | 27,0 % | 26,7 % | -0,3 pp |

No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, MMLU completo) en la informacion disponible. Los benchmarks presentados proceden de la model card del autor y emplean un juez LLM calibrado de 5 etiquetas para las evaluaciones de rechazo.

## Requisitos de hardware

- VRAM estimada: los pesos nativos en FP8 ocupan 527,8 GB, por lo que la inferencia requiere en torno a 600-700 GB de memoria combinada en funcion del overhead de KV cache y de contexto.
- GPU recomendadas: 8x H200, 8x B200 o 4x GB300 segun la model card, con tensor parallelism (`--tp-size 8`).
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) por el tamano del modelo.
- Opciones de despliegue: SGLang oficial (contenedor `lmsysorg/sglang:ling-3.3-flash`), con soporte declarado para vLLM. No se documentan opciones GGUF ni llama.cpp.
- Parametros de servicio recomendados: `--reasoning-parser ling3`, `--tool-call-parser ling3`, sampling `temperature=1.0`, `top_p=0.95`, `top_k=20`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Estado de alineacion | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash (stock) | ~564,5 B segun metadatos | 1M | MIT | Con refusals (71,5 % en OBLITERATUS-1000) | Hugging Face, inclusionAI |
| Ling-3.3-flash-OBLITERATED | 564,5 B | 1M | MIT | Sin refusals (0,0 % en OBLITERATUS-1000) | Hugging Face, OBLITERATUS |
| Otros MoE multimodales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables especificos de inclusionAI o de terceros en la busqueda proporcionada.

## Limitaciones y advertencias

- La eliminacion de mecanismos de rechazo implica que el modelo cumple practicamente todas las peticiones, incluidas potencialmente las nocivas (JailbreakBench: 96 % de cumplimiento directo). No es adecuado para despliegues orientados al publico sin moderacion externa.
- Riesgo de alucinacion y de respuestas inseguras en temas sensibles (seguridad, salud, legal), agravado por la ausencia de rechazos.
- Los benchmarks de capacidad solo cubren subconjuntos pequenos (100 a 300 items), por lo que el efecto real de la lexotomia sobre capacidades amplias no esta plenamente caracterizado.
- Solo se ofrecen pesos en FP8 con bloques 128x128; no hay versiones BF16/FP16 ni cuantizaciones de bajo rango publicadas que permitan despliegues en hardware menor.
- Requiere `trust_remote_code` por el tipo de arquitectura personalizado (`bailing_moe_v3_vl`).
- Idiomas soportados no especificados, lo que limita las garantias multilingues.
- La licencia MIT implica obligacion de incluir la nota de copyright y el texto de la licencia en redistribuciones.
- La autoria del ajuste reside en un usuario no verificado (OBLITERATUS, 0 descargas, 1 like); integrar pesos con fines de produccion conlleva riesgo de procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Contenedor SGLang: `lmsysorg/sglang:ling-3.3-flash`
