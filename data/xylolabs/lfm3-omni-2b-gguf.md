# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario Xylolabs. Se trata de una compilacion de pesos en distintos niveles de cuantizacion (desde IQ1_S de 0,487 GB hasta Q8_0 de 1,846 GB) junto con proyectores multimodales (`mmproj`) para procesar texto, imagenes, audio y video mediante `llama.cpp`.

El modelo resuelve el problema de ejecutar un modelo omnimodal de aproximadamente 1.728 millones de parametros en hardware de consumo, algo inviable con los pesos en BF16. La ficha proporciona metricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, conversacion y texto reservado, lo que permite elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad.

Su relevancia actual radica en que `Q8_0` cabe en una GPU de 8 GB con 32K de contexto, y las variantes de 1 a 2 bits permiten inferencia multimodal en equipos muy limitados. El repositorio acumula 29.341 descargas y usa la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base LiquidAI/LFM3-Omni-2B) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la seccion de hardware para Q8_0; no se detalla si es el maximo) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, MIX-Q2_K, IQ3_S, IQ3_M, MIX-Q3_K_M, MIX-IQ4_XS, IQ4_NL, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (incluye proyectores mmproj en GGUF) |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento propio: los pesos derivan de LiquidAI/LFM3-Omni-2B, del que no se documentan la arquitectura concreta, el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO. La etiqueta `lfm3` y la referencia al paper arXiv:2612.00514 son los unicos indicios sobre el linaje tecnico.

El aporte especifico de esta publicacion es el proceso de cuantizacion: se emplea `imatrix` (matrices de importancia) y una familia de variantes "MIX" (MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, MIX-Q4_K_M) junto con las cuantizaciones estandar de `llama.cpp`. La model card documenta la perdida de fidelidad frente a BF16 con dos metricas (KL y acuerdo top-1) en tres conjuntos: WikiText-2, conversacion y texto reservado. Por ejemplo, `MIX-Q4_K_M` alcanza 0,049 de KL en WikiText-2 y 89,750 % de top-1, mientras que `Q8_0` baja a 0,002278 de KL y 97,799 % de top-1. Tambien se distribuyen proyectores multimodales separados (`mmproj-LFM3-Omni-2B-Q8_0.gguf` y `mmproj-LFM3-Omni-2B-BF16.gguf`) necesarios para el procesamiento de imagen, audio y video.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con `llama.cpp`.
- Comprension de imagenes mediante `llama-mtmd-cli --image` y el proyector mmproj.
- Comprension y transcripcion de audio mediante `llama-mtmd-cli --audio`.
- Procesamiento de video (requiere `llama.cpp` b11960 o superior).
- Capacidad omnimodal en un unico paquete de pesos y proyectores.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Modo texto puro con `--no-mmproj` para evitar cargar el proyector.
- Soporte de tool calling, agentes, razonamiento multi-paso, matematicas y codigo: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion de imagenes en local: con `llama-mtmd-cli --image` y el proyector `mmproj-LFM3-Omni-2B-Q8_0.gguf`, el modelo permite generar descripciones de fotografias en una GPU de 8 GB, sin depender de APIs externas.
- Transcripcion de audio en equipos modestos: la variante `Q4_K_M` (1,071 GB) permite transcribir ficheros de audio con `llama-mtmd-cli --audio` en hardware de consumo, util para pipelines de actas o subtitulado.
- Analisis de video en entornos sin nube: con `llama.cpp` b11960 es posible procesar clips cortos localmente, lo que resulta adecuado para revision de contenido en entornos con requisitos de privacidad.
- Chat conversacional con contexto largo: con 32K de contexto y `Q8_0` en una GPU de 8 GB, se pueden mantener conversaciones multi-turno con historial extenso.
- Prototipado rapido de aplicaciones multimodales: los 18 niveles de cuantizacion permiten empezar con `IQ2_M` (0,671 GB) en CPU y escalar a `Q8_0` cuando se dispone de GPU, sin cambiar de codigo.
- Inferencia en CPU o portatiles sin GPU: las variantes IQ1_S (0,487 GB) e IQ1_M (0,519 GB) permiten ejecutar el modelo en memoria de sistema, a costa de una fidelidad de solo 40,333 % y 47,132 % de top-1 en WikiText-2 respectivamente.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas por el autor sirven para elegir el nivel de cuantizacion optimo para un caso concreto antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La ficha solo aporta metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 0,487 GB | 2,051563 | 40,333 % | 1,829930 | 49,196 % | 2,498844 | 33,029 % |
| IQ1_M | 0,519 GB | 1,554722 | 47,132 % | 1,385596 | 54,951 % | 1,870710 | 41,784 % |
| IQ2_XXS | 0,572 GB | 1,119619 | 55,039 % | 0,806592 | 66,500 % | 1,116875 | 54,588 % |
| IQ2_XS | 0,616 GB | 0,836131 | 60,299 % | 0,610352 | 70,451 % | 0,787551 | 61,275 % |
| IQ2_S | 0,628 GB | 0,722354 | 63,471 % | 0,520628 | 73,304 % | 0,659169 | 64,098 % |
| IQ2_M | 0,671 GB | 0,557730 | 67,515 % | 0,416430 | 75,716 % | 0,503604 | 67,892 % |
| IQ3_XXS | 0,750 GB | 0,418847 | 71,515 % | 0,269015 | 80,402 % | 0,348792 | 72,755 % |
| MIX-Q2_K | 0,750 GB | 0,416730 | 71,574 % | 0,266619 | 79,157 % | 0,348904 | 72,824 % |
| IQ3_S | 0,855 GB | 0,271185 | 76,701 % | 0,177828 | 83,588 % | 0,221168 | 78,412 % |
| IQ3_M | 0,869 GB | 0,239733 | 77,926 % | 0,144214 | 85,255 % | 0,195874 | 79,971 % |
| MIX-Q3_K_M | 0,873 GB | 0,151519 | 81,779 % | 0,091064 | 86,951 % | 0,130535 | 82,961 % |
| MIX-IQ4_XS | 0,972 GB | 0,075819 | 86,794 % | 0,051856 | 90,324 % | 0,066053 | 87,294 % |
| IQ4_NL | 1,049 GB | 0,102971 | 85,132 % | 0,061573 | 90,382 % | 0,076592 | 86,814 % |
| Q4_K_S | 1,056 GB | 0,072354 | 87,490 % | 0,043615 | 91,225 % | 0,060388 | 88,029 % |
| MIX-Q4_K_M | 1,071 GB | 0,049280 | 89,750 % | 0,031278 | 92,667 % | 0,041281 | 90,333 % |
| Q5_K_M | 1,259 GB | 0,021820 | 92,902 % | 0,013519 | 95,235 % | 0,015880 | 93,951 % |
| Q6_K | 1,428 GB | 0,008062 | 95,863 % | 0,005255 | 96,971 % | 0,007575 | 95,941 % |
| Q8_0 | 1,846 GB | 0,002278 | 97,799 % | 0,001543 | 98,431 % | 0,002056 | 97,833 % |

