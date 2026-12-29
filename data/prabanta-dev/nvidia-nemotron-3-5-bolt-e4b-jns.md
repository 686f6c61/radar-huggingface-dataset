# prabanta-dev/NVIDIA-Nemotron-3.5-Bolt-E4B-JNS

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-JNS es una conversion al formato JNS del modelo NVIDIA-Nemotron-3.5-Bolt-E4B, un modelo de generacion de texto de NVIDIA obtenido mediante post-entrenamiento sobre Gemma-4-E4B-it de Google. La conversion la realiza el proyecto Janas (prabanta-dev) para su motor de inferencia Janas-LLM, escrito en C y orientado a equipos de sobremesa y portatiles sin GPU dedicada. El archivo resultante se lee unicamente con Janas-LLM.

El modelo parte de una cuantizacion UD-Q4_K_XL generada por unsloth a partir del checkpoint BF16 original, con 7,5B parametros y arquitectura `gemma4` (transformer con tabla por capa). El repositorio ocupa 5,1 GB, de los cuales 3,8 GB permanecen en memoria durante la inferencia. El autor reporta en un portatil con Intel Core Ultra 9 185H y 32 GB de RAM una velocidad de lectura de prompt de 243 tok/s y de generacion de 18,9 tok/s, frente a 160 y 13,9 tok/s con llama.cpp en la misma maquina.

Es relevante porque demuestra un flujo de conversion reproducible desde GGUF a un formato propio para inferencia en CPU y NPU, con verificacion de equivalencia de logits frente a llama.cpp (200 de 200 posiciones identicas). No obstante, el modelo es una copia cuantizada de terceros, no un desarrollo original del autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (transformer con tabla por capa) |
| Parametros totales | 7,5B (segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de unsloth, convertido a JNS); 3,8 GB residentes en memoria |
| Idiomas soportados | no disponible (la model card menciona pruebas con prosa en italiano) |
| Licencia | OpenMDW License Agreement 1.1 (modelo NVIDIA); base Gemma-4-E4B-it bajo Apache 2.0; motor Janas bajo GPL-3.0-or-later |
| Formato de pesos | JNS (formato propio de Janas-LLM, archivo `nemotron-3.5-bolt-e4b-udq4kxl.jns`, 5,06 GB) |

## Arquitectura y entrenamiento

