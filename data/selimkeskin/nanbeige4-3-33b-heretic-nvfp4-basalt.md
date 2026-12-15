# SelimKeskin/Nanbeige4.3-33B-Heretic-NVFP4-Basalt

## Resumen
Nanbeige4.3-33B-Heretic-NVFP4-Basalt es un empaquetado (pack) de inferencia del modelo Nanbeige4.3-33B, un transformer denso de 33 mil millones de parametros con arquitectura LlamaForCausalLM y contexto nativo de 524.288 tokens. Lo publica SelimKeskin en formato propietario `PACK.basalt` para el motor de inferencia Basalt, partiendo de la version "Heretic" (una ablacion por representation engineering del checkpoint base de Nanbeige) ya cuantizada en NVFP4 por el autor sakamakismile.

El pack es relevante porque introduce soporte de arquitectura Llama en Basalt (hasta entonces limitado a diez arquitecturas) y demuestra la ejecucion de un modelo de 33B en cuantizacion NVFP4 sobre una unica GPU de consumo RTX 5090 de 32 GB, con una velocidad medida de 78 tokens/s en decodificacion y 19,4 GiB de carga en 7,4 segundos. No se re-cuantiza nada: los codigos FP4, sus escalas y el embedding se copian bit a bit, y solo la cabeza de salida se redondea una vez de BF16 a FP8 E4M3.

