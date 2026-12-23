# sionic-ai/Wasabi-30B-FP8

## Resumen

Wasabi-30B-FP8 es la version cuantizada en FP8 del modelo multimodal Wasabi-30B, desarrollado por sionic-ai. Su tarea principal es la transcripcion de imagenes de paginas de documentos japoneses a Markdown, incluyendo texto corrido en orden de lectura, tablas, formulas matematicas y ruby (furigana). El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y genera transcripciones estructuradas.

La version FP8 reduce el peso de los pesos de 55,96 GiB (BF16) a 32,72 GiB, permitiendo que un servidor vLLM quepa en una GPU de 48 GB. Segun la model card, Wasabi-30B ocupa el primer puesto en la leaderboard MDPBench (a fecha de 2026-11-26), y esta build FP8 obtiene el 99,4 % de la puntuacion del modelo en precision completa en el conjunto JP160 (160 paginas japonesas), una diferencia no significativa estadisticamente.

La relevancia actual radica en que ofrece una alternativa de despliegue practico para transcripcion documental japonesa de alta calidad, con requisitos de memoria reducidos y compatibilidad directa con vLLM mediante el formato compressed-tensors. El modelo tiene 29.776.626.688 parametros y una longitud de contexto maxima configurada de 36.864 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de pipeline: muse_glimmer; multimodal image-text-to-text) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 36.864 tokens (segun `--max-model-len` en la configuracion de vLLM) |
| Tipos de cuantizacion | FP8 (pesos y activaciones), esquema FP8_BLOCK, formato compressed-tensors |
| Idiomas soportados | japones (ja); evaluado tambien en ingles, coreano y thai |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (compressed-tensors), cuantizacion FP8 con vision encoder, `lm_head` y `embed_tokens` en BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Wasabi-30B (tipo de transformer, numero de capas, dimensiones, atencion, etc.). El tag de pipeline es `muse_glimmer` y el modelo es multimodal image-text-to-text, con un encoder de vision que se mantiene en BF16 tras la cuantizacion. El modelo base es sionic-ai/Wasabi-30B, del que esta build es una cuantizacion.

La cuantizacion se realizo con LLM Compressor mediante `model_free_ptq` (sin datos de calibracion) usando el esquema `FP8_BLOCK`: una escala de pesos por bloque de 128x128 y activaciones escaladas por grupo de 128 en tiempo de ejecucion. El encoder de vision, la cabeza de salida (`lm_head`) y los embeddings de tokens (`embed_tokens`) se conservan en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion de imagenes de paginas de documentos japoneses a Markdown.
- Preservacion del orden de lectura del texto corrido.
- Extraccion de tablas a formato Markdown.
- Reconocimiento de formulas matematicas.
- Reconocimiento de ruby (furigana).
- Procesamiento multimodal imagen-texto (entrada de imagen, salida de texto).
- Soporte de modo razonamiento (el servidor se configura con `--reasoning-parser muse_glimmer`).
- Capacidad multilingue limitada: el idioma principal es japones, con evaluacion adicional en ingles, coreano y thai.
- Compatibilidad con vLLM y con el pipeline de inferencia publico del modelo base (que anade comprobacion de orientacion, dewarping, ampliacion y reintentos).
- No se indica soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos historicos japoneses: el modelo transcribe paginas escaneadas a Markdown conservando orden de lectura y ruby, lo que facilita la creacion de corpus digitales buscables a partir de documentos en papel.
- Extraccion de tablas en informes financieros o administrativos japoneses: la capacidad de convertir tablas a Markdown permite alimentar pipelines de analisis de datos con contenido estructurado extraido de PDFs o escaneos.
- Procesamiento de documentacion tecnica con formulas: la deteccion de formulas matematicas lo hace adecuado para digitalizar manuales o articulos cientificos japoneses que mezclan texto y notacion matematica.
- OCR de alta calidad en entornos con GPU limitada: al ocupar 32,72 GiB de pesos y caber en una GPU de 48 GB, permite desplegar transcripcion documental de primer nivel en infraestructura mas economica que la necesaria para el modelo en BF16 (55,96 GiB).
- Integracion en pipelines de ingestion documental con vLLM: el formato compressed-tensors se carga directamente en vLLM, por lo que puede integrarse como servicio HTTP en flujos de procesamiento por lotes de documentos.
- Evaluacion y benchmarking de sistemas OCR: al estar disponible el pipeline de inferencia y las puntuaciones en MDPBench, puede usarse como referencia o componente en comparativas de sistemas de transcripcion documental.
- Transcripcion multilingue secundaria: aunque su foco es el japones, la evaluacion en ingles, coreano y thai sugiere un uso viable en documentos de esos idiomas con perdida minima respecto a precision completa (diferencias de -0,4 a -0,6 puntos).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MDPBench JP160 (japones, 160 paginas) | 99,4 % de la puntuacion en precision completa | Diferencia -0,6 %, intervalo de confianza del 95 %: -2,0 % a +0,6 %; no significativa |
| MDPBench ingles (160 paginas) | -0,4 puntos respecto a precision completa | IC 95 %: -1,0 a +0,1 |
| MDPBench coreano (160 paginas) | -0,6 puntos respecto a precision completa | IC 95 %: -1,5 a +0,0 |
| MDPBench thai (156 paginas puntuadas) | -0,5 puntos respecto a precision completa | IC 95 %: -2,5 a +1,3 |

