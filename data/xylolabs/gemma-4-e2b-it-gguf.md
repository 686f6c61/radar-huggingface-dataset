# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B IT GGUF es la cuantizacion en formato GGUF del modelo instructivo google/gemma-4-E2B-it, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un Gemma 4 de la familia "E2B" con 4.647.450.147 parametros totales segun los metadatos del Hub, ajustado para generacion de texto conversacional en ingles y coreano. Esta version incluye proyectores multimodales (mmproj) en Q8_0 y BF16, lo que permite entrada de vision y audio al combinarla con llama-mtmd-cli.

La relevancia de este repositorio reside en su matriz de cuantizaciones medida con 6 decimales de divergencia KL frente a BF16: ofrece desde Q8_0 (4.951 GB) hasta IQ1_S (1.981 GB), lo que permite elegir un equilibrio concreto entre huella de memoria y fidelidad. Los tamanos por encima de 4.5 bits por peso mostrados en la tabla (Q8_0, Q6_K, Q5_K_M, Q4_K_M) mantienen una divergencia KL por debajo de 0.03, mientras que las variantes por debajo de 2.5 bits (IQ2_M, IQ1_S) superan el KL de 1.0.

El repositorio ocupa 50.7 GB en total por el numero de ficheros de cuantizacion, tiene 49.092 descargas, licencia Apache 2.0, y se publico el 14 de noviembre de 2026 con actualizacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles) |
| Parametros totales | 4.647.450.147 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K (indicado como soporte de hasta 128K en GPU de 12 GB+) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_S, IQ3_M, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyectores mmproj en Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (matriz imatrix `gemma-4-E2B-it.imatrix`, 5.66 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base google/gemma-4-E2B-it mas alla de que genera texto con pipeline `text-generation` y que la version publicada aqui lleva proyectores multimodales separados para vision y audio. Tampoco se detalla el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO.

Lo especifico de esta publicacion es el proceso de cuantizacion: se ha generado una matriz de importancia (`gemma-4-E2B-it.imatrix`, 5.66 MB) a partir del modelo base y se han producido 18 cuantizaciones en GGUF, con calidad evaluada mediante divergencia KL de 6 decimales, acuerdo top-1 frente a BF16 y comparativas frente a rivales documentadas en BENCHMARKS.md y accuracy-by-size.csv. La inferencia se ejecuta con llama.cpp; el modelo soporta plantilla de chat con flag `--jinja` y permite desactivar el modo de razonamiento mediante `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Entrada multimodal de vision y audio mediante `llama-mtmd-cli` y los proyectores mmproj (Q8_0 o BF16).
- Modo de razonamiento controlable mediante la opcion `enable_thinking` de la plantilla de chat.
- Ingles y coreano como idiomas declarados.
- Compatible con endpoints (tag `endpoints_compatible`).
- Ejecucion en llama.cpp, con soporte de plantilla Jinja y offload de capas a GPU (`-ngl 99`).
- No se describen en la documentacion disponible capacidades de tool calling, function calling ni uso como agente multi-paso; no disponible.

## Casos de uso

- Asistente conversacional local en ingles o coreano: con Q4_K_M (3.107 GB) y 8K de contexto en `llama-cli`, sirve para chats de soporte o atencion al cliente en entornos sin GPU dedicada.
- Procesamiento de imagen y voz en local: usando `llama-mtmd-cli` con `--mmproj mmproj-gemma-4-E2B-it-Q8_0.gguf` (0.56 GB) se pueden describir imagenes o transcribir audio sin salir del equipo.
- Despliegue en portatiles Apple Silicon: con Q6_K (4.384 GB) mas el proyector, cabe en macs con 12 GB o mas de memoria unificada y contexto largo de hasta 128K.
- Evaluacion comparativa de cuantizaciones: la tabla de KL por tamano permite seleccionar la variante minima que cumple un umbral de fidelidad concreto (por ejemplo, Q4_K_M con KL 0.0256 en Wiki frente a IQ4_NL con 0.1746).
- Integracion en pipelines de terminal o CI: la invocacion `llama-cli -m ... --jinja -c 8192 -ngl 99` y el prompt de quickstart para agentes de codigo permiten lanzar el modelo desde scripts automatizados.
- Generacion de respuestas directas sin traza de razonamiento: activando `{"enable_thinking":false}` se obtienen respuestas inmediatas, util en clasificacion o resumenes de baja latencia.
- Entornos educativos con recursos limitados: las variantes IQ3_M (2.373 GB) o Q2_K (2.325 GB) permiten ejecutar el modelo en equipos con 4 GB de VRAM asumiendo mayor divergencia respecto a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la fidelidad de la cuantizacion frente a BF16, medida como divergencia KL en tres conjuntos (Wiki, Chat, Held):

| Cuantizacion | Tamano (GB) | Wiki KL | Chat KL | Held KL |
|---|---:|---:|---:|---:|
| Q8_0 | 4.951 | 0.0088 | 0.0065 | 0.0081 |
| Q6_K | 4.384 | 0.0082 | 0.0054 | 0.0072 |
| Q5_K_M | 3.356 | 0.0144 | 0.0112 | 0.0138 |
| Q4_K_M | 3.107 | 0.0256 | 0.0168 | 0.0207 |
| Q4_K_S | 3.044 | 0.0295 | 0.0195 | 0.0244 |
| IQ4_XS | 2.983 | 0.0337 | 0.0241 | 0.0291 |
| IQ4_NL | 2.698 | 0.1746 | 0.1169 | 0.1550 |
| Q3_K_M | 2.537 | 0.4323 | 0.2985 | 0.3948 |
| IQ3_S | 2.453 | 0.5101 | 0.3351 | 0.4344 |
| IQ3_M | 2.373 | 0.0994 | 0.0770 | 0.0991 |
| Q2_K | 2.325 | 0.1108 | 0.0863 | 0.1125 |
| IQ3_XXS | 2.311 | 0.7701 | 0.5752 | 0.6903 |
| IQ2_M | 2.216 | 1.4933 | 1.0137 | 1.3026 |
| IQ2_S | 2.164 | 2.1231 | 1.4075 | 1.7320 |
| IQ2_XS | 2.142 | 2.3889 | 1.6652 | 2.0381 |
| IQ2_XXS | 2.085 | 2.5853 | 2.0337 | 2.3568 |
| IQ1_M | 2.020 | 3.2017 | 2.8623 | 2.9301 |
| IQ1_S | 1.981 | 4.3269 | 3.7606 | 3.7337 |

Las variantes marcadas como inferiores a 4.5 bits por peso se destinan a entornos con memoria limitada según la model card.

## Requisitos de hardware

- VRAM estimada: entre 2.0 GB (IQ1_S) y 4.951 GB (Q8_0) solo para los pesos; hay que sumar el proyector multimodal Q8_0 de 0.56 GB si se usa vision o audio.
- GPUs recomendadas: segun la model card cabe en GPUs de 12 GB o mas y en Apple Silicon con hasta 128K de contexto usando Q6_K (4.384 GB) mas el proyector.
- Cabe en consumer GPU: si, en tarjetas con 12 GB o mas (por ejemplo la clase RTX 4070/4080/4090) y en Macs con memoria unificada de 12 GB o mas. Las cuantizaciones Q4 e inferiores reducen la huella por debajo de 3.2 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y otras herramientas compatibles con GGUF; la model card menciona compatibilidad con endpoints.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.
- Comando base indicado por el autor: `llama-cli -m gemma-4-E2B-it-Q4_K_M.gguf --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-GGUF (esta ficha) | 4.65B | hasta 128K | GGUF (18 cuantizaciones) | Apache 2.0 | Proyectores multimodal Q8_0/BF16, imatrix, KL detallado |
| google/gemma-4-E2B-it (modelo base) | 4.65B (metadatos del Hub) | no disponible | safetensors | Apache 2.0 segun esta ficha | Precisión completa; sin cuantizar |
| Otras cuantizaciones comunitarias de Gemma 4 E2B | no disponible | no disponible | GGUF | no disponible | Existen "rival comparisons" en BENCHMARKS.md, pero no se detallan en la informacion disponible |

## Limitaciones y advertencias

- La tabla publicada mide fidelidad respecto a BF16, no calidad absoluta del modelo: una divergencia KL baja no garantiza ausencia de errores factuales.
- Las cuantizaciones por debajo de 2.5 bits (IQ2_M, IQ1_S) muestran KL de 1.0 a 4.3, lo que implica degradacion severa; el autor las restringe a entornos con poca memoria.
- Idiomas declarados: solo ingles y coreano; no hay garantia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a un modelo generativo de 4.65B parametros.
- No se documentan capacidades de tool calling ni agentes; no asumirlas en produccion.
- El modo de razonamiento esta activado por defecto en la plantilla de chat salvo que se pase `enable_thinking: false`; conviene controlarlo para evitar trazas innecesarias.
- Licencia Apache 2.0: uso comercial permitido segun la model card, sin restricciones adicionales indicadas.
- El modelo base no tiene ficha de detalles tecnicos en la informacion disponible: no se puede evaluar contexto efectivo, sesgos ni datos de entrenamiento.
- El tamano del repo (50.7 GB) obliga a descargar solo los ficheros de la cuantizacion deseada, no el repositorio completo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Tensix/Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizacion: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio de Hugging Face)