La propuesta es util para desarrolladores que quieran probar modelos de 33B en hardware Blackwell de gama alta sin recurrir a servidores multi-GPU, aunque con limitaciones importantes de contexto efectivo (unos 100K posiciones con KV int8 en 32 GB) y sin soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM denso (52 capas GQA, 56 cabezas query / 8 KV, 128 dimensiones, SwiGLU 22016, RoPE θ 1.2e8) |
| Parametros totales | 33B (aproximado segun nombre del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens nativos; ~100K posiciones efectivas con KV int8 en 32 GB |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas UE4M3 por 16 y FP32 por matriz); lm_head en FP8 E4M3; embeddings en BF16; normas en F32 |
| Idiomas soportados | ingles, chino, turco (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `PACK.basalt` (836 tensores, 7 secciones, 19,47 GiB); repo de 20,9 GB |
| Motor de inferencia | Basalt 0.7.3 (arquitectura `llama` anadida junto a este pack) |
| Plantilla de chat | ChatML con etiquetas think y tool calling XML/JSON |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de la familia Llama: 52 capas de atencion grouped-query (56 cabezas query, 8 cabezas key/value, 128 dimensiones por cabeza), FFN SwiGLU denso de 22016 unidades, RoPE completo en las 128 dimensiones con theta 1.2e8, vocabulario Metaspace de 166.912 entradas y contexto nativo de 524.288 tokens. No incluye q/k norm, attention gate, expertos enrutados, torre de vision ni capa MTP.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO. La variante Heretic es una ablacion (representation engineering sobre el flujo residual) que actua sobre la direccion de rechazo en las capas [12, 36) con rango ARA 50 y peso preservado 0,9; segun la model card del checkpoint original, la divergencia KL del primer token frente al modelo base es 0,006947 y la tasa de rechazo baja de 99/100 a 12/100, aunque el propio autor advierte que esas cifras no garantizan calidad general de razonamiento.

El pack de Basalt no re-cuantiza: los codigos FP4, sus escalas y el embedding se transfieren bit a bit; solo la cabeza de salida (`lm_head`) se redondea una vez de BF16 a FP8 E4M3. Las activaciones corren en W4A4 con escalado por token, y la escala global de entrada del checkpoint se ignora intencionadamente.

## Capacidades
- Generacion de texto en ingles, chino y turco.
- Modo de razonamiento con etiquetas think (bloque de thinking visible u oculto).
- Tool calling / function calling con gramatica XML y JSON.
- Razonamiento multi-paso y uso en agentes (soportado por la plantilla ChatML y el tool grammar).
- Conversacion multi-turno con contexto largo (hasta ~100K posiciones efectivas en 32 GB).
- Sin capacidades de vision, audio ni otros modales (modelo exclusivamente de texto).
- Sin decodificacion especulativa en este pack (no incluye drafter MTP/DFlash).

## Casos de uso
- Asistente de codigo en local sobre una RTX 5090: el modelo puede servir completions y chat con tool calling XML/JSON integrado en editores o pipelines, aprovechando los 78 tok/s de decodificacion medidos en cuantizacion NVFP4.
- Agente multi-paso en estaciones de trabajo Blackwell: la combinacion de plantilla ChatML, tool grammar y contexto efectivo de ~100K permite orquestar bucles de razonamiento y llamadas a herramientas sin salir de una unica GPU.
- Analisis de documentos largos en ingles o chino: con KV int8 y ~100K posiciones caben articulos, informes o ficheros de codigo extensos en una sola pasada, sin troceado.
- Atencion al cliente multilingue (ingles, chino, turco): el modelo mantiene conversaciones multi-turno con contexto amplio y puede invocar funciones de consulta a sistemas internos mediante tool calling.
- Prototipado de investigacion sobre ablacion y cuantizacion: el pack permite reproducir la variante Heretic en NVFP4 bit a bit y medir el impacto de la ablacion en tareas de rechazo frente al modelo base.
- Evaluacion de la arquitectura Llama en Basalt: util para desarrolladores que quieran validar el nuevo soporte `llama` del motor (kernels de cabeza 128, tokenizadores Metaspace y llama3, dialectos ChatML) antes de portar otros checkpoints Llama.
- Despliegue en entornos con requisitos de soberania de datos: al correr en una unica GPU de consumo con licencia Apache-2.0, encaja en escenarios donde no se puede enviar trafico a APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento del pack son los siguientes:

| Metrica | Valor | Entorno |
|---|---|---|
| Carga del pack | 19,4 GiB en 7,4 s (17,2 GiB VRAM + 2,2 GiB RAM page-locked) | RTX 5090 32 GB, CUDA 13.5, PCIe 5.0 x16 |
| Decodificacion | 78 tok/s (sin drafter) | RTX 5090, `--kv int8` |
| Prefill 16K | 9,0k tok/s | RTX 5090, cold, `--kv int8` |
| Prefill 64K | 4,3k tok/s | RTX 5090, cold, `--kv int8` |
| Smoke test | 6/6 (identidad, turco con thinking, ingles, chino, thinking off, tool call `get_weather`) | BF16 Heretic y NVFP4 |
| KV int8 | 107,2 KiB por posicion; 91.981 posiciones en 65.536 bancos | log del motor |
| Contexto 512K con KV residente en RAM | ~54,5 GB por token, ~1 tok/s | PCIe 5.0 x16 (~55 GB/s medido) |

Nota: la model card cita 72 tok/s en la tabla comunitaria upstream y 78 tok/s en la medicion local; ambas cifras aparecen en la documentacion proporcionada.

## Requisitos de hardware
- VRAM estimada: 17,2 GiB en VRAM para pesos y estado, mas 2,2 GiB de RAM page-locked para el embedding BF16 (total ~19,4 GiB cargados).
- GPU medida: una RTX 5090 de 32 GB (Blackwell) con CUDA 13.5 y PCIe 5.0 x16.
- Cabe en GPU de consumo: si, en RTX 5090 32 GB; no hay datos de otras consumer GPU.
- Contexto efectivo en 32 GB: ~100K posiciones con `--kv int8`; ~50K con `--kv fp16`.
- El contexto nativo de 524.288 requiere ~52 GiB solo en KV int8, fuera del alcance de una GPU de 32 GB; `--kv-resident N` permite arrancar pero degrada a ~1 tok/s.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.3 o superior (`basalt serve Nanbeige4.3-33B-Heretic-NVFP4.basalt --kv int8 --max-context 65536`). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI para este formato de pack.
- Latencia y throughput: 78 tok/s decode, 9,0k tok/s prefill a 16K y 4,3k tok/s prefill a 64K en RTX 5090.
- Cache KV: solo `fp16` o `int8`; `nvfp4` y `k8v5` se rechazan porque las cabezas Llama son de 128 dimensiones y esos caches requieren transformadas de 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Heretic-NVFP4-Basalt (este pack) | 33B denso | 524.288 nativos; ~100K efectivos en 32 GB | NVFP4 + FP8 lm_head | Apache-2.0 | Hugging Face, motor Basalt |
| Nanbeige4.3-33B (base) | 33B denso | 524.288 | BF16 y otras segun repo | Apache-2.0 | Hugging Face |
| sakamakismile/Nanbeige4.3-33B-Heretic-NVFP4 | 33B denso | 524.288 | NVFP4 | Apache-2.0 (heredada) | Hugging Face |
| Llama 3.1 8B Instruct | 8B denso | 131.072 | BF16, GGUF, AWQ, GPTQ | Llama 3.1 Community | Amplia (vLLM, llama.cpp, Ollama) |
| Qwen3 32B | 32B denso | 131.072 | BF16, GGUF, AWQ, GPTQ | Apache-2.0 | Amplia (vLLM, llama.cpp, Ollama) |

La comparativa con Llama 3.1 8B y Qwen3 32B es orientativa por tamano y familia; no hay benchmarks publicados en la informacion disponible para comparar rendimiento real. La principal diferencia de este pack frente a los checkpoints originales es el formato `PACK.basalt` y su dependencia del motor Basalt, que reduce la portabilidad pero habilita NVFP4 nativo en Blackwell.

## Limitaciones y advertencias
- La variante Heretic es una ablacion del modelo base: reduce la tasa de rechazo de 99/100 a 12/100, lo que puede aumentar respuestas no filtradas y requiere evaluacion adicional antes de uso en produccion.
- El autor de la ablacion advierte que las metricas de KL y tasa de rechazo no establecen calidad general de razonamiento.
- Riesgo de alucinacion: no hay datos especificos publicados; como cualquier LLM de 33B, conviene aplicar verificacion en dominios sensibles.
- Contexto efectivo limitado a ~100K posiciones en 32 GB con KV int8; el contexto nativo de 524.288 no es practico en una sola GPU de consumo.
- Solo texto: sin torre de vision ni soporte multimodal.
- Sin decodificacion especulativa en este pack (no hay drafter MTP/DFlash); `--spec` esta desactivado.
- Cache KV restringido a `fp16` o `int8`; `nvfp4` y `k8v5` no son compatibles con cabezas de 128 dimensiones.
- Dependencia exclusiva del motor Basalt 0.7.3 o superior; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache-2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales derivadas de la ablacion; conviene revisar el repo base.
- El modelo esta pensado para una unica GPU; no hay datos sobre despliegue multi-GPU o modo peer/split.
- Idiomas soportados limitados a ingles, chino y turco; el rendimiento en castellano no esta documentado.
- El pack tiene 34 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validacion comunitaria.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/SelimKeskin/Nanbeige4.3-33B-Heretic-NVFP4-Basalt
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Checkpoint Heretic NVFP4 de origen: https://huggingface.co/sakamakismile/Nanbeige4.3-33B-Heretic-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de soporte de arquitectura Llama en Basalt: https://github.com/jesdga95/basalt/pull/2452
- PR de vocabulario pack-aware: https://github.com/jesdga95/basalt/pull/2453
- Tabla de benchmarks comunitarios: https://github.com/jesdga95/basalt/pull/2478
