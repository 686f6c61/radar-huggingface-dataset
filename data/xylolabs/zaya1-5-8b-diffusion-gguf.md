# Xylolabs/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs para su uso con llama.cpp en inferencia autorregresiva. El modelo base tiene 8.840.069.624 parametros y, segun las etiquetas del repositorio, emplea una arquitectura de mezcla de expertos (MoE). La cuantizacion se ha realizado con OBS/GPTQ y calibracion imatrix, generando un rango de cuantizaciones que va desde Q8_0 (9,527 GB) hasta Q3_K_S (4,168 GB).

La relevancia de esta ficha radica en que el autor publica una tabla detallada de degradacion de precision frente al modelo BF16, medida en KL divergence sobre WikiText-2, conversacion y texto reservado, ademas de una comprobacion de respuestas correctas. Esto permite elegir la cuantizacion adecuada en funcion del presupuesto de memoria y de la tolerancia a la perdida de calidad. Las cabezas de borrador de difusion del modelo original (draft-heads.safetensors) no se incluyen, ya que llama.cpp no las utiliza.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial con las obligaciones habituales de atribucion y aviso de cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion del autor se realizo con contexto 512) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S (metodo OBS/GPTQ con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base, Zyphra/ZAYA1.5-8B-Diffusion, es un modelo de lenguaje de 8.840.069.624 parametros etiquetado como MoE. La informacion disponible no detalla el numero de expertos, los parametros activos por token, la longitud de contexto nativa ni la composicion del dataset de entrenamiento. El sufijo "Diffusion" del nombre indica que el modelo original incorpora cabezas de borrador de difusion (draft-heads.safetensors), que Xylolabs omite en esta conversion porque llama.cpp no las consume; por tanto, esta version GGUF funciona como un modelo autorregresivo convencional.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: OBS/GPTQ aplicado con calibracion imatrix para llama.cpp, con evaluacion sistematica de la divergencia KL frente a BF16 en tres dominios (WikiText-2, chat y texto reservado) sobre una NVIDIA H200 con llama.cpp (commit a96a04d, -ngl 99, contexto 512). No se dispone de informacion sobre RLHF, DPO u otras etapas de alineamiento del modelo base.

## Capacidades

- Generacion de texto en modo conversacional, segun las etiquetas del repositorio ("conversational", "text-generation").
- Inferencia autorregresiva mediante llama.cpp; compatible con endpoints (etiqueta "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento (etiquetas think).
- Capacidades multilingues: no disponibles.
- Capacidades de codigo y matematicas: no disponibles.

## Casos de uso

- Ejecucion local en equipos de desarrollo: con cuantizaciones Q4_K_M (5,612 GB) o Q5_K_M (6,470 GB), el modelo cabe en GPU de consumo con 8 GB o 12 GB de VRAM, permitiendo prototipar aplicaciones de chat sin depender de la nube.
- Asistentes conversacionales autoalojados: la etiqueta "conversational" y la disponibilidad en GGUF permiten desplegar un asistente en infraestructura propia con llama.cpp u Ollama, manteniendo los datos en local.
- Evaluacion de compromiso precision/memoria: la tabla de KL divergence por cuantizacion permite a un equipo elegir el punto de operacion (por ejemplo, Q6_K con KL medio de 0,0609 frente a Q4_K_M con 0,2170) segun el hardware disponible.
- Servicio de generacion de texto en CPU o GPU mixta: llama.cpp con descarga de capas a GPU (-ngl) permite ejecutar el modelo en servidores sin GPU dedicada usando cuantizaciones Q3 o Q4, aunque con mayor degradacion (KL medio de 0,7978 en Q3_K_M).
- Integracion en pipelines de CI para pruebas de regresion de calidad: las metricas publicadas (KL y top-1 agreement) sirven como referencia para validar conversiones propias o cambios de cuantizacion.
- Investigacion sobre cuantizacion de modelos MoE: el repositorio incluye BENCHMARKS.md, accuracy-by-size.csv y MANIFEST, utiles como caso de estudio reproducible de OBS/GPTQ con imatrix.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la divergencia KL frente a BF16 y la coincidencia top-1 en llama.cpp sobre NVIDIA H200 (contexto 512). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | BPW | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q8_0 | 9,527 GB | 8,62 | 0,0583 | 0,0492 | 0,0335 | 0,0470 | 91,00% | 19/33 + 5/7 |
| Q6_K | 7,389 GB | 6,69 | 0,0793 | 0,0534 | 0,0500 | 0,0609 | 88,78% | 19/33 + 5/7 |
| Q5_K_M | 6,470 GB | 5,85 | 0,1411 | 0,1037 | 0,0829 | 0,1093 | 84,13% | 19/33 + 6/7 |
| Q5_K_S | 6,289 GB | 5,69 | 0,1815 | 0,1474 | 0,0926 | 0,1405 | 82,44% | 19/33 + 6/7 |
| Q4_K_M | 5,612 GB | 5,08 | 0,2996 | 0,1517 | 0,1998 | 0,2170 | 79,11% | 18/33 + 5/7 |
| Q4_K_S | 5,307 GB | 4,80 | 0,5491 | 0,1915 | 0,2033 | 0,3146 | 76,93% | 18/33 + 7/7 |
| IQ4_XS | 5,055 GB | 4,57 | 0,8537 | 0,2889 | 0,2377 | 0,4601 | 74,34% | 19/33 + 5/7 |
| Q3_K_L | 4,877 GB | 4,41 | 0,8848 | 0,3114 | 0,2440 | 0,4801 | 73,27% | 19/33 + 6/7 |
| Q3_K_M | 4,553 GB | 4,12 | 1,0430 | 0,7276 | 0,6228 | 0,7978 | 68,35% | 21/33 + 7/7 |
| Q3_K_S | 4,168 GB | 3,77 | 1,1063 | 1,0650 | 0,6485 | 0,9399 | 63,85% | 20/33 + 6/7 |

Las cuantizaciones por debajo de 4,5 bpw se evaluaron tambien frente a la linea base de respuestas BF16 (19/33 + 6/7), ademas de la divergencia KL.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo de cuantizacion mas la cache KV y el overhead de llama.cpp. Q8_0 ocupa 9,527 GB; Q6_K, 7,389 GB; Q4_K_M, 5,612 GB; Q3_K_S, 4,168 GB.
- GPU recomendadas: el autor midio con NVIDIA H200, pero el modelo cabe en GPU de consumo en cuantizaciones Q4 y Q5.
- Cabe en GPU de consumo: si. Q4_K_M (5,612 GB) es adecuado para GPU de 8 GB; Q6_K (7,389 GB) para GPU de 12 GB; Q8_0 (9,527 GB) requiere 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. El repositorio incluye el comando: `llama-cli -hf Xylolabs/ZAYA1.5-8B-Diffusion-GGUF:Q4_K_M -ngl 99 -p "..."`.
- Latencia y throughput estimados: no disponibles. La evaluacion publicada se realizo con contexto 512 en H200, pero no se reportan tokens por segundo.
- Existe una version hermana en NVFP4: Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4, orientada a hardware NVIDIA con soporte NVFP4.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks estandar del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no esta disponible. A nivel de formato y disponibilidad, la alternativa directa es el modelo original en safetensors (Zyphra/ZAYA1.5-8B-Diffusion), que conserva las cabezas de difusion y el peso completo en BF16, frente a esta version GGUF cuantizada, orientada a llama.cpp y con menor huella de memoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Uso principal |
|---|---|---|---|---|---|
| Xylolabs/ZAYA1.5-8B-Diffusion-GGUF | 8,84 B (MoE) | no disponible | Apache 2.0 | GGUF | llama.cpp, inferencia local |
| Zyphra/ZAYA1.5-8B-Diffusion | 8,84 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base, incluye draft-heads de difusion |
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | 8,84 B (MoE) | no disponible | Apache 2.0 | NVFP4 | Hardware NVIDIA con NVFP4 |

## Limitaciones y advertencias

- Degradacion de calidad en cuantizaciones bajas: por debajo de 4,5 bpw el KL medio supera 0,46 y el top-1 cae por debajo del 75%; Q3_K_S alcanza un KL medio de 0,9399 y un top-1 del 63,85%, lo que supone una perdida sustancial frente a BF16.
- La evaluacion de precision se realizo con contexto 512; el comportamiento con contextos largos no esta documentado.
- La longitud de contexto nativa del modelo base no se indica en la informacion disponible.
- Las cabezas de borrador de difusion del modelo base no se incluyen, por lo que no se puede usar el modo de difusion en esta version.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card; aplican las advertencias habituales de modelos de lenguaje sin datos de alineamiento documentados.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion, inclusion del aviso de licencia y notificacion de cambios; consultar LICENSE y NOTICE del repositorio.
- El repositorio tiene 59,3 GB porque incluye todas las cuantizaciones; descargar solo el archivo de la variante elegida.
- No se dispone de informacion sobre soporte de tool calling ni de capacidades de agentes, relevantes si se planea integrar en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Version NVFP4: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Documentacion de benchmarks del repositorio: BENCHMARKS.md (en el repositorio Hugging Face)
- Datos de precision por tamano: accuracy-by-size.csv (en el repositorio Hugging Face)
- Manifiesto del repositorio: MANIFEST (en el repositorio Hugging Face)
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
