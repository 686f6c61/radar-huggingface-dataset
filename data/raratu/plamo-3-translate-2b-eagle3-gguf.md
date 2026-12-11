# raratu/plamo-3-translate-2b-eagle3-gguf

## Resumen

PLaMo 3 Translate 2B EAGLE-3 (GGUF) es un modelo borrador (*draft model*) para decodificacion especulativa EAGLE-3, empaquetado en formato GGUF nativo para `llama.cpp` por el usuario raratu. No es un modelo de traduccion autonomo: es un acelerador que se acopla al modelo objetivo `pfnet/plamo-3-translate-2b` de Preferred AI (PFN) para reducir la latencia de inferencia en tareas de traduccion ja/en/zh sin alterar la calidad de salida, ya que el modelo objetivo verifica cada token propuesto.

El artefacto incluye tres cuantizaciones del borrador (Q4_K_M de 131,6 MB, Q8_0 de 223,3 MB y F16 de 417,7 MB), un parche de optimizacion para `llama.cpp` b12633 orientado a Apple Silicon/Metal y los resultados de benchmark en un Apple M2 con 24 GB de memoria unificada. La relevancia practica es alta para quien despliegue traduccion local en hardware de consumo: el borrador ocupa muy poco espacio adicional y, segun el autor, acelera la generacion manteniendo la decodificacion greedy sin perdida.