La arquitectura es `gemma4`, una familia de transformers con una tabla por capa, segun indica la model card. El modelo original fue post-entrenado por NVIDIA a partir de Gemma-4-E4B-it de Google, pero la ficha no detalla el dataset, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. El checkpoint de referencia es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`.

La conversion realizada por el proyecto Janas no modifica los pesos: parte del GGUF cuantizado por unsloth (`NVIDIA-Nemotron-3.5-Bolt-E4B-UD-Q4_K_XL.gguf`, revision `b738967d6da3`) y lo reescribe con la herramienta `gguf2jns` en el orden de lectura de Janas-LLM, conservando los metadatos y el tipo de tensor elegido por unsloth. La model card afirma que Janas-LLM produce los mismos logits desde el archivo JNS y desde el GGUF original (200 de 200 posiciones, diferencia 0), y que frente a llama.cpp el token mas probable coincide en 193 de 200 posiciones en codigo C y 192 de 200 en prosa italiana, con diferencia media de 0,30 y 0,27 respectivamente. No se convierten los codificadores de imagen y audio (`mmproj`), por lo que esta version es solo de texto.

## Capacidades

- Generacion de texto en modo conversacional y de completado, segun el pipeline declarado (`text-generation`).
- Inferencia local en CPU y NPU; la model card menciona explicitamente el uso de NPU Intel AI Boost y GPU integrada Arc via Vulkan.
- Soporte de cuantizacion de 4 bits (UD-Q4_K_XL) con 3,8 GB residentes en memoria.
- Capacidades multimodales (imagen y audio): no disponibles en esta conversion, ya que los codificadores `mmproj` no se han convertido.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; solo se cita una prueba con prosa en italiano.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Inferencia local en portatiles sin GPU dedicada: el modelo esta pensado para ejecutarse con Janas-LLM en equipos con CPU x86-64 (AVX2, AVX-VNNI) y 32 GB de RAM, con velocidades reportadas de 243 tok/s en prompt y 18,9 tok/s en generacion en un Core Ultra 9 185H.
- Prototipado de aplicaciones de chat offline: la combinacion `janas-get` / `janas-chat` descarga el archivo y abre una sesion interactiva sin dependencias de nube, adecuada para entornos con requisitos de privacidad.
- Evaluacion de motores de inferencia: el repositorio sirve como caso de estudio reproducible para comparar Janas-LLM frente a llama.cpp en la misma maquina y con el mismo GGUF de origen.
- Despliegue en equipos con NPU Intel: la configuracion automatica del motor reparte el prompt en 6 hilos con NPU y la respuesta en 12 hilos, lo que permite aprovechar aceleradores integrados en portatiles modernos.
- Generacion de texto en entornos con memoria limitada: con 3,8 GB residentes, el modelo cabe en equipos de 16-32 GB de RAM junto con el sistema operativo.
- Pruebas de conversion GGUF a formatos propietarios: el flujo `gguf2jns` y la verificacion de equivalencia de logits son utiles para desarrolladores que quieran validar conversiones de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de velocidad de inferencia:

| Metrica | Janas-LLM | llama.cpp |
|---|---:|---:|
| Lectura de prompt (1.024 tokens) | 243 tok/s | 160 tok/s |
| Generacion (16 tokens) | 18,9 tok/s | 13,9 tok/s |

Medido el 28 de diciembre de 2026 en un portatil con Debian 13, Intel Core Ultra 9 185H (6 P-cores, 8 E-cores, 2 LP-cores), GPU integrada Arc via Vulkan (Mesa 26.1.6), NPU Intel AI Boost y 32 GB DDR5-5600. Janas-LLM con configuracion automatica (prompt en 6 hilos con NPU, respuesta en 12 hilos), media de tres rondas con `janas-bench --prompt 1024 --gen 16`. llama.cpp build `017c3a785` con `llama-bench -p 1024 -n 16` en su mejor configuracion (prompt con todas las capas en GPU, generacion en CPU con 6 hilos; 13,5 tok/s generando con GPU). El autor advierte que las cifras variaran en otras maquinas.

## Requisitos de hardware

- VRAM/RAM: 3,8 GB residentes en memoria durante la inferencia; el archivo completo ocupa 5,06 GB en disco.
- GPU recomendadas: no se especifican; la model card cita GPU integrada Intel Arc via Vulkan y NPU Intel AI Boost.
- Cabe en GPU de consumo: el modelo esta orientado a CPU y NPU; no se reportan pruebas en GPU dedicadas de consumo (RTX 4090, etc.).
- Opciones de despliegue: exclusivamente Janas-LLM (Linux, Windows, macOS) o la aplicacion Brebus, que integra Janas. El archivo JNS no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 243 tok/s de lectura de prompt y 18,9 tok/s de generacion en el hardware de referencia descrito arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-JNS (este) | 7,5B | no disponible | 243/18,9 tok/s (Janas-LLM, hardware de referencia) | OpenMDW 1.1 | Solo Janas-LLM / Brebus |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (formato BF16) |
| unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | 7,5B | no disponible | 160/13,9 tok/s (llama.cpp, misma maquina) | OpenMDW 1.1 | GGUF, compatible con llama.cpp y derivados |
| Gemma-4-E4B-it | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye datos de modelos de otros fabricantes con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El archivo JNS solo puede leerse con Janas-LLM; no es portable a llama.cpp, vLLM, Ollama ni otros motores.
- Esta conversion es solo de texto: los codificadores de imagen y audio (`mmproj`) no estan incluidos, por lo que se pierden las capacidades multimodales del modelo original.
- No se proporcionan datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad en esta ficha; la model card remite a las notas de sesgo, explicabilidad, privacidad y seguridad del repositorio de NVIDIA.
- La licencia OpenMDW 1.1 es distinta de las licencias permisivas habituales; debe revisarse antes de uso comercial. El modelo base Gemma-4-E4B-it esta bajo Apache 2.0 y el motor Janas bajo GPL-3.0-or-later.
- El repositorio no es de NVIDIA, Google ni unsloth, y no cuenta con su respaldo.
- Las mediciones de rendimiento provienen de una unica maquina y el propio autor advierte que variaran en otros equipos.
- No hay informacion sobre longitud de contexto, idiomas soportados, tool calling ni modo de razonamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/NVIDIA-Nemotron-3.5-Bolt-E4B-JNS
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- GGUF de unsloth: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Modelo Gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- Aplicacion Brebus: https://github.com/prabanta-dev/brebus
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
