# sepsy070716/Qwen3.6-35B-A3B-AMQ6.2-Pro-VLM-PD2.2

## Resumen

Qwen3.6-35B-A3B-AMQ6.2-Pro-VLM-PD2.2 es una cuantizacion comunitaria de tipo "amateur quality" (AMQ 6.2-Pro) del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario sepsy070716. El modelo base es un Mixture-of-Experts (MoE) de Qwen de 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, con torre de vision Qwen3-VL de 27 capas integrada, disenado para tareas image-text-to-text.

La aportacion de esta version es el esquema de cuantizacion AMQ 6.2-Pro: cuantizacion simetrica Lloyd-Max con transformada de Hadamard aleatorizada (RHT-256) de 3 a 4 bits efectivos, escalas FP16 con grupos de 128/256 y Ridge-GPTQ para corregir el error de cuantizacion. Todo ello se empaqueta para Apple Silicon mediante MLX y Metal, con kernels propios incluidos en el repositorio.

El resultado es un VLM completo que ocupa 18,3 GB en disco (4,169 bits por peso de media), cabe en un Mac de 32 GB de memoria unificada y conserva el 91,33% de coincidencia top-1 con la distribucion BF16 del modelo original. El repositorio incluye ademas un sistema de decodificacion especulativa dual (MTP + DFlash2, "AMQ-PD 2.2") que acelera la generacion en tareas de codigo, JSON y prefill largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision Qwen3-VL de 27 capas; Qwen3 MoE con atencion hibrida segun el tag `qwen3_5_moe` |
| Parametros totales | 35B nominales (desglose publicado en la model card: 32,212B en expertos MoE, 1,914B en densas SymLUT, 0,509B en embeddings, 0,447B en torre de vision, 0,026B en BF16) |
| Parametros activos | Aproximadamente 3B nominales por token (no detallado en la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card prueba prefill de 5.000 tokens |
| Tipos de cuantizacion | AMQ 6.2-Pro: Lloyd-Max simetrico RHT-256 de 3/4 bits, escalas FP16 `g=128/256`, Ridge-GPTQ; torre de vision en 8 bits `g64` Clipped-LSQ + BF16; media efectiva LLM 4,077 bpw, VLM completa 4,169 bpw |
| Idiomas soportados | No disponible en la model card; los benchmarks internos cubren prosa, matematicas, codigo y koreano |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `safetensors` en formato MLX; requiere los kernels Metal del directorio `runtime/` incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen: 35B de parametros totales con un subconjunto de expertos activado por token, complementado por ramas densas y una torre de vision de 27 capas con M-RoPE intercalado (interleaved M-RoPE) para el procesamiento multimodal. Los tags del repositorio (`qwen3_5_moe`, `multimodal`, `vlm`, `vision`) indican que la arquitectura de atencion y los modulos MoE son los de la generacion Qwen3.5/3.6. No hay informacion publicada sobre datos de entrenamiento, numero de tokens, composicion del corpus ni fases de RLHF/DPO.

La cuantizacion es la innovacion central de esta ficha. Se aplica cuantizacion simetrica por grupos con rejillas Lloyd-Max tras una transformada de Hadamard aleatorizada (RHT-256), que rota los pesos para reducir valores atipicos, con escalas FP16 por grupo de 128 o 256 elementos. Sobre esa base, Ridge-GPTQ corrige el sesgo residual peso por peso. Los expertos MoE (32,212B de parametros) se cuantizan a 4,033 bits efectivos; las capas densas usan tablas LUT simetricas a 4,531 bpw. La torre de vision se cuantiza por separado a 8 bits `g64` con `Clipped-LSQ` y se mantiene en BF16, con una similitud coseno minima de 0,997273 frente al piso BF16-vs-FP32 de 0,996625.

El repositorio tambien incorpora AMQ-PD 2.2: decodificacion especulativa en dos niveles con 80 grupos hermanos fusionados (40 `shared_expert`, 10 `self_attn`, 30 `linear_attn in_proj_qkv/z`), borrador MTP de 4 bits y `DFlash2` con `chunk_size=1024`. Ademas incluye un borrador MTP de 475,9 MB que eleva el tamano total del repositorio a 18,78 GB.

## Capacidades

- Generacion de texto en formato conversacional, con pipeline `image-text-to-text` (pares imagen-texto).
- Razonamiento visual: lectura de graficos de barras, deteccion de bordes y gradientes, OCR de facturas y cuadriculas de color (pruebas internas: 19/21 en QA visual).
- Generacion de codigo, con una tarea especifica (`coding_lru_py`) que alcanza 55,24 tok/s con la decodificacion especulativa activada.
- Generacion con esquema JSON estricto (`json_schema`, 59,36 tok/s con DFlash2 a 84,4% de aceptacion).
- Soporte de decodificacion especulativa dual (MTP y DFlash2) y `confidence-gated PLD`.
- Capacidad multilingue implicita en el modelo base Qwen, aunque la model card solo verifica rendimiento en prosa, matematicas, codigo y koreano, y reporta 0 fugas CJK en todas las pruebas.
- Etiquetas think: la model card no las menciona de forma explicita; la libreria MLX permite inferencia estandar sin ellas descritas.
- Compatible con contextos largos: la model card demuestra prefill de 5.000 tokens y generacion condicionada a ellos, pero no declara la longitud maxima de contexto.

## Casos de uso

- Atencion al cliente multimodal en Mac de escritorio: el modelo puede gestionar conversaciones con imagenes adjuntas (capturas, facturas, graficos) gracias a la torre de vision de 27 capas y al pipeline image-text-to-text, con un coste de memoria activa de 16,45 GiB sin vision o 17,61 GiB con ella.
- Generacion de codigo asistida en local sobre Apple Silicon: con 55,24 tok/s en `coding_lru_py` y 1,14x frente a la version anterior, es utilizable como asistente de autocompletado y refactorizacion sin salida de datos a la nube.
- Razonamiento sobre documentos tecnicos con imagenes: la model card demuestra `korean_chart_qa` con 4/4, lo que sirve para extraer tablas y datos de informes escaneados en flujos de investigacion.
- Exportacion de respuestas estructuradas para integracion con APIs: el modo `json_schema` a 59,36 tok/s permite generar payloads validos para pipelines de automatizacion sin reintentos largos.
- Prototipado de agentes multimodales: el soporte de decodificacion especulativa y `chunk_size=1024` acelera el prefill de contexto largo, adecuado para agentes que reciben imagenes y texto simultaneamente.
- Evaluacion comparativa de esquemas de cuantizacion: el repositorio incluye una referencia BF16 exacta por capas y el corpus de 4.096 tokens de cuatro dominios, lo que permite reproducir las metricas KL frente a `stock_4bit`.
- Uso en entornos con memoria unificada limitada: el VLM completo ocupa 18,30 GB y el pico medido con los dos borradores de especulacion es de 21,98 GiB, por lo que cabe en Mac de 32 GB.

## Benchmarks y rendimiento

Los datos publicados por el autor son comparaciones KL internas contra la distribucion BF16, no benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible para esos conjuntos.

| Modelo | Tamano LLM | KL(BF16 \|\| Q) | vs `stock_4bit` | `top-1` | NLL / PPL | KL por dominio (prosa / matematicas / codigo / koreano) |
|---|---:|---:|---:|---:|---:|---|
| `stock_4bit` (4 bits `g64`) | 19,53 GB | 0,157846 | 1,00x | 84,62% | 1,9650 / 7,135 | 0,0996 / 0,3536 / 0,0806 / 0,0976 |
| AMQ 5.1 | 17,72 GB | 0,116752 | 0,74x | 87,13% | 1,9567 / 7,076 | 0,0814 / 0,2784 / 0,0472 / 0,0601 |
| AMQ 6.0 | 17,72 GB | 0,051920 | 0,33x | 91,55% | 2,0241 / 7,569 | 0,0662 / 0,0727 / 0,0322 / 0,0365 |
| AMQ 6.1 | 17,72 GB | 0,056983 | 0,36x | 90,70% | 2,0256 / 7,581 | 0,0620 / 0,0985 / 0,0327 / 0,0348 |
| AMQ 6.2-Pro VLM | 17,66 GB | 0,056258 | 0,36x (2,81x mejor) | 91,33% | 1,9943 / 7,347 | 0,0586 / 0,0950 / 0,0296 / 0,0418 |

Rendimiento en M4 de 32 GB con `chunk_size=1024` y 80 grupos fusionados:

| Metrica | Valor |
|---|---:|
| Prefill de 5.000 tokens (aislado) | 238,0 tok/s |
| Pico de RAM en prefill de 5K | 20,568 GiB (22,085 GB) |
| Decode aislado `M=1` | 35,39-39,18 tok/s |
| RAM activa | 16,45 GiB (17,61 GiB con vision) |
| Pico con DFlash2 y MTP cargados | 21,983 GiB (23,605 GB) |
| Velocidad geometrica vs AMQ 6.1 | 1,018x |
| Velocidad geometrica vs `M=1` | 1,156x |
| Aceleracion geometrica de prefill de 5K | 1,879x |
| Fugas CJK | 0/6 |

Tareas especificas (6.1 + PD 2.1 frente a 6.2-Pro + PD 2.2): `json_schema` 60,38 a 59,36 tok/s; `coding_lru_py` 48,39 a 55,24 tok/s; `korean_tech` 46,08 a 42,71 tok/s; `5k_korean_letter` 29,68 a 32,57 tok/s; `5k_korean_explain` 38,13 a 32,67 tok/s; `5k_code_gen` 36,20 a 41,26 tok/s.

## Requisitos de hardware

- Memoria activa estimada: 16,45 GiB para el LLM en decode y 17,61 GiB con la torre de vision montada (medido en M4 de 32 GB).
- Pico de memoria: 20,57 GiB durante prefill de 5.000 tokens; 21,98 GiB con los dos borradores especulativos cargados simultaneamente.
- GPU objetivo: Apple Silicon (M4 de 32 GB es la referencia medida); no se proporcionan medidas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: si en Apple Silicon de 32 GB de memoria unificada; no hay datos para GPUs discretas de 24 GB.
- Opciones de despliegue: exclusivamente MLX con Metal mediante los kernels incluidos en `runtime/`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no GGUF.
- Throughput: 238,0 tok/s en prefill de 5K y 35,39-39,18 tok/s en decode `M=1`; hasta 59,36 tok/s con decodificacion especulativa en tareas de JSON y codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (BF16 base) | 35B totales, ~3B activos | No disponible | BF16 | Apache-2.0 | Qwen/Qwen3.6-35B-A3B en Hugging Face |
| `stock_4bit` (MLX 4 bits `g64`) | 35B totales, ~3B activos | No disponible | 4 bits uniforme `g64`, 19,53 GB | Apache-2.0 | Distribucion MLX estandar |
| AMQ 6.1 | 35B totales, ~3B activos | No disponible | AMQ 6.1, 17,72 GB | Apache-2.0 | Version previa del mismo autor |
| AMQ 6.2-Pro VLM (este modelo) | 35B totales, ~3B activos | No disponible | AMQ 6.2-Pro, 17,66 GB LLM / 18,30 GB VLM | Apache-2.0 | sepsy070716 en Hugging Face |

La comparativa con modelos de otras familias (Llama, Mistral, Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reporta explicitamente que, en prompts largos de 5.000 tokens en koreano, la aceptacion de la decodificacion especulativa baja al 42-59%, de modo que `M=1` (35,4-35,9 tok/s) puede ser mas rapido que PD 2.2 (32,6-32,7 tok/s).
- La cuantizacion es una modificacion comunitaria no oficial del modelo base; el autor no ofrece garantias de paridad con BF16 fuera de las metricas KL reportadas.
- Las pruebas de QA visual muestran 19/21: falla 1 de 4 en `ocr_invoice` y 1 de 3 en `color_grid`, con un corte de 180 tokens antes de `3,3`.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K); la unica evidencia son las metricas KL internas y las pruebas de QA visual sobre imagenes propias.
- La licencia Apache-2.0 permite uso comercial, pero al requerir los kernels Metal del directorio `runtime/`, hay que verificar los terminos de esos ficheros auxiliares antes de distribuir derivados.
- No hay informacion sobre sesgos, riesgos de alucinacion ni cobertura idiomatica del modelo base en la model card; el propio autor advierte que las metricas externas de terceros (`nace-ai`, `unsloth`) fueron medidas sobre un corpus distinto y no son directamente comparables.
- El repositorio incluye borradores MTP y DFlash2 que deben cargarse simultaneamente en ciertas configuraciones, lo que eleva el pico de memoria a 21,98 GiB y reduce el margen en maquinas de 32 GB.
- El despliegue esta restringido a Apple Silicon con MLX; no es portable a CUDA sin portar los kernels.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sepsy070716/Qwen3.6-35B-A3B-AMQ6.2-Pro-VLM-PD2.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de la libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
