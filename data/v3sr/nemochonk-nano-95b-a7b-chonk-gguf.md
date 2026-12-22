# V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-chonk-GGUF es una cuantizacion en formato GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario V3sr. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token (segun la nomenclatura A7B del identificador), disenado para generacion de texto conversacional y tareas de codigo.

La relevancia de esta publicacion reside en que ofrece versiones cuantizadas (Q8_0-MXFP4, Q6_K-MXFP4 y una variante DualBank IQ3_S) optimizadas para el runtime chonk.cpp v2.0, un reemplazo compatible con llama.cpp que reparte la carga entre GPU de consumo y RAM del host. El autor reporta velocidades de decodificacion de hasta 218,53 tok/s en frio y 623,40 tok/s en caliente sobre una RTX 5090, y throughput agregado de 733,5 tok/s con 32 peticiones concurrentes, lo que permite ejecutar modelos de ~95B en GPUs de 12 a 32 GB de VRAM.

La licencia es la mistral-5-ecosystem-open-weight-license, una licencia "other" con condiciones especificas que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; inferida de los tags `moe` y de la nomenclatura A7B |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (segun el sufijo A7B del identificador; no se detalla en la model card) |
| Longitud de contexto | Hasta 32.768 tokens en los benchmarks de prefill (PP32K); el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | Q8_0-MXFP4, Q6_K-MXFP4, Q6K-F16p-DualBank-H128-IQ3_S-im256, y un draft MTP en Q3Kout-Q2Kexp |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Los metadatos del Hub y los tags indican que se trata de un modelo MoE (tag `moe`, sufijo A7B) con 95.192.439.439 parametros totales, del cual esta publicacion es una cuantizacion (`base_model_relation: quantized`) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en la cuantizacion y el runtime: el autor proporciona variantes con cuantizacion mixta MXFP4 y una variante DualBank con KLD medido frente a BF16-MXFP4 (0,00211 para Q8_0-MXFP4 y 0,00475 para Q6_K-MXFP4). Ademas, incluye un draft MTP (Multi-Token Prediction) opcional de 1.928.586.464 bytes para decodificacion especulativa, que acelera la generacion en el runtime chonk.cpp v2.0. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational` y pipeline `text-generation`).
- Razonamiento y generacion de codigo: los benchmarks del autor se basan en tareas de Python y agentes de codigo.
- Soporte de vision: la model card indica que para vision debe usarse el projector de ggml-org (`mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`) ejecutando el encoder en CPU con `--mmproj FILE --no-mmproj-offload`.
- Decodificacion especulativa mediante un draft MTP opcional.
- Ejecucion concurrente multi-peticion: el runtime soporta hasta 32 slots simultaneos (`-np 32`) con contexto de 512 tokens por slot.
- Capacidades de agente: el ejemplo `chonk_swarm_demo.py` ejecuta codigo Python generado por el modelo en un escenario de ocho agentes de codificacion en paralelo.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion con agentes: el modelo puede ejecutarse con ocho agentes de codificacion en paralelo sobre una sola RTX 5090 (el autor reporta 8/8 tareas correctas y una mejora de 2,33x frente a ejecucion serial), lo que lo hace adecuado para pipelines de generacion y revision de codigo.
- Asistente conversacional de contexto largo: con hasta 32.768 tokens de prefill medidos y 16.384 tokens de contexto configurados en los benchmarks, puede gestionar conversaciones multi-turno extensas o analisis de documentos largos.
- Servicio de inferencia multi-usuario: con 32 peticiones concurrentes alcanza 733,5 tok/s agregados en RTX 5090 y 443,8 tok/s en RTX 4090, por lo que es viable para servir a varios usuarios desde una unica GPU de consumo.
- Despliegue en hardware modesto: la tabla de configuraciones CUDA muestra que cabe en una RTX 3060 de 12 GB (con 251,73 GiB de RAM de host) o una RTX A4000 de 16 GB, lo que permite ejecutar un modelo de ~95B en equipos de gama media.
- Analisis de imagen con el projector multimodal: usando el mmproj de ggml-org con el encoder en CPU, el modelo puede procesar entradas visuales junto con texto.
- Prototipado e investigacion de MoE en local: las variantes cuantizadas con KLD medido permiten evaluar el impacto de la cuantizacion en calidad (0,00211 KLD para Q8_0-MXFP4) sin necesidad de infraestructura de datacenter.
- Automatizacion de tareas de codigo en lote: el draft MTP y la especulacion por n-gramas de sesion permiten decodificacion rapida en cargas repetitivas (hasta 623,40 tok/s en caliente en RTX 5090).

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento (no de calidad tipo MMLU o HumanEval). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

Rendimiento de decodificacion por GPU (tok/s, excluyendo prefill; Linux, 41 tokens de entrada / 256 de salida, temperatura 0):

| RTX | Frio | Caliente | Diverso 4K | Repetido 4K | PP4K | PP32K |
|---|---|---|---|---|---|---|
| 5090 | 218,53 | 623,40 | 501,28 | 550,06 | 2.879 | 3.852 |
| 4090 | 112,92 | 236,85 | 184,37 | 278,98 | 1.652 | 2.565 |
| 3090 | 102,64 | 216,71 | 172,57 | 254,08 | 1.128 | 2.081 |
| A4000 | 40,34 | 67,29 | 52,30 | 55,18 | 1.175 | 1.198 |
| 3060 | 14,94 | 28,11 | 19,95 | 20,34 | 374 | 384 |

Throughput agregado con peticiones concurrentes (Q8_0-MXFP4, sin draft, temperatura 0, tok/s totales de salida):

| RTX | -np 1 | -np 2 | -np 4 | -np 8 | -np 16 | -np 32 |
|---|---|---|---|---|---|---|
| 5090 | 118,89 | 191,57 | 276,66 | 467,10 | 656,16 | 733,52 |
| 4090 | 60,94 | 87,55 | 140,78 | 186,89 | 336,33 | 443,76 |
| 3090 | 56,74 | 90,49 | 136,26 | 215,21 | 313,61 | 431,81 |

A ocho peticiones, la A4000 de 16 GB entrega 103,93 tok/s y la 3060 de 12 GB entrega 33,93 tok/s. Metricas de calidad de cuantizacion reportadas: 0,00211 KLD para Q8_0-MXFP4 frente a BF16-MXFP4, 0,00475 KLD para Q6_K-MXFP4 y 0,030447 KLD para la variante DualBank IQ3_S frente a Q6_K-MXFP4.

## Requisitos de hardware

- VRAM pico por GPU (contexto 16.384, draft MTP, backend CUDA): RTX 3060 12 GB con 10.019 MiB; RTX A4000 16 GB con 12.967 MiB; RTX 3090 24 GB con 21.672 MiB; RTX 4090 24 GB con 21.626 MiB; RTX 5090 32 GB con 30.100 MiB.
- RAM de host: el runtime reparte pesos entre GPU y RAM del host; las configuraciones del autor usan desde 123,47 GiB (RTX 5090) hasta 2.003,89 GiB (RTX A4000) de capacidad instalada reportada.
- Tamano de los ficheros: Q8_0-MXFP4 ocupa 53.382.838.528 bytes (~49,7 GiB), Q6_K-MXFP4 ocupa 52.189.010.176 bytes (~48,6 GiB), la variante DualBank IQ3_S ocupa 45.505.748.960 bytes (42,38 GiB) y el draft MTP ocupa 1.928.586.464 bytes.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX A4000 16 GB, RTX 3090 y 4090 de 24 GB, y RTX 5090 de 32 GB, siempre con RAM de host suficiente.
- Opciones de despliegue: el autor recomienda chonk.cpp v2.0.0 (reemplazo compatible con llama.cpp); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks; el ejemplo de arranque usa `-c 8192 -np 1` con el draft MTP.
- Para vision, el encoder del projector debe ejecutarse en CPU con `--mmproj FILE --no-mmproj-offload`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia comparable es el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, del cual esta publicacion es una cuantizacion GGUF con las mismas dimensiones (95.192.439.439 parametros). El autor enlaza tambien su propia publicacion V3sr/Qwen4-35B-A3B-chonk-GGUF como alternativa del mismo runtime, pero no se proporcionan datos comparativos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-chonk-GGUF | 95.192.439.439 (A7B) | hasta 32K en benchmarks | mistral-5-ecosystem-open-weight-license | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.192.439.439 (A7B) | no disponible | no disponible | no disponible |
| V3sr/Qwen4-35B-A3B-chonk-GGUF | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad; los benchmarks del autor miden velocidad, no correccion de las respuestas (el propio autor indica que no califico las respuestas en la prueba de concurrencia).
- Limitaciones de contexto o idioma: el campo de idiomas del Hub esta vacio; no hay informacion sobre cobertura multilingue. El contexto maximo verificado en benchmarks es de 32.768 tokens de prefill.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es una licencia "other" con condiciones especificas; debe revisarse el fichero LICENSE.md antes de cualquier uso comercial.
- El ejemplo swarm ejecuta codigo Python generado por el modelo y el autor advierte explicitamente de que no es un sandbox: debe usarse en un entorno desechable sin secretos.
- Los benchmarks se realizaron en Linux con CUDA; el autor advierte de que Windows WDDM y el muestreo con temperatura mayor que 0 pueden alterar las tasas de decodificacion.
- El modelo base es una version "Preview", lo que puede implicar cambios o inestabilidad en versiones posteriores.
- La variante de vision requiere un projector externo de ggml-org y ejecutar el encoder en CPU, lo que anade latencia.

## Enlaces

- Hugging Face: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
- Inventario de ficheros: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF/tree/main
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Quickstart e instaladores: https://github.com/V3sr/chonk.cpp#quickstart
- Benchmarks completos: https://github.com/V3sr/chonk.cpp/blob/main/docs/BENCHMARKS.md
- Release chonk.cpp v2.0.0: https://github.com/V3sr/chonk.cpp/releases/tag/v2.0.0
- Ejemplo swarm: https://github.com/V3sr/chonk.cpp/blob/v2.0.0/examples/chonk_swarm_demo.py
- Publicacion Qwen4-35B-A3B: https://huggingface.co/V3sr/Qwen4-35B-A3B-chonk-GGUF
- Projector de vision ggml-org: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf
