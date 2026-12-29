# ProtonKicker/glm-ocr-1blk-tq1

## Resumen

ProtonKicker/glm-ocr-1blk-tq1 es un repositorio de cuantizaciones GGUF de `zai-org/GLM-OCR`, un modelo de vision-lenguaje (pipeline `image-text-to-text`) pensado para tareas de OCR y extraccion de texto estructurado a partir de imagenes de documentos. Lo publica el usuario ProtonKicker en formato llama.cpp para poder ejecutar el modelo en local con cuantizaciones de distinto nivel de compresion.

El repositorio no contiene un modelo nuevo, sino una barrida de compresion (compression sweep) del modelo base: incluye decoders GGUF en cuantizaciones que van desde `Q8_0` y `Q4_K_M` hasta `IQ2_XS` e `IQ1_S`, ademas de un fichero `mmproj` para el encoder de vision. La model card recomienda como pareja por defecto `GLM-OCR.Q4_K_M.nomtp.gguf` junto con `mmproj/GLM-OCR.mmproj.q5_k_m.gguf` (~728 MiB en total), y senala que por debajo de aproximadamente 2,3 bits por peso (bpw) la calidad del decoder colapsa.

Es relevante ahora porque permite desplegar un modelo OCR multimodal de ~673 M de parametros en hardware modesto (incluso CPU o GPUs de consumo) mediante llama.cpp, con la flexibilidad de elegir el equilibrio entre tamano y calidad, y con resultados de benchmark publicados para cada cuantizacion en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; el repositorio usa la arquitectura GLM4 soportada por llama.cpp (los comandos de ejecucion pasan `glm4.block_count`) |
| Parametros totales | 673.285.632 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible explicitamente; el ejemplo de ejecucion usa `--image-max-tokens 4096` para los tokens de imagen |
| Tipos de cuantizacion | Decoder: Q8_0, Q4_K_M, Q3_K_S, Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8, IQ1_S, IQ2_XXS; encoder de vision (mmproj): q5_k_m y q8_0 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 6,7 GB |
| Tarea (pipeline) | image-text-to-text |
| Modelo base | zai-org/GLM-OCR |

## Arquitectura y entrenamiento

Los metadatos del Hub y de la model card solo indican que el modelo base es `zai-org/GLM-OCR`, con arquitectura GLM4 segun las opciones de llama.cpp que aparecen en el ejemplo de ejecucion (`glm4.block_count` y `glm4.nextn_predict_layers`), y que usa un encoder de vision separado empaquetado en ficheros `mmproj`. No se proporciona informacion sobre numero de capas, dimensiones de atencion, datos de entrenamiento, tokens vistos, ni si hubo RLHF o DPO. Los parametros totales registrados en el Hub son 673.285.632.

El foco de este repositorio no es el entrenamiento del modelo base, sino la cuantizacion para llama.cpp. La model card documenta una barrida experimental de compresion con artefactos de benchmark (`benchmark_comparison.svg`, `compression_sweep.svg`) y conclusiones tecnicas: la cuantizacion del encoder de vision tiene poco coste en calidad (el mmproj `q5_k_m` resulto el mejor compromiso practico), `Q4_K_M` es la opcion mas segura para el decoder y `Q3_K_S` es el decoder mas pequeno que sigue siendo utilizable. Por debajo de ~2,3 bpw el decoder colapsa. Una de las variantes (`GLM-OCR.1blk.gguf`) modifica el numero de capas del bloque via `--override-kv`, con `block_count` a 16 y `nextn_predict_layers` a 0, y esta marcada como solo para investigacion.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, segun el pipeline declarado `image-text-to-text`.
- Extraccion de texto estructurado (la model card menciona "structured extraction" al valorar las cuantizaciones).
- Entrada multimodal imagen + texto y generacion de texto conversacional (tag `conversational`).
- Ejecucion en llama.cpp via `llama-server`, con API compatible con endpoints (tag `endpoints_compatible`).
- Control del numero de tokens de imagen (`--image-max-tokens 4096` en el ejemplo).
- Soporte de cuantizaciones agresivas (hasta IQ1/IQ2) para entornos con memoria muy limitada, con la advertencia de calidad documentada.

## Casos de uso

