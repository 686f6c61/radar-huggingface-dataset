# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen
Xylolabs/LFM3-Omni-2B-GGUF es la cuantizacion en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por el usuario Xylolabs el 4 de diciembre de 2026. El objetivo del repositorio es ofrecer el modelo base en pesos GGUF cuantizados listos para su uso en llama.cpp, tanto para generacion de texto pura como para tareas multimodales (imagen, audio y video) mediante ficheros proyector mmproj en formato Q8_0 y BF16.

El modelo base cuenta con 1.728.801.600 parametros y esta disenado para conversacion y procesamiento multimodal en local. Este repo es relevante porque permite ejecutar un modelo Omni de algo menos de 2B en hardware de consumo; el autor indica que la cuantizacion Q8_0 cabe en una GPU de 8 GB con contexto de 32K. El repositorio ocupa 17,7 GB y acumula 34.605 descargas en el momento de la consulta.

La arquitectura detallada del modelo base y su procedimiento de entrenamiento no se documentan en la model card de esta cuantizacion: solo se enlaza al modelo original y al paper arxiv:2612.00514.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base multimodal, referencia arxiv:2612.00514) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | 32K referenciada para Q8_0 en GPU de 8 GB; contexto maximo del base no indicado |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL, Q4_K_S, Q5_K_M, Q6_K, Q8_0, MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, MIX-Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (tag `license:other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF; proyectores multimodales `mmproj-LFM3-Omni-2B-Q8_0.gguf` y `mmproj-LFM3-Omni-2B-BF16.gguf` |

## Arquitectura y entrenamiento
La model card de la cuantizacion no describe la arquitectura interna del modelo base ni los datos de entrenamiento, el numero de tokens o la existencia de RLHF/DPO. Se identifica que el modelo es multimodal (texto, imagen, audio y video), con un modelo de lenguaje y proyectores separados (`mmproj`) que exponen las modalidades a traves de llama.cpp (`llama-mtmd-cli`). El autor referencia el paper arxiv:2612.00514 para el modelo original, pero no se aportan detalles de arquitectura en la informacion disponible.

Como innovacion tecnica del proceso de cuantizacion, la model card incluye uso explicitamente indicado de `imatrix` y metodos propietarios "MIX" con cuantizaciones mixtas (MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, MIX-Q4_K_M). El autor proporciona tablas de fidelidad frente al BF16 del base usando divergencia KL y tasa top-1 en WikiText-2, chat y texto reservado: por ejemplo, Q8_0 alcanza KL 0,00228 en WikiText-2 con 97,80 % de top-1, y MIX-Q4_K_M KL 0,04928 con 89,75 % de top-1, mientras que IQ1_S cae a KL 2,05156 con 40,33 % de top-1. Otra innovacion es la generacion de pesos con distintos presets MIX que mejoran la fidelidad respecto a las cuantizaciones IQ/K estandar al mismo tamano (por ejemplo, MIX-Q3_K_M de 0,87 GB con KL 0,15152 frente a IQ3_M de 0,87 GB con KL 0,23973).

## Capacidades
- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento de imagen mediante `--image` en `llama-mtmd-cli`, con capacidades de descripcion de imagenes segun el ejemplo de la card.
- Procesamiento de audio mediante `--audio`, con transcripcion como ejemplo en la card (requiere llama.cpp b11941 o posterior).
- Procesamiento de video (requiere llama.cpp b11960 o posterior).
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del Hub).
- Integracion con agentes de programacion mediante prompt predefinido de la card.
- Capacidades multilingues: no disponible.

## Casos de uso
- Asistencia conversacional local: el modelo se ejecuta con `llama-cli -hf Xylolabs/LFM3-Omni-2B-GGUF:Q8_0` y puede mantener dialogo de varios turnos. El contexto de 32K permite conversaciones largas en hardware de consumo (GPU de 8 GB).
- Transcripcion de audio en local: con `llama-mtmd-cli --audio test-2.mp3 -p "Transcribe the audio."`, util para notas de voz o grabaciones que no deberian salir a servicios en la nube.
- Descripcion y etiquetado automatico de imagenes: integrable en pipelines de gestion documental o clasificacion de medios mediante `--image`, con fidelidad cercana al BF16 si se usa Q8_0 (KL 0,00228 en WikiText-2) o Q6_K.
- Analisis de video en entornos sin acceso a APIs externas: con llama.cpp b11960, util para resumen de clips, deteccion de eventos o revision de material audiovisual a nivel local.
- Despliegue embebido o en equipos con poca memoria: las variantes IQ1_S (0,49 GB) o IQ2_S (0,63 GB) permiten instalar el modelo en portatiles o single-board computers, aceptando perdidas controladas de fidelidad (KL 2,05 e 0,72 respectivamente).
- Prototipado de agentes con herramientas locales de programacion: el prompt de agentes de la card facilita la automatizacion de la instalacion con `llama.cpp`, lo que acelera la puesta en marcha en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: el repositorio publica tablas de KL y top-1 que permiten a los equipos seleccionar el compromiso optimo tamano-fidelidad para su caso de uso.

## Benchmarks y rendimiento
La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye metricas de fidelidad frente al BF16 del modelo base (divergencia KL y tasa top-1 en WikiText-2, chat y texto reservado) para cada cuantizacion:

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL chat | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 0,49 GB | 2,05156 | 40,33 % | 1,82993 | 49,20 % | 2,49884 | 33,03 % |
| IQ2_S | 0,63 GB | 0,72235 | 63,47 % | 0,52063 | 73,30 % | 0,65917 | 64,10 % |
| IQ3_M | 0,87 GB | 0,23973 | 77,93 % | 0,14421 | 85,26 % | 0,19587 | 79,97 % |
| MIX-Q4_K_M | 1,07 GB | 0,04928 | 89,75 % | 0,03128 | 92,67 % | 0,04128 | 90,33 % |
| Q5_K_M | 1,26 GB | 0,02182 | 92,90 % | 0,01352 | 95,24 % | 0,01588 | 93,95 % |
| Q6_K | 1,43 GB | 0,00806 | 95,86 % | 0,00526 | 96,97 % | 0,00758 | 95,94 % |
| Q8_0 | 1,85 GB | 0,00228 | 97,80 % | 0,00154 | 98,43 % | 0,00206 | 97,83 % |

Tabla completa disponible en BENCHMARKS.md del repositorio. No se proporcionan comparativas de rendimiento con modelos similares.

## Requisitos de hardware
- VRAM estimada: Q8_0 (1,85 GB de pesos) cabe en una GPU de 8 GB con contexto de 32K segun el autor. Las variantes IQ1_S a Q4_K_M (0,49 a 1,07 GB) pueden ejecutarse en GPUs de 4 GB o menos dependiendo del contexto y del proyector multimodal.
- GPUs recomendadas: no especificadas. Por tamano de pesos, caben en RTX 3060/4070/4090; tambien en A100/H100 sin aprovechamiento de capacidad. El proyector `mmproj` anade memoria adicional (tamano no indicado).
- Cabe en consumer GPU: si, Q8_0 cabe en 8 GB con contexto de 32K; cuantizaciones menores caben en GPUs de gama de entrada.
- Opciones de despliegue: llama.cpp (version b11941 para texto, imagen y audio; b11960 para video). Tambien es compatible con endpoints del Hub (`endpoints_compatible`). Integracion con Ollama, vLLM o TGI: no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato principal | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-GGUF | 1,73B | 32K (referencia para Q8_0) | LFM Open License v1.0 | GGUF (cuantizaciones IQ/Q/MIX) | Hugging Face, llama.cpp |
| LiquidAI/LFM3-Omni-2B | ~1,73B | no disponible | LFM Open License v1.0 | BF16 (modelo base) | Hugging Face |
| LiquidAI/LFM3-1.7B | ~1,7B (referido en la card) | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de comparativa de rendimiento (benchmarks) frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) presentan perdidas muy altas de fidelidad frente al BF16 (KL 2,05 y top-1 40,33 % en WikiText-2 para IQ1_S), por lo que no son adecuadas para tareas sensibles a la calidad.
- La model card no especifica idiomas soportados; no se garantiza cobertura multilingue solida ni comportamiento fiable en castellano.
- Riesgo de alucinacion no documentado en la informacion proporcionada; aplica el riesgo habitual en modelos de este tamano.
- La licencia no es estandar: LFM Open License v1.0 puede imponer restricciones de uso comercial y de redistribucion; revisar LICENSE y NOTICE antes de produccion.
- Para video, la card advierte que se necesita llama.cpp b11960 o posterior; versiones anteriores no funcionan con video.
- La disponibilidad de opciones multimodales depende de los proyectores `mmproj` y de `llama-mtmd-cli`; no hay garantia de soporte en Ollama, vLLM o TGI.
- El tamano del repo (17,7 GB) se debe a la multiplicidad de cuantizaciones; descargar solo la variante necesaria.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Llama.cpp: https://github.com/ggml-org/llama.cpp
- Release llama.cpp b11960 (video): https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Guia de ejecucion del modelo zoo: https://modelzoo.xylolabs.com/lfm3-omni-2b-gguf/
- Repositorio Tensix/BFP-GPTQ (assets del banner): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado: https://arxiv.org/abs/2612.00514
- Consola de API de Liquid: https://console.liquid.ai/dashboard
- Playground de Liquid: https://playground.liquid.ai/talk
- Documentacion de Liquid: https://docs.liquid.ai/lfm/getting-started/welcome
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Repositorio de la cuantizacion (BENCHMARKS.md, LICENSE, NOTICE): https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF/tree/main
