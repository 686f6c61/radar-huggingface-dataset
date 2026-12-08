# yan2026/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Con 57.000 millones de parametros totales y solo 3.000 millones activos por token, combina 40 capas de atencion lineal Gated DeltaNet con capas de atencion dispersa, e incorpora un cabezal de prediccion multi-token (MTP) que habilita decodificacion especulativa. Su ventana de contexto nativa alcanza 1.048.576 tokens, con un vocabulario de 248.320 entradas.

La version aqui descrita es una cuantizacion GGUF Q4_K_M publicada por el usuario yan2026, pensada para ejecutarse con llama.cpp. El interes practico reside en que, pese a sus 36 GB en disco, el esquema de reparto de expertos de llama.cpp permite servirlo en una unica GPU de 24 GB delegando parte de los pesos FFN de los expertos a RAM del sistema, manteniendo velocidades de generacion superiores a 60 tokens por segundo con contexto completo.

El modelo esta liberado bajo licencia Apache 2.0, lo que facilita su uso comercial, y soporta entrada de imagen y texto (pipeline image-text-to-text). Esta ficha se centra en la cuantizacion GGUF y en sus requisitos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 x Gated DeltaNet linear attention + 10 x Qwen Sparse Attention cada 4 capas), 256 expertos por capa con 8 activos, PLE trigram hash embeddings en capa 2, 1 capa MTP |
| Parametros totales | 56.376.690.560 (57B: 35B MoE + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (pesos principales), BF16 (proyector de vision), q5_0 (tabla n-gram `per_layer_token_embd`), KV cache q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors BF16 como origen de la conversion) |
| Vocabulario | 248.320 tokens |
| Tamano del repo | 37,0 GB |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion: 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de Qwen Sparse Attention insertadas cada cuatro capas. Solo estas 10 capas de atencion completa acumulan KV cache, lo que reduce drasticamente el coste de memoria en contextos largos. El modelo usa 256 expertos por capa con activacion de 8, y en la capa 2 incorpora embeddings hash de trigramas (PLE) con una tabla de 13,4 GB. Una capa MTP adicional permite decodificacion especulativa mediante el flag `--spec-type draft-mtp` de llama.cpp.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se genero con `convert_hf_to_gguf.py --outtype bf16` seguido de `llama-quantize Q4_K_M`; la tabla `per_layer_token_embd` cae automaticamente a q5_0 porque sus 128 filas no son divisibles por 256, requisito de q4_K.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Entrada multimodal imagen-texto mediante el proyector `mmproj` en BF16 (pipeline image-text-to-text).
- Razonamiento de multiples pasos y soporte de agentes, segun los tags del modelo.
- Decodificacion especulativa con cabezal MTP (mejora medida de +26 % en velocidad de generacion).
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se detalla en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M tokens nativos y solo 10 capas que acumulan KV cache, puede mantener conversaciones o analizar documentos extensos sin truncar, con coste de memoria contenido gracias al KV cache cuantizado q8_0.
- Analisis de imagenes en local: el proyector `mmproj` en BF16 permite pasar imagenes con `--mmproj` para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados.
- Despliegue en estacion de trabajo con una sola GPU de 24 GB: el esquema `-ncmoe 18` con `-fa on -ctk q8_0 -ctv q8_0` permite servir el modelo a 256K de contexto en una RX 7900 XTX a 63,5 t/s de generacion.
- Servicio coexistente con otros procesos: el modo `-ncmoe 40` con 16K de contexto ocupa solo ~4,5 GB de VRAM, adecuado para compartir GPU con otros servidores.
- Procesamiento por lotes de texto en ingles y chino: el modelo es adecuado para tareas de resumen, traduccion en y zh y clasificacion a gran escala en entornos con CPU y RAM abundantes.
- Prototipado de agentes con razonamiento multi-paso: el soporte de decodificacion especulativa MTP acelera bucles de generacion iterativos tipicos de agentes.
- Inferencia en CPU con mmap: la tabla n-gram permanece mapeada en disco con lecturas bajo demanda, lo que permite ejecutar el modelo en equipos con 96 GB de RAM y GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen mediciones de velocidad de la cuantizacion en hardware concreto:

| Configuracion | Contexto | Generacion | Prefill | VRAM |
|---|---|---|---|---|
| `-ncmoe 18` + fa/q8 KV + `--spec-type draft-mtp` | 256K | 63,5 t/s | 285 t/s | ~22,4 GB |
| `-ncmoe 18` + fa/q8 KV (sin especulacion) | 256K | 50,5 t/s | 269 t/s | ~19,9 GB |
| `-ncmoe 4` (sin fa) | 32K | ~75 t/s | ~530 t/s | ~22,3 GB |
| `-ncmoe 40` (coexistencia) | 16K | ~40 t/s | 47-120 t/s | ~4,5 GB |

Medido en RX 7900 XTX (24 GB) + Ryzen AI 9 HX 370 + 96 GB DDR5.

## Requisitos de hardware

- VRAM estimada: ~22,4 GB para 256K de contexto con especulacion MTP; ~19,9 GB sin especulacion; ~4,5 GB en modo coexistencia con 16K.
- GPU recomendadas: RX 7900 XTX (probada), tarjetas con 24 GB o mas (RTX 4090, A100, H100). Con GPUs de menor VRAM se puede aumentar `-ncmoe` para delegar mas expertos a RAM.
- Cabe en GPU de consumo de 24 GB gracias al reparto de expertos MoE; en GPUs de 16 GB requeriria mayor descarga a CPU y menor velocidad.
- RAM del sistema: 96 GB DDR5 en la configuracion probada; la tabla n-gram de 13,4 GB se mmap-ea en disco.
- Opciones de despliegue: llama.cpp (`llama-server`), con script `run-qwen4.sh` incluido (modos fast, big-context, coexist). No se mencionan vLLM, TGI u Ollama.
- Reglas de ajuste: cada capa movida a CPU libera ~0,48 GB de VRAM y cuesta ~1-2 t/s; duplicar contexto cuesta solo ~5-8 t/s; a partir de 128K, `-fa on` con KV q8_0 es mas rapido que f16 sin FA.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables, por lo que no es posible establecer una comparativa fiable.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y podria ser deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- No se detallan sesgos conocidos ni evaluaciones de seguridad.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo BF16 original; la tabla n-gram cae a q5_0 por restricciones de formato.
- La decodificacion especulativa MTP solo funciona con los pesos MTP del 2026-12-07 o posteriores; versiones anteriores no se benefician y `ngram-simple` resulto mas lento en las pruebas.
- El esquema de 24 GB depende de mmap de la tabla n-gram en disco; un almacenamiento lento puede degradar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros, no oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yan2026/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
