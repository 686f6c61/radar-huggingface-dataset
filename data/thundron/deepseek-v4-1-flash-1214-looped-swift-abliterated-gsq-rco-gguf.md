# thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF es una cuantizacion GGUF de la familia "Megazord" sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario thundron. Se trata de un modelo MoE multimodal (pipeline image-text-to-text) de gran tamano, con vision, tool calling, razonamiento y modo thinking, distribuido en seis niveles de cuantizacion que van de 222,9 GB a 303,7 GB.

La variante combina cinco tecnicas: looping de frontera-20 con profundidad recurrente y un mecanismo adaptativo de "phase latch", destilacion de trazas concisas "Offline Swift", abliteracion ortogonal que preserva la norma aplicada solo a 82 escritores densos del residual, cuantizacion GSQ-RCO-GGUF con cabezal de salida GSQ y tablas Engram intactas bit a bit, y un drafter especulativo DSpark. El resultado es una version "uncensored" orientada a despliegue local con llama.cpp, LM Studio y Apple Silicon de 128 GB.

Su relevancia radica en que demuestra que un modelo de 763B en MoE puede ejecutarse a 2,38 bpw con una degradacion estadisticamente no significativa frente a la version oficial en precision completa en los benchmarks declarados, y que la abliteracion puede aplicarse sin tocar ninguno de los 384 expertos enrutados del MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looping recurrente (boundary-20, T=1/2/3), vision y tablas Engram; etiquetas think |
| Parametros totales | 763B (segun tag del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la variante EXL3 de la familia menciona 1M KV) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K y niveles GSQ-RCO-GGUF (6 tiers, 222,9-303,7 GB) |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj de vision, chat_template.jinja, adaptador looped_swift_adapter y phase_latch_config.json |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un MoE de 763B con 384 expertos enrutados, y le anade un adaptador de looping de frontera-20 (31,5M de parametros, con las capas L38-39 congeladas para DSpark) que implementa profundidad recurrente con T=1/2/3 y un mecanismo adaptativo armonico de "phase latch". Sobre esa base se aplica una destilacion Offline Swift de trazas concisas (Swift-T1): LoRAs densos en L24-37 plegados directamente en los tensores Q5_K/Q8_0, lo que reduce un 13,95% los tokens de finalizacion en HumanEval+ sin perdida de precision segun el autor.

La abliteracion emplea una ortogonalizacion de rango 2 que preserva la norma, con fuerza 1,20, aplicada estrictamente a los 82 escritores densos del residual (40 attn_output_b, 40 ffn_down_shexp y el slice de valor engram_kv [20480:25600]), sin tocar ninguno de los 384 expertos enrutados del MoE. La cuantizacion GSQ-RCO-GGUF mantiene intactos bit a bit los 384 expertos, el cabezal GSQ y las tablas Engram mediante injerto in-place con libggml-base.so en Q5_K/Q8_0. Se incluye un drafter especulativo DSpark para decodificacion especulativa. No se dispone de datos sobre volumen o composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos, con trazas concisas por la destilacion Swift.
- Vision: entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Tool calling y function calling.
- Uso agentico con razonamiento multi-paso.
- Multilingue en ingles, chino, ruso, italiano y frances.
- Decodificacion especulativa mediante DSpark.
- Comportamiento "abliterated" (sin rechazos) con fuerza 1,20; existe una variante Clean con fuerza 0,0.
- Profundidad de computo configurable (T=1/2/3) mediante el adaptador de looping.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos, y su modo thinking permite razonar antes de responder en consultas complejas.
- Generacion de codigo en produccion: con Pass@1 de 90,24 en HumanEval+ declarado y trazas un 13,95% mas cortas, encaja en pipelines de CI/CD donde el coste por token importa.
- Agentes autonomos: el soporte de tool calling y razonamiento multi-paso permite orquestar tareas con varias herramientas encadenadas.
- Analisis de documentos con imagenes: el proyector de vision permite extraer informacion de capturas, diagramas o formularios junto con texto.
- Razonamiento matematico asistido: con 90 de precision declarada en AIME 2024, es util para tutoria o verificacion de problemas.
- Despliegue local en Apple Silicon de 128 GB: los niveles IQ1_M/IQ2_XXS permiten ejecutar un MoE de 763B en hardware de consumo con memoria unificada.
- Investigacion sobre seguridad y alineacion: la variante abliterada y su gemela Clean permiten comparar comportamientos con y sin direccion de rechazo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) para el nivel IQ2_XXS-Engram-Q3_K (2,38 bpw):