- Digitalizacion de documentos escaneados en local: usando el par `Q4_K_M` + `mmproj q5_k_m` (~728 MiB) se puede procesar un volumen alto de imagenes de documentos en una maquina sin GPU dedicada, alimentando un pipeline de OCR con llama.cpp.
- Extraccion estructurada de formularios y facturas: el modelo recibe la imagen del formulario y devuelve texto estructurado; la reduction a ~700 MiB permite desplegarlo cerca del almacenamiento donde residen los documentos.
- Prototipado de aplicaciones de vision-lenguaje para desarrolladores: la disponibilidad de cuantizaciones de Q8 (referencia casi sin perdida, ~1,15 GiB) a Q3_K_S permite iterar rapido y elegir el punto de calidad tamano sin reentrenar nada.
- Despliegue en entornos sin red (air-gapped): al ser ficheros GGUF ejecutables con llama-server, el sistema completo (modelo + encoder) cabe en un contenedor pequeno y funciona offline.
- Benchmarking de cuantizacion como referencia tecnica: el repositorio publica graficos de comparacion y una barrida de compresion que sirven para evaluar hasta donde se puede comprimir un modelo OCR sin degradar la calidad (limite documentado en ~2,3 bpw).
- Educacion e investigacion: las variantes marcadas como "research only" permiten reproducir experimentos de compresion extrema y observar el punto de colapso de la calidad con modelos de ~673 M de parametros.
- Sistemas de accesibilidad o lectura asistida: procesar capturas o fotografias para obtener su texto en local con requisitos de memoria muy bajos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card solo incluye graficos de comparacion y de la barrida de compresion (`benchmark_comparison.svg`, `compression_sweep.svg`) y afirmaciones cualitativas: `q5_k_m` en el mmproj fue el mejor fichero de vision practico, `Q4_K_M` es la eleccion de decoder mas segura, `Q3_K_S` es el decoder mas pequeno que sigue pareciendo "healthly", por debajo de ~2,3 bpw la calidad colapsa, e `IQ1_S` e `IQ2_XXS` colapsaron en la evaluacion (no deben usarse). No se proporcionan valores de OCRBench ni de otros conjuntos.

## Requisitos de hardware

- VRAM para la pareja recomendada (`Q4_K_M` + `mmproj q5_k_m`): aproximadamente 728 MiB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo, incluso en GPUs integradas.
- Opcion de referencia (`q8full` + `q8_0-mmproj`): ~1,15 GiB en total, con calidad casi sin perdida.
- Opcion mas pequena utilizable (`Q3_K_S` + `mmproj q5_k_m`): ~640 MiB en total.
- El repositorio completo (todas las cuantizaciones) ocupa 6,7 GB en disco; no es necesario descargarlo entero para inferencia.
- GPU: el ejemplo de la model card usa `-ngl 99 -fa 1` para descargar todas las capas en GPU con flash attention; el modelo esta pensado tambien para ejecucion en CPU via llama.cpp.
- Despliegue: llama.cpp (`llama-server` en el ejemplo, con `--mmproj` para el encoder de vision). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Los unicos puntos de referencia internos al repositorio son las propias cuantizaciones del mismo modelo:

| Variante | Decoder | Vision | Tamano total | Uso recomendado |
|---|---|---|---|---|
| Safest default | Q4_K_M.nomtp | mmproj q5_k_m | ~728 MiB | Mejor equilibrio tamano/calidad |
| Smaller option | Q3_K_S | mmproj q5_k_m | ~640 MiB | Mas pequeno, pero peor en OCRBench y extraccion estructurada |
| Reference | q8full | q8_0-mmproj | ~1,15 GiB | Baseline casi sin perdida |
| Research only | 1blk, Q2_K, IQ3_XXS, IQ2_XS, IQ2_XS_LMHEAD8 | - | no disponible | Solo investigacion |
| Do not use | IQ1_S, IQ2_XXS | - | no disponible | Colapsaron en evaluacion; solo para reproducibilidad |

## Limitaciones y advertencias

- Los ficheros marcados como "Do not use" (`IQ1_S`, `IQ2_XXS`) colapsaron en evaluacion y se publican solo para reproducibilidad; no deben emplearse en produccion.
- Por debajo de ~2,3 bpw la calidad del decoder se degrada hasta el colapso, segun la propia model card.
- El fichero `GLM-OCR.1blk.gguf` es una variante experimental de solo investigacion que requiere `--override-kv` para forzar `block_count=16` y `nextn_predict_layers=0`; su comportamiento en produccion no esta validado.
- La model card no indica idiomas soportados; el comportamiento multilingue no esta documentado.
- No se publican numeros de benchmark, por lo que las recomendaciones de calidad son cualitativas y proceden del barrido del autor.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 heredada del modelo base `zai-org/GLM-OCR`: permite uso comercial con las obligaciones del texto de la licencia; conviene verificar la licencia efectiva de los pesos distribuidos.
- El repositorio corresponde a un espacio de usuario personal (ProtonKicker), no al autor original del modelo; los ficheros son cuantizaciones comunitarias, no lanzamientos oficiales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProtonKicker/glm-ocr-1blk-tq1
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Repositorio GitHub con experimentos y tablas: https://github.com/ProtonKicker/OCR-Experiment
