# vcruz305/Zero-Cool-Mini-SAGE-REXL3-4.24bpw

## Resumen

Zero-Cool-Mini SAGE REXL3 4.24bpw es una cuantizacion EXL3 del modelo `Blackfrost-Research/Zero-Cool-Mini`, un especialista de seguridad, programacion e ingenieria de ML orientado a operaciones de red-team autorizadas. El pack lo publica el usuario `vcruz305` en colaboracion con Blackfrost AI / Blackfrost Research, y emplea SAGE, un metodo de cuantizacion de precision mixta para EXL3 cuyo detalle no se ha publicado. El resultado es un checkpoint de 4,24 bits por peso que ocupa 14,00 GiB en dispositivo, sobre una arquitectura `Inkling2LoopForConditionalGeneration` de 24 capas con bucle de 48 pasadas, mezcla de expertos, torre de vision ViT y cabecera de decodificacion especulativa MTP.

El modelo base declara 26,4B parametros totales con 3,4B activos (5,4B efectivos a lo largo de las 3 pasadas del bucle), aunque el recuento real de tensores en safetensors del pack cuantizado es de 7.397.612.928 parametros. Dispone de una ventana de contexto nativa de 262.144 tokens, ampliable hasta 1M con cache KV en Q4 sobre GPUs de 32 GB o mas. Es multimodal nativo texto-imagen y esta pensado para cargas de trabajo de ciberseguridad defensiva, generacion de codigo, MLOps y uso de herramientas.

La relevancia de esta ficha radica en que demuestra un caso de cuantizacion agresiva (4,24 bpw) con degradacion medida muy baja frente al checkpoint fuente: 99,00% de acuerdo top-1 y KLD media de 0,0029. Ademas incluye un sidecar especulativo (`mtp.safetensors`) que permite decodificacion especulativa integrada, lo que resulta poco habitual en packs cuantizados de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (24 capas, 48 pasadas en bucle, MoE, ViT multimodal, cabecera MTP de draft especulativo) |
| Parametros totales | 26,4B (modelo base declarado); 7.397.612.928 en tensores safetensors del pack cuantizado |
| Parametros activos | 3,4B (5,4B efectivos a lo largo de 3 pasadas del bucle) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con cache KV Q4 en 32 GB o mas |
| Tipos de cuantizacion | EXL3 / REXL3, 4,24 bits por peso, con valores `K` por tensor (SAGE, metodo no publicado) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | other (licencia personalizada; consultar terminos del modelo base) |
| Formato de pesos | safetensors (EXL3), 2 shards de tronco + `mtp.safetensors`; 15.037.020.936 bytes en disco |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos y bucle de capas: 24 capas fisicas que se recorren hasta 48 pasadas, de modo que cada token atraviesa el tronco varias veces. La variante `inkling2_loop` combina esto con una torre de vision (ViT) para entrada imagen-texto y una cabecera MTP (multi-token prediction) que actua como sidecar de decodificacion especulativa. El pack cuantizado conserva la arquitectura, tokenizer, plantilla de chat y definiciones originales; solo cambia la precision numerica de los tensores.

