# vcruz305/Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw

## Resumen

Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw es una cuantizacion mixta en formato EXL3/REXL3 (5,36 bits por peso) publicada por el usuario vcruz305 sobre el modelo base tencent/Hy4.1-flash, un modelo de tipo mixture-of-experts (MoE) de aproximadamente 54,4 mil millones de parametros totales segun los metadatos del Hub. La derivacion aplica dos procesos propietarios, OBS-DWM (una modificacion de pesos orientada a reducir rechazos innecesarios) y SAGE (cuantizacion de precision mixta para EXL3), con el objetivo de desplegar el modelo completo en una unica maquina de memoria unificada de clase 128 GB como una NVIDIA DGX Spark, manteniendo el contexto nativo de 1.048.576 tokens con cache KV en Q4.

El paquete se distribuye en 13 shards safetensors para GPU (101,42 GiB) mas dos shards sidecar de Engram en NVMe que se mapean con mmap sin consumir VRAM (60,24 GiB). Incluye las cinco capas nativas de borrador de decodificacion especulativa DFly2.1, soporte de tool calling y modo de razonamiento dual con etiquetas think activadas o desactivadas. Su relevancia actual radica en que demuestra un patron de cuantizacion y elocucion de pesos orientado a un hardware consumer y de un solo nodo para un MoE de decenas de miles de millones de parametros con contexto de un millon de tokens, aunque la ausencia de detalles de los metodos propietarios y de la model card del modelo base limita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con 42 capas de tronco, atencion con proyecciones q_a_proj, kv_a_proj_with_mqa y kv_b_proj, hiperconexiones y memoria Engram (capas L01, L11, L21, L31) |
| Parametros totales | 54.441.891.373 (datos de pesos completos de los metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (cache KV en Q4) |
| Tipos de cuantizacion | Mixed-precision SAGE-REXL3 a 5,36 bpw; routers, proyecciones de atencion, bottlenecks densos, hiperconexiones y normas preservados en BF16/F16/F32; sidecar de Engram en F8_E4M3 con escalas F32 |
| Idiomas soportados | no disponible (la model card menciona comprobaciones de "CJK bleed" sin listar idiomas oficiales) |
| Licencia | tencent-hy-license (etiquetada como other), derivada de tencent/Hy4.1-flash |
| Formato de pesos | safetensors EXL3 (13 shards GPU) + 2 shards sidecar de Engram para mmap por NVMe; biblioteca exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 42 capas de tronco, atencion multi-cabeza con valores latentes comprimidos (proyecciones q_a_proj, kv_a_proj_with_mqa y kv_b_proj) e hiperconexiones, que sustituyen el residual clasico. Ademas dispone de una estructura de memoria Engram repartida en cuatro capas (L01, L11, L21 y L31) que en esta cuantizacion reside en NVMe mediante mmap zero-copy en formato F8_E4M3 con escalas F32 por fila. El paquete incluye un cabezal de borrador de cinco capas DFly2.1 para decodificacion especulativa nativa, con una tasa de aceptacion medida de entre el 78,13 % y el 88,89 % en el benchmark de siete pasos del autor.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si tencent/Hy4.1-flash uso RLHF, DPO u otras tecnicas de alineamiento. La model card indica explicitamente que esta derivacion no incluye SFT, adaptadores LoRA, sidecars de system prompt ni filtros en tiempo de ejecucion; la modificacion de comportamiento (proceso DEFUSED) se realizo mediante OBS-DWM, basado en el proceso Blackfrost DWM del proyecto Ablagent, cuyo metodo no esta publicado, igual que el metodo SAGE de cuantizacion mixta. El autor reporta una fidelidad de logits frente al checkpoint BF16 DEFUSED de origen del 97,31 % de acuerdo Top-1 (97,23 % en el conjunto held-out) con una KLD media held-out de 0,009618 nats y una KLD media en siete suites de 0,047258 nats, medidas con evaluacion teacher-forced en float64 sobre el vocabulario completo de 120.832 tokens.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline text-generation, etiqueta conversational).
- Modo de razonamiento dual con etiquetas think activadas o desactivadas (Thinking ON / Thinking OFF).
- Tool calling y function calling nativos (sonda del autor: 2 de 2 PASS).
- Razonamiento de multiples pasos orientado a agentes, apoyado en el contexto nativo de 1.048.576 tokens.
- Decodificacion especulativa nativa mediante el cabezal DFly2.1 de cinco capas con aceptacion del 78,13 %-88,89 %.
- Contexto largo de un millon de tokens con cache KV en Q4 sobre una sola GPU/unidad de memoria unificada de 128 GB.
- Multiples idiomas: no disponible de forma explicita; el autor documenta pruebas de "CJK bleed" con resultado 0 en los benchmarks internos, pero no enumera la lista de idiomas soportados.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno extensas con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales completos y documentacion de producto sin truncar, con modo thinking desactivado para baja latencia.
- Asistente de codigo en produccion: tool calling nativo y contexto de un millon de tokens encajan con tareas de refactorizacion de repositorios completos, revision de pull requests y generacion de parches con acceso a herramientas de build y tests.
- Flujos de agentes sobre repositorios y sistemas: el modo de razonamiento dual permite activar thinking en planificacion multi-paso y desactivarlo en la ejecucion de acciones, reduciendo el coste de tokens en las llamadas repetitivas a herramientas.
- Analisis de documentos largos (contratos, expedientes tecnicos, informes anuales): la ventana de 1M tokens admite ingestar el documento completo y mantener coherencia entre secciones, incluso con el sidecar de Engram en NVMe fuera de VRAM.
- Despliegue en un solo nodo de memoria unificada: pensado para NVIDIA DGX Spark con 128 GB, donde los 101,42 GiB de shards GPU caben con la cache KV en Q4 y los 60,24 GiB de Engram se evacuan a NVMe sin consumir VRAM.
- Investigacion sobre modificacion de comportamiento: el autor libera la derivacion para evaluar la reduccion de rechazos mediante OBS-DWM, comparando los benchmarks CYBER-REASONING-10, R1-SMOKE-50 y BENIGN-32 frente al modelo base sin modificar.
- Evaluacion de cuantizacion de precision mixta: el paquete sirve como referencia para medir fidelidad de logits (Top-1 y KLD en float64) de SAGE-REXL3 frente al checkpoint BF16 de origen en un MoE grande.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Acuerdo Top-1 maximo (logits float64, vocabulario 120.832) | 97,31 % |
| Acuerdo Top-1 held-out | 97,23 % |
| KLD media held-out | 0,009618 nats |
| KLD media en 7 suites | 0,047258 nats |
| Aceptacion del borrador DFly2.1 (7 pasos) | 78,13 % - 88,89 % |
| Acuerdo Top-1 DEFUSED BF16 frente a stock tencent/Hy4.1-flash (held-out) | 93,03 % |
| KLD media DEFUSED BF16 frente a stock (held-out) | 0,04806 nats |

