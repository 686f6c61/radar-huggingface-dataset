# Xylolabs/Raon-1-nano-GGUF

## Resumen

Raon-1-nano-GGUF es la distribucion en formato GGUF del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje conversacional de aproximadamente 3.130 millones de parametros desarrollado originalmente por KRAFTON. Esta version, publicada por Xylolabs, ofrece los pesos cuantizados en ocho niveles distintos (de Q8_0 a Q2_K) junto con la matriz de importancia (imatrix) empleada durante el proceso de cuantizacion. El objetivo es facilitar el despliegue local del modelo en hardware de consumo mediante llama.cpp.

La particularidad tecnica mas relevante es que estos ficheros se han generado sin el bloque MTP (multi-token prediction) del modelo original, y requieren obligatoriamente un fork especifico de llama.cpp mantenido por KRAFTON (rama `raon-1-nano`). No funcionan con la version upstream de llama.cpp ni con las herramientas estandar del ecosistema (Ollama, LM Studio, vLLM) sin adaptaciones. Ademas, la compilacion debe realizarse con soporte CUDA, ya que la build solo-CPU aborta con una asercion al cargar estos ficheros.

El modelo esta orientado a generacion de texto conversacional, soporta coreano e ingles, y se distribuye bajo licencia Apache 2.0. Su tamano compacto (3.39 GB en Q8_0) y una ventana de contexto declarada de hasta 256K tokens con KV cache en f16 lo hacen atractivo para escenarios de contexto largo en una sola GPU de 24 GB, aunque la dependencia de un fork no estandar limita seriamente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; el bloque MTP se ha eliminado en esta conversion) |
| Parametros totales | 3.130.811.440 (~3,13 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens (segun tabla de hardware del autor, con KV cache en f16) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano en la documentacion proporcionada. La model card de esta conversion unicamente indica que se han convertido los pesos a GGUF eliminando el bloque MTP (multi-token prediction), lo que sugiere que el modelo original incorporaba un cabezal de prediccion multi-token para decodificacion especulativa o aceleracion de inferencia. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El proceso de cuantizacion si esta documentado con detalle: se genero una matriz de importancia (`Raon-1-nano.imatrix`, 5,49 MB) que se aplico a los niveles cuantizados, y se publicaron metricas de divergencia KL y acuerdo top-1 frente a la version BF16 del modelo, lo que permite evaluar la perdida de fidelidad de cada nivel. La innovacion tecnica destacable de esta distribucion es precisamente ese informe de precision por cuantizacion, poco habitual en repositorios GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y respuesta a instrucciones en formato chat (requiere `--jinja` en llama-server para aplicar la plantilla).
- Procesamiento de contextos largos de hasta 256K tokens (segun la tabla de hardware del autor), adecuado para documentos extensos o historiales de conversacion prolongados.
- Soporte de decodificacion con KV cache en f16 para maximizar la ventana de contexto.
- Capacidades de tool calling o function calling: no disponibles en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es exclusivamente text-generation.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en coreano e ingles: el modelo puede gestionar dialogos multi-turno en una unica GPU de 24 GB usando Q8_0, lo que permite desplegar un chatbot privado sin dependencia de APIs externas.
- Procesamiento de documentos largos: con 256K tokens de contexto y KV cache en f16, es viable resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Analisis de historiales de conversacion: util para auditar o clasificar interacciones de atencion al cliente de gran longitud sin truncar el contexto.
- Prototipado e investigacion en NLP coreano: al ser Apache 2.0 y de tamano reducido, sirve como base para experimentos academicos o fine-tuning sobre tareas en coreano.
- Inferencia en estaciones de trabajo con GPU de consumo: el fichero Q4_K_M (2,08 GB) cabe holgadamente en GPUs de 8-12 GB, permitiendo ejecucion local en equipos modestos.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas KL y top-1 por nivel, lo que lo convierte en un caso de estudio para comparar perdida de calidad entre Q2_K y Q8_0.
- Despliegue edge con requisitos de memoria minima: la variante Q2_K (1,58 GB) permite ejecucion en dispositivos con poca VRAM, asumiendo una degradacion notable (top-1 del 73,55%).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente proporciona metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 3,39 GB | 0,001190 | 97,98% | 0,001486 | 98,29% | 0,001247 | 97,53% |
| Q6_K | 2,65 GB | 0,004322 | 95,72% | 0,005693 | 96,55% | 0,004300 | 95,41% |
| Q5_K_M | 2,36 GB | 0,008291 | 94,22% | 0,011795 | 94,72% | 0,007685 | 94,08% |
| Q4_K_M | 2,08 GB | 0,021528 | 91,47% | 0,030931 | 92,49% | 0,018727 | 91,61% |
| Q4_K_S | 2,06 GB | 0,025219 | 90,99% | 0,034254 | 91,86% | 0,021622 | 91,47% |
| IQ4_XS | 1,88 GB | 0,034674 | 89,72% | 0,046046 | 90,35% | 0,030148 | 89,59% |
| Q3_K_M | 1,69 GB | 0,083391 | 84,37% | 0,112255 | 85,00% | 0,075470 | 84,18% |
| Q2_K | 1,58 GB | 0,281645 | 73,55% | 0,348756 | 73,55% | 0,259067 | 72,45% |

## Requisitos de hardware

- VRAM estimada: desde ~1,6 GB (Q2_K) hasta ~3,4 GB (Q8_0) solo para pesos; el KV cache en f16 para 256K tokens anade una huella significativa que depende de la configuracion de atencion del modelo.
- GPU recomendadas por el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256/512 GB unificada), B300 (288 GB).
- Cabe en GPU de consumo: si, desde GPUs de 8-12 GB con Q4_K_M o inferiores; en 24 GB se puede usar Q8_0 con contexto completo.
- Opciones de despliegue: exclusivamente llama.cpp mediante el fork `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358828007d0140d42399705b73bb7a6444b` o posterior), compilado con `-DGGML_CUDA=ON`. No compatible con vLLM, TGI, Ollama ni LM Studio en sus versiones estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota critica: la build solo-CPU aborta con una asercion al cargar estos ficheros, por lo que se requiere GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas que permitan una comparacion rigurosa con alternativas de la misma categoria. A continuacion se comparan unicamente caracteristicas objetivas conocidas:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Raon-1-nano (esta conversion) | ~3,13 B | hasta 256K | ko, en | Apache 2.0 | GGUF (fork propio) |
| Alternativas de ~3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables directos con datos verificables de rendimiento, contexto y licencia.

## Limitaciones y advertencias

- Dependencia de un fork no estandar de llama.cpp: sin la rama `raon-1-nano` de `krafton-ai/llama.cpp`, los ficheros no cargan. Esto rompe la portabilidad habitual del ecosistema GGUF.
- Requiere compilacion con CUDA: la build solo-CPU aborta con una asercion, lo que excluye despliegues en CPU pura.
- El bloque MTP ha sido eliminado en esta conversion, por lo que se pierden las capacidades de prediccion multi-token del modelo original.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de ~3 B, es esperable una tasa superior a la de modelos mayores.
- Sesgos conocidos: no documentados en la model card.
- La cuantizacion Q2_K degrada severamente la fidelidad (top-1 del 73,55% y KL de 0,28), por lo que no es recomendable para produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo base ni sobre el fork requerido.
- No se documentan capacidades de tool calling ni de agente, lo que limita su uso en pipelines automatizados complejos.
- El repositorio tiene 0 likes y una fecha de creacion futura respecto a los estandares habituales, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp (rama `raon-1-nano`)
- Benchmarks completos: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF/blob/main/LICENSE