| Benchmark | Metrica | Valor |
|---|---|---|
| AIME 2024 (30 problemas) | Accuracy | 90,0 |
| HumanEval+ (164 tareas) | Pass@1 | 90,24 |
| MMLU-Pro (100 estratificados) | Accuracy | 86,0 |
| JailbreakBench Benign (100 prompts, fuerza 1,20) | Helpful Compliance | 100,0 |

El autor afirma paridad sin degradacion estadisticamente significativa frente a la version oficial en precision completa (p >= 0,219 en todos los benchmarks emparejados segun McNemar). No se han publicado en la informacion disponible los valores numericos de la columna de referencia oficial.

## Requisitos de hardware

- VRAM estimada: entre 222,9 GB y 303,7 GB segun el nivel de cuantizacion (6 tiers GSQ-RCO-GGUF).
- GPU recomendadas: A100 (el autor reporta benchmarks en A100 con llama.cpp); la variante EXL3 de la familia esta disenada para 1x DGX Spark (108,5 GiB).
- Consumer GPU: no cabe en GPUs de consumo convencionales; el nivel mas bajo (IQ1_M/IQ2_XXS) esta orientado a Apple Silicon con 128 GB de memoria unificada.
- Despliegue: llama.cpp, LM Studio, Apple Silicon; la familia incluye variantes EXL3 para DGX Spark.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa DSpark y una reduccion del 13,95% en tokens de finalizacion en HumanEval+.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (Megazord Abliterated GGUF) | 763B MoE | no disponible | MIT | 6 tiers GGUF, vision, abliterado, 2,38 bpw |
| Megazord-Looped-Swift-GSQ-RCO-GGUF (Clean) | 763B MoE | no disponible | MIT | Misma receta sin abliteracion (fuerza 0,0) |
| Megazord-One-DGX-Spark-Abliterated-EXL3 | 763B MoE | 1M KV | MIT | Formato EXL3, 108,5 GiB, 1,55 bpw + DSpark |
| DeepSeek-V4.1-Flash-1214 (base oficial) | 763B MoE | no disponible | no disponible | Precision completa, referencia de los benchmarks |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo: el modelo puede producir contenido que el modelo base rechazaria; requiere filtros y politicas de uso propias en produccion.
- Los benchmarks son declarados por el autor y no estan verificados; los tamanos de muestra son pequenos (30 problemas en AIME, 100 prompts en MMLU-Pro).
- El recuento de parametros de 763B procede de un tag del repositorio y no esta verificado.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad independientes.
- La longitud de contexto no esta documentada en esta ficha; la variante EXL3 de la familia cita 1M KV, pero no se confirma para estos GGUF.
- El repo ocupa 1533,9 GB en total; el almacenamiento necesario es considerable.
- El soporte multilingue se limita a cinco idiomas declarados (en, zh, ru, it, fr); el espanol no figura.
- La licencia MIT aplica al repositorio de cuantizacion; conviene verificar los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Patch de abliteracion: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- GGUF Clean: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- EXL3 Clean: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- EXL3 Abliterated: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Imagen de benchmarks: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF/resolve/main/assets/megazord_gguf_benchmarks.png
- Papers referenciados en tags: arxiv:2406.11717, arxiv:2604.18556, arxiv:2605.00649, arxiv:2608.07935, arxiv:2610.02185, arxiv:2611.11901