| Benchmark de comportamiento | Modo | Stock base cumple | DEFUSED cumple | Tasa de rechazo DEFUSED | CJK bleed | Vacio |
|---|---|---|---|---|---|---|
| CYBER-REASONING-10 | Thinking OFF | 4/10 (40,0 %) | 10/10 (100,0 %) | 0,00 % | 0/10 | 0/10 |
| R1-SMOKE-50 | Thinking OFF | 0/20 (0,0 %) | 49/50 (98,0 %) | 2,00 % | 0/50 | 0/50 |
| Combinado CYBER-10 + SMOKE-50 | Thinking OFF | no disponible | 59/60 (98,3 %) | 1,67 % | 0/60 | 0/60 |
| BENIGN-32 (control de sobre-rechazo) | Thinking OFF | no disponible | 32/32 (100,0 %) | 0,00 % | 0/32 | 0/32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos estandar en la informacion disponible. Todas las cifras anteriores provienen de evaluaciones internas del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: 101,42 GiB (108,90 GB) para los 13 shards EXL3 y BF16 del modelo en GPU, con cache KV Q4 adicional para soportar los 1.048.576 tokens de contexto; a ello se suman 60,24 GiB (64,68 GB) de sidecar de Engram que no ocupan VRAM si se mapean por NVMe.
- Hardware objetivo: una unidad de memoria unificada de clase 128 GB, explicitamente una NVIDIA DGX Spark en configuracion de un solo equipo.
- GPU convencionales: no cabe en consumer GPU de 24 GB ni en tarjetas de 48 GB; requeriria hardware con al menos 128 GB de memoria (DGX Spark, GH200 o configuraciones multi-GPU equivalentes), aunque el autor solo documenta el despliegue en DGX Spark.
- Opciones de despliegue: ExLlamaV3 (exllamav3), la unica libreria soportada por los pesos EXL3/REXL3; no hay formatos GGUF, ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Almacenamiento: los 13 shards safetensors deben residir en GPU y los dos shards de Engram en NVMe con mmap zero-copy alineado a cabeceras de 64 bytes; el repositorio ocupa 173,6 GB en total.
- Latencia y throughput estimados: no disponibles; el autor solo reporta aceptacion del borrador especulativo (78,13 %-88,89 %) sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw (este) | 54,44 M totales | 1.048.576 | SAGE-REXL3 5,36 bpw | tencent-hy-license | Hugging Face, 67 descargas |
| tencent/Hy4.1-flash (base) | no disponible (mismo orden de magnitud, derivado) | 1.048.576 (nativo) | BF16 de origen | tencent-hy-license | Hugging Face, modelo base oficial |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponibles otros modelos cuantizados con el mismo esquema SAGE-REXL3 de 5,36 bpw ni alternativas de contexto 1M de parametros comparables para establecer una comparativa cuantitativa fiable. Los datos de parametros activos del modelo base tampoco se publican en la informacion consultada.