El modelo base tiene 207.467.008 parametros y fue entrenado con extraccion online de estados ocultos en BF16 y destilacion KL de 7 pasos (TTT). El borrador es una unica capa Transformer con `hidden_size = 1280` y un vocabulario reducido de 32.768 tokens frecuentes del objetivo (96,77% de cobertura de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft model (1 capa Transformer) sobre objetivo PLaMo 3 Translate 2B; arco GGUF `eagle3` |
| Parametros totales | 207.467.008 (modelo base); el borrador es una unica capa con `hidden_size = 1280`, `intermediate_size = 3072` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (borrador); benchmark con `n_ctx = 4096` |
| Tipos de cuantizacion | Q4_K_M (4,97 BPW), Q8_0 (8,5 BPW), F16 (16,01 BPW) |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | PLaMo Community License (`plamo-community-license`) |
| Formato de pesos | GGUF (`llama.cpp` nativo, `--spec-type draft-eagle3`) |

## Arquitectura y entrenamiento

El borrador sigue la arquitectura EAGLE-3: extrae caracteristicas de las capas `[2, 12, 21]` del modelo objetivo (`target_hidden_size = 2560`, `norm_before_fc = true`, `norm_before_residual = false`) y las proyecta a una unica capa Transformer con `hidden_size = 1280`, 10 cabezas Q y 2 cabezas KV (`head_dim = 128`), con su propio `token_embd` de 107.520 entradas. El vocabulario de borrador (`d2t`) se limita a 32.768 tokens frecuentes del objetivo, lo que cubre el 96,77% del vocabulario de validacion y reduce el coste de la cabeza de prediccion.

El entrenamiento combino extraccion online de estados ocultos en BF16 con destilacion KL de 7 pasos (TTT), durante 5.206 pasos y 45,7 millones de tokens de salida. Las metricas de validacion publicadas son `val_top1_by_step` de `[78,7%, 75,4%, 73,9%, 73,0%, 72,1%, 71,5%, 70,7%]` y `ar_mean_committed_length` de 3,42, con tasas de aceptacion por posicion de `[75,5%, 57,1%, 45,2%, 35,6%, 28,4%]`. El parche incluido (`llama.cpp-b12633-eagle3-opt-baseline.patch`) aplica fusion residente en GPU de `enc_norm + fc`, ruta rapida solo-KV, `inject` diferido tras la aceptacion, cache LRU multigrafo, argmax NEON para greedy puro y `top_k` con radix en Metal, sin modificar pesos ni criterios de aceptacion.

## Capacidades

- Aceleracion de decodificacion especulativa sin perdida en modo greedy sobre `pfnet/plamo-3-translate-2b`.
- Propuesta de hasta 5 tokens por paso (`--spec-draft-n-max 5`), con umbral de probabilidad `--spec-draft-p-min 0.2`.
- Traduccion asistida entre japones, ingles y chino, heredada del modelo objetivo.
- Compatibilidad con `llama-server` y el endpoint compatible de `llama.cpp` (`endpoints_compatible`).
- Integracion con Metal en Apple Silicon mediante el parche de optimizacion incluido.
- No soporta tool calling, agentes ni vision por si mismo: esas capacidades, si existen, dependen del modelo objetivo.

## Casos de uso

- Traduccion local en Apple Silicon: desplegar `llama-server` con el objetivo Q4_K_M y este borrador para traducir documentos ja/en/zh en un Mac con memoria unificada, aprovechando el borrador de 131,6 MB para reducir latencia sin coste apreciable de memoria.
- Procesamiento por lotes de documentacion tecnica: trocear documentos en parrafos de hasta 900 caracteres y traducirlos con decodificacion greedy determinista, util para pipelines reproducibles de localizacion.
- Traduccion de articulos web y noticias: el benchmark del autor cubre un articulo politico con mezcla ja/en y una resena de hardware en chino, escenarios representativos de scraping y curaduria de contenido.
- Asistencia a la traduccion en editores o IDE: integrar el endpoint de `llama-server` en herramientas que necesiten respuestas de baja latencia por parrafo.
- Evaluacion de tecnicas de decodificacion especulativa: usar el repositorio como referencia reproducible de EAGLE-3 en `llama.cpp`, con metricas de aceptacion y parche de optimizacion documentados.
- Despliegue en equipos con GPU de alta banda: emplear la variante Q8_0 o F16 como referencia para comparar y recuantizar segun el hardware disponible.
- Traduccion de resenas y contenido coloquial: el benchmark incluye jerga coloquial en chino, lo que sirve para validar el comportamiento en registros informales.

## Benchmarks y rendimiento

El autor publica resultados en Apple M2 (24 GB de memoria unificada, Metal) con objetivo Q4_K_M, borrador Q4_K_M, decodificacion greedy determinista (`temperature = 0.0`, `top_k = 1`, `seed = 42`, `cache_prompt = false`) y troceado por parrafos de `max_chars = 900`.

| Prueba | Documentos | Fragmentos | Tokens de salida | Contexto |
|---|---|---|---|---|
| Benchmark de 3 documentos no vistos | 3 | 37 | 10.580 | `n_ctx = 4096`, `n_predict = 1024` por fragmento |
| Desglose antes/despues de optimizacion | no disponible | no disponible | no disponible | Apple M2 |
| Informe de referencia de 8 documentos | 8 | no disponible | no disponible | previo a la optimizacion |

No se han publicado en la informacion disponible cifras de MMLU, HumanEval, GSM8K ni de velocidad (tokens/s) comparables con otros modelos; los ficheros JSON de benchmark del repositorio contienen las metricas completas pero sus valores no se detallan en la model card.

## Requisitos de hardware

- VRAM adicional para el borrador: aproximadamente 132 MB en Q4_K_M, 223 MB en Q8_0 y 418 MB en F16, sumados a la memoria del modelo objetivo.
- GPU recomendadas: Apple Silicon con Metal (M2 validado por el autor); el parche apunta a optimizaciones Metal y NEON, por lo que el rendimiento en CUDA o ROCm no esta documentado.
- Cabe en GPU de consumo: si, el borrador es marginal en cualquier GPU; el limite real lo impone el modelo objetivo de 2B.
- Opciones de despliegue: `llama.cpp` b12633 o superior con `--spec-type draft-eagle3`; requiere `-fa on --swa-full --no-jinja --chat-template chatml`.
- Latencia y throughput: no disponibles como cifras absolutas; las metricas de aceptacion (`ar_mean_committed_length` de 3,42) indican que se aceptan de media unos 3,4 tokens por paso de verificacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raratu/plamo-3-translate-2b-eagle3-gguf | Borrador EAGLE-3 GGUF | 1 capa, 1280 hidden | 8192 | PLaMo Community License | Hugging Face, 0 descargas |
| pfnet/plamo-3-translate-2b | Modelo de traduccion objetivo | 207,5 M | no disponible | PLaMo Community License | Hugging Face |
| pfnet/plamo-3-translate-2b-GGUF | Objetivo cuantizado GGUF | 207,5 M | no disponible | PLaMo Community License | Hugging Face |

No se dispone de informacion sobre otros borradores EAGLE-3 publicos para este modelo objetivo ni de comparativas de rendimiento con alternativas; los datos de benchmark del repositorio solo cubren el propio borrador frente a la linea base sin especulacion.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo `pfnet/plamo-3-translate-2b` no genera traducciones utiles.
- Solo soporta ja, en y zh; no hay evidencia de calidad en otros idiomas.
- La aceleracion depende de `llama.cpp` b12633 o superior; versiones anteriores no reconocen `--spec-type draft-eagle3`.
- Las optimizaciones documentadas estan orientadas a Apple Silicon/Metal; el rendimiento en otras plataformas no esta medido.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion independiente de las metricas del autor.
- La licencia PLaMo Community License impone condiciones adicionales al uso comercial; es necesario revisar el texto completo incluido en `LICENSE/ja` y `LICENSE/en` antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos heredado del modelo objetivo, no caracterizado en la informacion disponible.
- Los resultados de benchmark usan decodificacion greedy determinista; el comportamiento con muestreo no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raratu/plamo-3-translate-2b-eagle3-gguf
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Modelo base en GGUF: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- Parche de optimizacion: `patches/llama.cpp-b12633-eagle3-opt-baseline.patch` (incluido en el repositorio)
- Benchmarks: `benchmarks/m2_unseen3_benchmark.json`, `benchmarks/m2_opt_before_after.json`, `benchmarks/m2_paired_8doc_stock_report.json` (incluidos en el repositorio)