## Requisitos de hardware

- VRAM estimada: los pesos van de 0,487 GB (IQ1_S) a 1,846 GB (Q8_0); hay que sumar la memoria del proyector multimodal y la cache KV para el contexto deseado.
- La model card indica explicitamente que `Q8_0` cabe en una GPU de 8 GB con contexto de 32K.
- Las variantes de 1 a 2 bits permiten ejecucion en CPU o en portatiles sin GPU dedicada, a cambio de una degradacion significativa de la fidelidad (KL de 2,05 en IQ1_S frente a BF16).
- Despliegue: `llama.cpp` b11941 para texto, imagen y audio; b11960 para video. Se distribuyen `mmproj` en Q8_0 y BF16.
- vLLM, Ollama, TGI, latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-GGUF | 1,7288 mil millones | 32K | GGUF + mmproj | LFM Open License v1.0 | 18 niveles de cuantizacion, multimodal (texto, imagen, audio, video) |
| LiquidAI/LFM3-Omni-2B | no disponible | no disponible | safetensors (no disponible como dato) | no disponible | Modelo base en BF16 del que deriva esta cuantizacion |
| Otras alternativas de ~2B multimodales | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks de tareas para comparar el rendimiento frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones de 1 a 3 bits presentan una perdida de fidelidad notable: IQ1_S solo alcanza 40,333 % de top-1 en WikiText-2 y 33,029 % en texto reservado frente a BF16.
- El modelo base presenta las limitaciones propias de un modelo de ~1,7B parametros; no hay evaluaciones de tareas publicadas en esta ficha para dimensionarlas.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza el comportamiento en castellano.
- La licencia es LFM Open License v1.0 (etiquetada como "other"), con ficheros LICENSE y NOTICE; las restricciones concretas de uso comercial no se detallan en la informacion proporcionada y deben consultarse en esos ficheros.
- El repo ocupa 17,7 GB porque contiene los 18 niveles de cuantizacion y los dos proyectores; conviene descargar solo la variante necesaria.
- El soporte de video exige una version especifica de `llama.cpp` (b11960), superior a la requerida para texto, imagen y audio (b11941).
- La ficha no indica datos sobre seguridad, contenido danino o moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm3-omni-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Paper referenciado en los tags: arXiv:2612.00514
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- API de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/talk
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
