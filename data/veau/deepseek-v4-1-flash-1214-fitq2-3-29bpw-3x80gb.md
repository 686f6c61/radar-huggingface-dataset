# veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB

## Resumen
DeepSeek-V4.1-Flash-1214 es un modelo multimodal imagen-texto de tipo MoE desarrollado por DeepSeek, publicado como base en Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`). Esta ficha describe una version cuantizada y preempaquetada del mismo, obra del usuario `veau`, orientada a ejecutarse en tres GPU NVIDIA Ampere de 80 GB (por ejemplo, A100 80GB PCIe) mediante el runtime `r80` de `mattbelli/r80`. La variante recibe el nombre `FITQ2` (`3.29bpw` de objetivo; `3.24 bpw` en expertos rutados) y se prepara para servir el modelo completo con una ventana de contexto util de unos 685K tokens.

El pack es relevante porque permite ejecutar un modelo MoE multimodal de gran contexto en hardware Ampere con precisiones agresivas (tiles de 8 bits, sumas de 8 bits y expertos promediados en torno a 3.24 bits por peso), manteniendo capas densas, atencion y compartidas en FP8 verbatim. Incluye torre visual, un drafter especulativo de 5 capas (DSpark5) y una tabla de embeddings de palabras alojada en RAM del host (`word_table.1cw`) para liberar VRAM. La licencia declarada es MIT.

La model card no documenta el numero total de parametros ni la arquitectura interna detallada del modelo base; los datos tecnicos de esta ficha provienen casi en su totalidad de la propia model card del pack cuantizado y de la informacion del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con capas densas/atencion compartidas; no se detalla el tipo de atencion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 684.880 tokens utiles de KV (entorno a 685K) |
| Tipos de cuantizacion | FITQ 2.0: expertos rutados a ~3.24 bpw (objetivo 3.287 bpw), tiles de 8 bits, sumas de 8 bits o 16 bits; FP8 verbatim para capas densas, atencion y compartidas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.1cw` sharded TP=3 (`rank0.1cw`, `rank1.1cw`, `rank2.1cw`), `word_table.1cw`, `vision.safetensors`, `dsv41_dspark/`, config/tokenizer en JSON |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f4`) |
| Tamano del repo | 240,1 GB (mas 198 GB de tablas Engram a construir localmente) |
| Hardware objetivo | 3x NVIDIA Ampere 80 GB (`sm_80`) en TP=3 |
| Runtime | `mattbelli/r80` (build `sm_80`) |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal con torre de vision y soporte de conversacion multi-turno. El pack cuantizado aplica FITQ 2.0 sobre los expertos rutados, manteniendo las capas densas, las proyecciones de atencion y las capas compartidas en FP8 sin recuantizar. Segun la model card, el planificador fija un objetivo de 3,287 bpw y la verificacion (`fitq verify`) reporta 3,24 bpw efectivos en expertos rutados. Los pesos se distribuyen en tres rangos (TP=3) para GPU Ampere de 80 GB.

La model card menciona ademas dos tablas Engram de palabras (layers 1 y 14, 198 GB en total) que deben generarse localmente con `r80 engram` a partir de los pesos oficiales y enlazarse como `engram/` antes de servir. Se incluye una tabla de embeddings de palabras en RAM del host (`word_table.1cw`) para liberar 1,23 GiB por tarjeta y habilitar la ventana de 685K tokens. Tambien se incluye un drafter especulativo de 5 capas (`dsv41_dspark/`, DSpark5) para decodificacion especulativa. No hay informacion publicada en la model card sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`); OCR validado en la model card.
- Razonamiento paso a paso, con modo de pensamiento configurable (en benchmarks se reporta `thinking: high`).
- Generacion de codigo y resolucion de tareas de programacion (HumanEval y Aider Polyglot reportados).
- Recuperacion de informacion en contextos muy largos (prueba de aguja en 150K tokens con 3/3 hechos encontrados).
- Capacidades multilingues: no disponibles (no declaradas en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible como funcion formal, aunque el modelo se ha evaluado en Aider Polyglot.
- Vision nativa (torre `vision.safetensors`) con OCR exacto segun la model card.
- Decodificacion especulativa con drafter DSpark5 incluido.

## Casos de uso
- Analisis de documentos largos con imagen y texto: con una ventana util de 684.880 tokens, el modelo puede ingerir manuales, informes o expedientes completos y responder preguntas sobre ellos sin trocear el contexto.
- OCR y extraccion estructurada: la torre de vision y el OCR validado permiten extraer campos de formularios, facturas o capturas para alimentar pipelines de datos.
- Asistente de programacion en produccion: los resultados de HumanEval (156/164) y Aider Polyglot (25/34 en primer intento, 33/34 tras iteracion, 583/584 tests) lo hacen adecuado para refactorizacion y resolucion de issues en repos reales.
- Agente de codigo en bucle de CI: combinado con el drafter especulativo y la ventana larga, puede procesar el contexto de un repositorio pequeno-medio y proponer parches.
- Busqueda y razonamiento en corpus extensos: la prueba de aguja en 150K tokens avala su uso en RAG con ventanas muy grandes y varios documentos a la vez.
- Despliegue de inferencia multiusuario en A100 80GB: los datos de throughput (208/321/446 tok/s para 1/2/4 usuarios) permiten dimensionar servicios con concurrencia moderada por clúster de tres GPU.
- Evaluacion de tecnicas de cuantizacion agresiva: el pack sirve como referencia reproducible (KL 0,0158-0,0159 frente a top-1 del 97,54 %) para estudiar el impacto de 3,24 bpw en MoE.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas medianas (3x NVIDIA A100 80GB PCIe, runtime `r80`):

| Metrica | FITQ 1.0 (referencia) | Este pack FITQ 2.0 |
|---|---|---|
| API KL (40 textos, 13.888 posiciones) | 0,0198 (97,29 % top-1) | 0,0158 (sumas 8 bits) / 0,0159 (sumas 16 bits); 97,54 % top-1 |
| Decodificacion 1 usuario | 14,62 ms/rd | 208 tok/s (12,46 ms/rd) |
| Decodificacion 2 usuarios | 21,34 ms/rd | 321 tok/s (16,50 ms/rd) |
| Decodificacion 4 usuarios | 30,22 ms/rd | 446 tok/s (22,27 ms/rd) |
| Prefill (20K tokens) | ~4.450 tok/s | 5.249 tok/s |
| KV util | 676.240 tokens | 684.880 tokens |
| HumanEval | 159/164 | 156/164 |
| Aider Polyglot (`thinking: high`) | 22/34 -> 33/34 (169K tok) | 25/34 -> 33/34 (124K tok, 583/584 tests) |
| Aguja 150K / OCR vision | — | 3/3 hechos encontrados; OCR exacto |

No se publican resultados de MMLU, GSM8K ni comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM: 3 GPU de 80 GB (240 GB totales) para los pesos `.1cw` en TP=3; la model card indica un ahorro adicional de 1,23 GiB por tarjeta al colocar la tabla de embeddings en RAM del host.
- GPU recomendadas: NVIDIA A100 80GB PCIe (arquitectura `sm_80`). Cualquier Ampere 80 GB compatible con `sm_80` deberia funcionar con el runtime `r80`.
- No cabe en GPU de consumo: el pack requiere ~240 GB de pesos mas 198 GB de tablas Engram, muy por encima de tarjetas como RTX 4090 (24 GB).
- Almacenamiento: 240,1 GB para el repo mas espacio local para las tablas Engram (198 GB).
- Opciones de despliegue: `r80 serve --model ./ds41-1214-fitq2-1cw-tp3 --tp 3 --port 8014` (runtime propio de `mattbelli/r80`). No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI para este formato `.1cw`.
- Throughput reportado en 3x A100 80GB PCIe: 208/321/446 tok/s en decodificacion para 1/2/4 usuarios y 5.249 tok/s de prefill con 20K tokens.
- Latencia por token en decodificacion: 12,46/16,50/22,27 ms/rd para 1/2/4 usuarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (reportado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (DeepSeek-V4.1-Flash-1214 FITQ2, `veau`) | No disponible | ~685K tokens | HumanEval 156/164; Aider 33/34; 208-446 tok/s (3xA100) | MIT | Hugging Face, requiere construir tablas Engram |
| FITQ 1.0 (`veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw` como referencia) | No disponible | ~676K tokens | HumanEval 159/164; Aider 33/34; 14,62-30,22 ms/rd | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (pesos oficiales) | No disponible | no disponible | no disponible en la informacion | MIT (segun este pack) | Hugging Face (`deepseek-ai`) |
| Otros modelos comparables de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion no incluye datos de modelos de otros fabricantes para una comparativa directa.

## Limitaciones y advertencias
- Dependencia de pasos manuales: hay que generar las tablas Engram (198 GB) a partir de los pesos oficiales y enlazarlas en `engram/` antes de servir; sin ellas el modelo no arranca.
- Requiere el runtime `r80` compilado para `sm_80`; no hay instructiones para vLLM, llama.cpp u otros servidores.
- No hay datos publicados de sesgos, toxicidad ni evaluaciones de seguridad en la model card.
- Riesgo de alucinacion no cuantificado en la informacion; cualquier uso en produccion deberia acompanarse de validacion.
- La cuantizacion a ~3,24 bpw introduce degradaciones medibles: HumanEval baja de 159/164 a 156/164 respecto a FITQ 1.0.
- El benchmark Aider Polyglot se reporta con modo `thinking: high`: los resultados con razonamiento bajo o desactivado no se publican.
- No se declaran idiomas soportados; el soporte multilingue es desconocido.
- La licencia MIT se declara en este pack; no se ha verificado independientemente contra la model card oficial del modelo base en la informacion disponible.
- Los resultados de rendimiento se han medido exclusivamente en 3xA100 80GB PCIe; extrapolar a otras configuraciones (NVLink, H100) no esta respaldado por datos.
- Exige 240 GB de almacenamiento para el repo y otros 198 GB para las tablas Engram; el coste de despliegue es alto.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente sin validacion comunitaria.

## Enlaces
- Pack cuantizado en Hugging Face: https://huggingface.co/veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw-3x80GB
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia FITQ 2.0 sin empaquetado TP=3: https://huggingface.co/veau/DeepSeek-V4.1-Flash-1214-FITQ2-3.29bpw
- Runtime `r80`: https://github.com/mattbelli/r80

Nota: los resultados devueltos por la busqueda web tratan sobre recetas de cocina con la palabra "veau" en frances y no guardan relacion con el modelo; no se han incluido.
