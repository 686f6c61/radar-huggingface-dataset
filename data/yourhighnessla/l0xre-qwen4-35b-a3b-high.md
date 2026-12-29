# YourHighnessLA/L0xRE-Qwen4-35B-A3B-High

## Resumen

L0xRE-Qwen4-35B-A3B-High es una cuantizacion GGUF de alta gama del modelo Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario YourHighnessLA bajo el esquema de cuantizacion propietario STQ PAIR1-W18 (`escha_version = 2`), que aplica una asignacion ragged por experto de 1/8 bits por peso (bpw). El modelo base es Qwen4-35B-A3B, desarrollado por el equipo Qwen.

La ficha destaca por su enfoque en eficiencia de memoria: el trunk y la cabeza ocupan 15,1788 GiB en GPU con un promedio de 3,56 bpw en las puertas gate/up y 3,66 bpw en down, mientras que un shard Engram Q8_0 de 21,76 GB se mapea en memoria host y se comparte entre las variantes Low, Mid y High. Incluye ademas un modelo borrador especulativo DFlash2 en Q6_K (335 MB) y un proyector de vision multimodal en BF16 (902 MB).

Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse con contexto de hasta 1M tokens en aproximadamente 18,3 GiB de VRAM en una GPU de 24 GB, y en modo hibrido bajo 15,2 GiB en GPUs de 16 GB, gracias al offloading ragged slab de cuatro clases implementado en el runtime L0xRE-NEXT v0.3.1+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con QSA indexer, Engram host shard y proyector de vision; decodificacion especulativa DFlash2 |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 1M tokens (segun verificacion del autor en 24 GB all-GPU) |
| Tipos de cuantizacion | GGUF STQ PAIR1-W18 mixed-bitrate (1/8-bpw ragged per-expert); Q8_0 para Engram; Q6_K para draft; BF16 para vision projector |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (2 shards trunk+head y host-mapped) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos. La cuantizacion L0xRE introduce varias innovaciones tecnicas: un esquema STQ PAIR1-W18 con asignacion ragged por experto a 1/8 bpw (80 tensores MoE ragged sobre 1.495 tensores totales), un indexer QSA, un shard Engram Q8_0 mapeado en memoria host que se comparte entre las variantes Low/Mid/High, un modelo borrador especulativo DFlash2 en Q6_K para decodificacion especulativa y un proyector de vision multimodal en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La verificacion del autor reporta paridad de perplejidad en WikiText-2: 7,34348 en C++ frente a 7,35161 en PyTorch Stage-5 (diferencia absoluta de 0,00813, Top-1 del 56,75%), y una puerta anti-bucle con 36/36 ejecuciones limpias (0 bucles en 6 prompts x 2 regimenes x 3 semillas).

## Capacidades

- Generacion de texto conversacional (el tag `conversational` esta presente).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, si bien no se detallan en la model card.
- Vision multimodal: incluye proyector de vision BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`), lo que habilita entrada de imagenes.
- Decodificacion especulativa: soportada mediante el draft model DFlash2 en Q6_K.
- Contexto largo: hasta 1M tokens segun la verificacion del autor.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs compatibles con OpenAI.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentacion de referencia sin truncar.
- Analisis de documentos extensos: con 1M tokens de contexto y un peso en GPU de 15,18 GiB, es adecuado para resumir o consultar contratos, informes o bases de codigo completas en una GPU de 24 GB.
- Asistente de codigo en produccion: el formato GGUF y la compatibilidad con endpoints permiten desplegarlo tras una API compatible con OpenAI para autocompletado y revision de codigo.
- Procesamiento de imagenes con contexto textual: el proyector de vision BF16 habilita tareas de VQA, extraccion de informacion de capturas o documentos escaneados combinados con texto largo.
- Inferencia en GPUs de consumo de 16 GB: el perfil `qwen4-high-16gb` bajo 15,2 GiB de VRAM permite ejecutar el modelo en tarjetas como RTX 4060 Ti 16 GB o RTX 4070 Ti Super, con offloading ragged slab de cuatro clases.
- Servicio de chat de baja latencia con decodificacion especulativa: el draft model DFlash2 Q6_K acelera la generacion en escenarios de streaming conversacional.
- Evaluacion de cuantizaciones en investigacion: la paridad de perplejidad verificada (dPPL = 0,00813) y la puerta anti-bucle lo convierten en una referencia reproducible para estudiar el impacto de cuantizaciones mixed-bitrate en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de verificacion interna:

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (C++) | 7,34348 |
| WikiText-2 PPL (PyTorch Stage-5) | 7,35161 |
| Diferencia absoluta de PPL | 0,00813 |
| Top-1 | 56,75% |
| Puerta anti-bucle | 36/36 ejecuciones limpias (0 bucles) |
| VRAM all-GPU 24 GB con contexto 1M | ~18,3 GiB |
| VRAM perfil hibrido 16 GB | < 15,2 GiB |
| Peso GPU body+head | 15,1788 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: ~18,3 GiB en modo all-GPU con contexto de 1M tokens; menos de 15,2 GiB en el perfil hibrido `qwen4-high-16gb`.
- GPU recomendadas: GPU de 24 GB (RTX 4090, RTX 3090, A10G) para modo all-GPU con contexto completo; GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super) para modo hibrido con offloading ragged slab.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB y 24 GB con los perfiles indicados.
- Opciones de despliegue: runtime L0xRE-NEXT v0.3.1+ (recomendado v0.3.2+ para offloading ragged slab de cuatro clases en GPUs de 16 GB); formato GGUF compatible con el ecosistema llama.cpp/Ollama, si bien la model card solo menciona L0xRE-NEXT de forma explicita.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B-High | 35B totales / 3B activos (no verificado) | Hasta 1M tokens | other | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible en esta ficha |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible; es imprescindible revisar el archivo de licencia antes de usar en produccion.
- El recuento de parametros (35B totales / 3B activos) procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- La cuantizacion mixed-bitrate a ~3,56-3,66 bpw en el trunk puede degradar tareas sensibles (matematicas, codigo) respecto al modelo base en BF16; solo se ha verificado paridad de perplejidad en WikiText-2.
- Requiere el runtime L0xRE-NEXT v0.3.1+; el soporte en otros runtimes GGUF no esta confirmado.
- El shard Engram Q8_0 de 21,76 GB debe residir en memoria host, por lo que se necesita RAM del sistema suficiente ademas de la VRAM.
- Sin descargas ni likes en el momento de la consulta: el modelo no cuenta con validacion de la comunidad.
- No se han publicado resultados de benchmarks estandar, por lo que el rendimiento en tareas reales no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-High
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