Sobre el entrenamiento del checkpoint fuente, la model card reproducida no aporta en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card original menciona que se trata de un especialista afinado para seguridad, codigo e ingenieria de ML, pero los detalles de preentrenamiento y ajuste no estan incluidos en el extracto proporcionado. La innovacion tecnica destacable del pack es la cuantizacion SAGE (precision mixta EXL3 con valores `K` autodescriptivos por tensor) y la integracion del sidecar de decodificacion especulativa MTP / DFlash2.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (262K nativos, 1M con cache Q4).
- Generacion y analisis de codigo, orientado a tareas de programacion y MLOps.
- Capacidades multimodales texto-imagen mediante torre ViT (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling (tag `tool-use`).
- Orientacion a agentes y razonamiento multi-paso (tag `agent` implicito en el uso de herramientas).
- Especializacion en seguridad y red-team autorizado (tags `security`, `red-team`).
- Capacidades multilingues declaradas ademas del ingles.
- Decodificacion especulativa integrada mediante sidecar MTP para acelerar la generacion.
- Modo de razonamiento con etiquetas think segun la nomenclatura habitual de la familia Inkling (no confirmado explicitamente en el extracto).

## Casos de uso

- Analisis de codigo y revision de seguridad: el modelo puede revisar repositorios y detectar patrones de vulnerabilidad gracias a su especializacion en seguridad y su ventana de contexto de 262K tokens, que permite cargar modulos completos sin truncar.
- Red-team autorizado: soporta tareas de reconocimiento, generacion de payloads de prueba y documentacion de hallazgos en entornos con autorizacion explicita, aprovechando el ajuste especifico del checkpoint fuente.
- Asistente de ingenieria de ML: ayuda a disenar pipelines, depurar entrenamientos y redactar configuraciones de despliegue, con soporte de tool calling para invocar scripts y APIs.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD mediante function calling para autocompletar, refactorizar o generar tests, con la ventaja de que el pack de 14 GiB cabe en una RTX 4090.
- Agentes autonomos multi-paso: la decodificacion especulativa MTP y el contexto largo permiten bucles de agente con muchas iteraciones y memoria de conversacion extensa.
- Analisis de imagenes tecnicas: al ser multimodal, puede interpretar diagramas de arquitectura, capturas de paneles o esquemas de red junto a texto, util en documentacion de seguridad.
- Despliegue en estaciones de trabajo con DGX Spark: el pack esta optimizado para 24 GB y DGX Spark, lo que facilita entornos de desarrollo local sin GPU de datacenter.

## Benchmarks y rendimiento

La model card del pack cuantizado solo reporta metricas de fidelidad frente al checkpoint fuente. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card original menciona un harness de benchmarks propio pero no incluye cifras en el extracto.

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 (greedy) | 99,00% |
| KLD media (float64, vocabulario completo) | 0,0029 |

## Requisitos de hardware

- VRAM para pesos: 14,00 GiB en dispositivo (15.032.307.976 bytes), independientemente de la GPU.
- Cache KV Q4 paginada: 8.704 B/token para las 8 pasadas de atencion completa; 9.792 B/token con la capa de draft especulativo; mas ~0,17 GiB de estado fijo (sliding-window/convolucion) y ~1,5 GiB de scratch de runtime.
- GPU de 24 GB (RTX 4090, RTX 3090): contexto maximo estimado de ~760K con draft y ~860K sin draft; no cabe el millon completo (~24,2-25,2 GiB necesarios).
- GPU de 32 GB (RTX 5090): contexto completo de 1M, hasta ~1,59M-1,79M; VRAM total ~24,2 GiB sin draft y ~25,2 GiB con draft en Q4.
- GPU de 48 GB o mas o 1x DGX Spark: contexto completo en Q4, Q8 o BF16 KV; ~31,8-33,8 GiB en Q8.
- Opciones de despliegue: ExLlamaV3 (fork del recipe) con TabbyAPI; el repositorio indica que se actualizara a un motor propietario ("stealth engine") en las proximas semanas. No se mencionan vLLM, llama.cpp ni Ollama para este pack.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa via MTP / DFlash2 deberia reducir latencia por token, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Se ofrece una comparacion estructural limitada con el checkpoint fuente.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Cool-Mini SAGE REXL3 4.24bpw (este pack) | 26,4B totales / 3,4B activos | 262K nativo, 1M con Q4 | EXL3 4,24 bpw | other | Hugging Face, 3 descargas |
| Blackfrost-Research/Zero-Cool-Mini (fuente) | 26,4B totales / 3,4B activos | 262K nativo | BF16 (presumiblemente) | other | Hugging Face |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado, lo que dificulta la reproducibilidad y la auditoria independiente de la degradacion introducida.
- La licencia es "other" y no se detallan en el extracto las restricciones para uso comercial; es necesario revisar los terminos del modelo base antes de desplegar en produccion.
- El pack esta pensado para el ecosistema ExLlamaV3 con un fork especifico; la compatibilidad con vLLM, llama.cpp u otros motores no esta garantizada.
- El motor de inferencia definitivo ("stealth engine") aun no esta publicado; el recipe actual depende de un fork mantenido por el autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un modelo especializado en seguridad donde una salida incorrecta puede tener consecuencias operativas.
- Sesgos conocidos: no documentados en la informacion disponible; al estar orientado a ingles y multilingue sin detalle, el rendimiento en castellano no esta verificado.
- El contexto de 1M requiere cache KV en Q4 y GPUs de 32 GB o mas; en 24 GB hay que limitar el contexto o renunciar al draft especulativo.
- El numero de descargas (3) y likes (0) indica adopcion muy temprana y escasa validacion por parte de la comunidad.
- El recuento de parametros del safetensors (7,4B) difiere del declarado para el modelo base (26,4B); conviene verificar la integridad del pack antes de usarlo en produccion.
- Uso etico: el modelo esta orientado a red-team autorizado; su uso para actividades no autorizadas queda fuera del proposito declarado y puede infringir la licencia y la legislacion aplicable.

## Enlaces

- Pack cuantizado en Hugging Face: https://huggingface.co/vcruz305/Zero-Cool-Mini-SAGE-REXL3-4.24bpw
- Modelo base: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo intermedio: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo original de la familia: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Recipe de ejecucion (ExLlamaV3 fork + TabbyAPI): https://github.com/vcruz305/Inkling-2-Mini-SAGE-EXL3-recipe