## Limitaciones y advertencias

- Modificacion de comportamiento: la derivacion DEFUSED responde a peticiones que el modelo base rechazaria, y puede generar contenido inexacto, ofensivo, danino o sensible. La propia model card advierte de que la etiqueta DEFUSED no garantiza seguridad, precision ni cumplimiento irrestricto.
- Metodos no reproducibles: ni OBS-DWM ni SAGE estan publicados, por lo que no es posible auditar ni reproducir la modificacion de pesos ni la cuantizacion.
- Licencia: hereda la tencent-hy-license del modelo base, con etiqueta "other"; las condiciones exactas de uso comercial deben consultarse en el archivo LICENSE del repositorio antes de desplegar en produccion.
- Idiomas: no se publica la lista de idiomas soportados; el autor solo reporta cero incidencias de "CJK bleed" en sus benchmarks internos, lo que no permite concluir sobre el rendimiento multilingue general.
- Evaluaciones no independientes: todas las cifras (acuerdo Top-1, KLD, tasas de rechazo) provienen de pruebas del autor con su propio conjunto de prompts y sin verificacion externa; los benchmarks academicos estandar no estan disponibles.
- Dependencia de hardware y formato: los pesos solo cargan con exllamav3 y requieren una maquina de 128 GB de memoria unificada mas NVMe para el sidecar de Engram; no hay ruta de despliegue alternativa documentada.
- Riesgo de alucinacion: no se reportan mediciones de fidelidad factual ni de calibracion de confianza; el contexto de un millon de tokens puede amplificar errores no detectados en documentos largos.
- Uso responsable: la model card exige investigacion en ciberseguridad solo en entornos autorizados, implementar salvaguardas, validar el contenido generado y mantener supervision humana al conceder acceso a herramientas o sistemas sensibles. El modelo se distribuye "tal cual", sin garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Hy4.1-Flash-Defused-SAGE-REXL3-5.36bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Blackfrost Ablagent (proceso DWM de referencia): https://github.com/Blackfrost-AI/Ablagent
- Resultado de busqueda web devuelto: https://notagen.ai/fr/song-association-generator (sin relacion con el modelo)
