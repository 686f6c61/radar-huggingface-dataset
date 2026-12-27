# Xylolabs/Muse-Glimmer-1.5-30B-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Basalt es un empaquetado cuantizado en NVFP4 de Muse-Glimmer-1.5-30B, un modelo multimodal (texto e imagen) de tipo image-text-to-text publicado por Xylolabs a partir de los pesos base de meta-models/Muse-Glimmer-1.5-30B. El modelo original, de Meta Superintelligence Labs, es un transformer causal denso de aproximadamente 29,6B de parametros con un codificador de percepcion ViT-G/14 de unos 1,8B, disenado para flujos agenticos y de programacion con despliegue local eficiente.

La relevancia de esta variante concreta radica en la cuantizacion: reduce el peso del repositorio a 19,31 GB (alrededor de 4,5 bits por peso) con un formato propietario Basalt optimizado para GPUs NVIDIA Blackwell, manteniendo una divergencia KL media de 0,0239 frente a BF16 y un 94,4% de acuerdo top-1 en decodificacion W4A16. El modelo soporta contextos de mas de 1M de tokens, entradas de texto, imagen y video, y se distribuye bajo licencia Apache 2.0 con una politica de uso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT) |
| Parametros totales | ~29,6B (incluye codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 en decodificacion, W4A4 en prefill); cuantizacion de KV a int8 en la configuracion de ejemplo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso adicional en USAGE_POLICY.md) |
| Formato de pesos | Basalt (.basalt); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con dimension oculta de 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens en las capas locales, atencion con compuerta (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimension de cabeza de 128. La FFN es SwiGLU con dimension intermedia de 19.968. La codificacion posicional es RoPE con theta 500.000 aplicada solo en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536, con patch de 14 y un maximo de 4096 tokens visuales por imagen. El vocabulario es de 202.048 entradas (200.000 tokens BPE mas 2.048 especiales).

El entrenamiento del modelo base emplea datos multimodales de fuentes publicas y de terceros, con fecha de corte de conocimiento 2026-02-28. La variante Basalt se obtiene mediante destilacion consciente de cuantizacion (QAD) segun la documentacion del autor, junto con una esquema de decodificacion especulativa integrada (borrador DFlash 2, desactivable con `--spec 0`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en tareas de codigo y agenticas.
- Entrada multimodal: texto, imagen y video; salida solo de texto.
- Hasta 4096 tokens visuales por imagen mediante el codificador ViT.
- Contexto de mas de 1M de tokens para flujos de programacion y agentes de larga duracion.
- Uso de herramientas y llamadas a funciones, con trazas de razonamiento y secuencias de tool-call mas concisas que en la version 1.0.
- Razonamiento en varios pasos y flujos agenticos complejos.
- Decodificacion especulativa integrada (DFlash 2) para acelerar la inferencia.
- Capacidades multilingues: no disponible (no se detallan los idiomas soportados).

## Casos de uso

- Asistencia a la programacion en local: el modelo puede autocompletar y refactorizar codigo con un contexto de 1M+ tokens, lo que permite cargar repositorios completos y mantener el hilo entre archivos; es adecuado para estaciones de trabajo con GPU Blackwell de 24 GB o mas.
- Agentes de codigo autonomos: soporta tool calling y razonamiento multi-paso, de modo que puede encadenar lecturas de ficheros, ejecuciones de tests y ediciones en un bucle de agente dentro de pipelines de CI/CD.
- Analisis de documentacion tecnica con imagenes: al aceptar texto e imagen, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas junto con documentacion escrita.
- Revision de video e imagen en produccion: la entrada de video y hasta 4096 tokens visuales por imagen permite tareas de inspeccion visual o resumen de contenido audiovisual con salida en texto.
- Chat de atencion al cliente con contexto largo: su ventana de 1M+ tokens admite conversaciones multi-turno extensas e historiales largos sin truncado agresivo.
- Despliegue en estaciones de trabajo con memoria limitada: la cuantizacion NVFP4 de 19,31 GB permite ejecutar un modelo de 30B en GPUs consumer Blackwell de 24 GB, algo inviable con los pesos BF16 del modelo base.
- Razonamiento con trazas concisas: la reduccion de tokens de razonamiento y de llamadas a herramientas disminuye el coste computacional en flujos donde la latencia importa.

## Benchmarks y rendimiento

Los datos disponibles corresponden a metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo top-1), no a benchmarks de tareas estandar como MMLU o HumanEval:

| Cuantizacion | Modo | Tamano | Wiki KL | Chat KL | Held KL | Media KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 (decode) | 19,31 GB | 0,0260 | 0,0119 | 0,0337 | 0,0239 | 94,4% |
| jesdga/Muse-Glimmer-1.5-Basalt | W4A16 (decode) | 19,31 GB | 0,0373 | 0,0188 | 0,0428 | 0,0330 | 93,3% |
| Xylolabs NVFP4 | W4A4 (prompt) | 19,31 GB | 0,0525 | 0,0245 | 0,0590 | 0,0453 | 92,1% |
| jesdga/Muse-Glimmer-1.5-Basalt | W4A4 (prompt) | 19,31 GB | 0,0583 | 0,0291 | 0,0663 | 0,0512 | 91,6% |

El autor indica que por debajo de 4,5 bpw el paquete esta pensado para entornos con memoria limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; el autor remite a un fichero BENCHMARKS.md con resultados en RTX 5090 que no se incluye en el material disponible.

## Requisitos de hardware

- VRAM estimada: 19,31 GB de pesos en NVFP4; con KV cache en int8 y vision dinamica, se recomienda un minimo de 24 GB de VRAM segun la guia de inicio rapido del autor.
- GPU recomendadas: NVIDIA Blackwell de 24 GB o mas (la documentacion cita resultados en RTX 5090). No se indican requisitos para A100, H100 ni generaciones anteriores.
- GPU consumer: si cabe en GPUs Blackwell de 24 GB (por ejemplo, RTX 5090); no es compatible con GPUs no Blackwell segun los tags del repositorio (nvfp4, cuda).
- Despliegue: motor Basalt v0.11.0 (`basalt serve`), con opciones `--kv int8`, `--vision dynamic` y `--spec 0` para desactivar el borrador DFlash 2. La integracion en motores upstream como vLLM, llama.cpp, Ollama o TGI no esta disponible segun la informacion proporcionada.
- Latencia y throughput: no disponible; el autor menciona una guia de resultados en RTX 5090 no incluida en el material disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs Muse-Glimmer-1.5-30B-Basalt (NVFP4) | ~29,6B (incluye ViT de ~1,8B) | 1M+ | Apache 2.0 | Hugging Face, formato Basalt, 19,31 GB |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Apache 2.0 | Hugging Face, pesos BF16 completos |
| jesdga/Muse-Glimmer-1.5-Basalt | ~29,6B | 1M+ | No disponible | Hugging Face, 19,31 GB; KL media 0,0330 en W4A16 |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | Version anterior de la arquitectura |

No se dispone de datos de otros modelos de 30B multimodales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad frente a BF16: 0,0239 de KL media y 94,4% de acuerdo top-1 en W4A16, con degradacion mayor en W4A4 (0,0453 de KL media). Para tareas sensibles a precision conviene validar el impacto.
- El paquete esta orientado a GPUs NVIDIA Blackwell; no hay soporte documentado para otras GPU ni para motores de inferencia upstream habituales.
- El autor describe el formato como "below 4.5 bpw" y destinado a entornos con memoria limitada, por lo que no es un reemplazo directo de los pesos BF16 en escenarios de maxima calidad.
- Salida solo de texto: aunque acepta imagen y video como entrada, no genera contenido visual.
- Los idiomas soportados no estan documentados; el rendimiento multilingue no se puede evaluar con la informacion disponible.
- Fecha de corte de conocimiento 2026-02-28: el modelo no conoce hechos posteriores.
- La licencia Apache 2.0 se acompania de una politica de uso adicional (USAGE_POLICY.md) que debe revisarse antes de un despliegue comercial.
- No hay datos publicados en el material disponible sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El codificador de vision esta limitado a 4096 tokens visuales por imagen, lo que acota el detalle efectivo en imagenes de alta resolucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Repositorio Basalt: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del codificador de percepcion (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper adicional (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Articulo de NVIDIA sobre quantization-aware distillation: https://developer.nvidia.com/blog/how-quantization-aware-traini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Benchmarks del paquete: BENCHMARKS.md (referenciado en la model card, no incluido en el material disponible)