Segun la model card, Wasabi-30B ocupa el primer puesto general en la leaderboard MDPBench a fecha de 2026-11-26. Las puntuaciones de esta build se midieron con el scorer publicado de MDPBench, con decodificacion greedy y el mismo pipeline de evaluacion que el modelo en precision completa.

## Requisitos de hardware

- VRAM para pesos: 32,72 GiB para cargar los pesos (frente a 55,96 GiB en precision completa).
- Un servidor vLLM cabe en una GPU de 48 GB. Con `--gpu-memory-utilization 0.43` en una tarjeta de 96 GB (97.887 MiB), el presupuesto es de 42.091 MiB y el pico medido es de 43.826 MiB (vLLM usa hasta 1.735 MiB por encima del presupuesto).
- La cache KV resultante aloja 190.160 tokens para transcripcion y 197.682 tokens para la comprobacion de orientacion.
- El codigo de inferencia publico ejecuta dos servidores (transcripcion con 8.192 image tokens y comprobacion de orientacion con 4.096), por lo que necesita dos GPUs de 48 GB o una GPU con el doble de memoria. Dos servidores en una tarjeta de 96 GB alcanzaron un pico de 86.353 MiB.
- GPUs probadas: NVIDIA B300 y NVIDIA RTX PRO 6000 Blackwell.
- Opciones de despliegue: vLLM (commit `6adad087` con el parche de procesador incluido con Wasabi-30B), con `--reasoning-parser muse_glimmer`, `--max-num-seqs 64` y `--mm-encoder-attn-backend FLASHINFER`. El modo `--engine vllm` del codigo publico solo carga el modelo en precision completa, por lo que con esta build debe usarse el modo endpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wasabi-30B-FP8 (esta build) | 29.776.626.688 | 36.864 tokens | 99,4 % de la puntuacion en precision completa en JP160; primer puesto general en MDPBench (via modelo base) | AGPL-3.0 | Hugging Face, vLLM |
| Wasabi-30B (precision completa, BF16) | 29.776.626.688 | 36.864 tokens | Referencia de precision; primer puesto en MDPBench | AGPL-3.0 | Hugging Face, vLLM |
| Otras builds vLLM de la coleccion Wasabi-30B | no disponible | no disponible | La model card menciona tres builds vLLM ordenadas por memoria de carga; solo se detalla esta | no disponible | Coleccion Wasabi-30B en Hugging Face |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos de otros autores en la informacion proporcionada para establecer una comparativa adicional.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red puede requerir la publicacion del codigo fuente modificado. Es un caveat importante para produccion.
- El modelo esta especializado en japones; el rendimiento en otros idiomas no esta garantizado mas alla de las evaluaciones puntuales en ingles, coreano y thai.
- Riesgo de alucinacion en OCR: como modelo generativo, puede producir texto plausible que no aparezca en la imagen, especialmente en documentos degradados o con tipografia inusual. El pipeline publico mitiga esto con comprobacion de orientacion, dewarping, ampliacion y reintentos.
- La cuantizacion FP8 introduce una perdida pequena pero medible en precision (hasta -0,6 puntos en JP160 y -0,6 en coreano); aunque no es estadisticamente significativa en los conjuntos evaluados, puede afectar a casos limite.
- El despliegue requiere una version concreta de vLLM (commit `6adad087`) con un parche de procesador, lo que limita la portabilidad a otras versiones o frameworks.
- El codigo de inferencia publico no reproduce exactamente el pipeline de evaluacion (faltan pasos de inferencia no incluidos en el codigo publico), por lo que las puntuaciones reportadas no son directamente reproducibles solo con el codigo abierto.
- El modo `--engine vllm` del codigo publico no funciona con esta build; es necesario el modo endpoint con dos servidores.
- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni limitaciones de contexto especificas mas alla de los 36.864 tokens configurados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sionic-ai/Wasabi-30B-FP8
- Modelo base (precision completa): https://huggingface.co/sionic-ai/Wasabi-30B
- Coleccion Wasabi-30B: https://huggingface.co/collections/sionic-ai/wasabi-30b-6b12176e03c40ababb36943c
- Leaderboard MDPBench: https://huggingface.co/spaces/Delores-Lin/MDPBench-leaderboard
- Seccion de inferencia del modelo base: https://huggingface.co/sionic-ai/Wasabi-30B#inference
