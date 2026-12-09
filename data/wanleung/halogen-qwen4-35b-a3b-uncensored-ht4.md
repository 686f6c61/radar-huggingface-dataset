# wanleung/halogen-qwen4-35b-a3b-uncensored-ht4

## Resumen

halogen-qwen4-35b-a3b-uncensored-ht4 es una compilación comunitaria del modelo Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B de Alibaba, cuantizada a 4 bits en el formato propietario `.hgn` del motor de inferencia halogen. El autor, wanleung, la publica de forma no oficial, sin respaldo de peonist-ai (desarrolladores de halogen) ni de OpenUncensored (autores del modelo base). El objetivo es ofrecer una versión sin censura que corra a máxima velocidad en hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395).

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, del que se ha eliminado la dirección de rechazo mediante una ablación de rango 2 sobre las capas 8 a 33, afectando a 78 tensores respecto al Qwen4 original. La cuantización a 4 bits se realizó con la herramienta `halogen quant` sobre 277.896 tokens de chat multi-turno, en 97 minutos de GPU.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización extrema en hardware de consumo con aceleración NPU/iGPU AMD; por otro, advierte de que los pesos `.hgn` solo cargan en halogen y no son portables a transformers, vLLM o llama.cpp. Es, por tanto, un artefacto de despliegue específico, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), basado en Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (formato halogen HT, `.hgn`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hgn` (exclusivo de halogen); existen BF16 y GGUF en el repo del modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: un transformer con 35.000 millones de parámetros totales de los que se activan aproximadamente 3.000 millones por token, lo que permite un decode rápido con un coste computacional moderado. Sobre esa base, OpenUncensored aplicó una ablación de dirección de rechazo de rango 2 en las capas 8 a 33, modificando 78 tensores respecto a la versión original de Qwen. Esa edición elimina los mecanismos de negativa del modelo sin reentrenar.

La compilación de wanleung aplica `halogen quant` (versión 0.22.4) usando el checkpoint `qwen4-35b-a3b-ht4.hgn` de peonist-ai como referencia. Se codifican 261 lineales del tronco y 80 stacks de expertos enrutados, calibrados sobre 277.896 tokens de chat multi-turno extraídos del split `test_sft` de HuggingFaceH4/ultrachat_200k (227 conversaciones). El proceso tardó 97 minutos en la GPU. Incluye un cabezal de borrador para decodificación especulativa (`qwen4-35b-a3b-drafter-v2.hgn`, 510 MB) y una torre de visión opcional (`qwen4-35b-a3b-vision.hgn`, 893 MB), ambos sin modificar respecto al repo de peonist-ai. También incluye una tabla de búsqueda n-gram de 20,4 GB que se lee de disco, no residente en memoria.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo "thinking" desactivable (el autor reporta pruebas con thinking off).
- Generación de código: el autor mide decode de 159 tok/s en respuestas de código de 512 tokens.
- Capacidades de visión opcionales mediante la torre `qwen4-35b-a3b-vision.hgn`, activable con `HALOGEN_VISION_TOWER=1`.
- Decodificación especulativa mediante cabezal borrador dedicado, que acelera la generación.
- Comportamiento sin censura: el modelo base reduce los rechazos de 97 a 2 sobre 100 peticiones (según la model card upstream, con thinking off).
- API compatible con OpenAI en el puerto 8731 del servidor halogen.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: el modelo está optimizado para el Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde alcanza 116 tok/s en respuestas cortas y 159 tok/s en código, muy por encima de llama.cpp Vulkan (53-68 tok/s). Es adecuado para prototipado y asistentes locales sin GPU dedicada.
- Generación de código en local: con 159 tok/s de decode en bloques de 512 tokens y prefill de 3.710 tok/s para prompts de 9.300 tokens, sirve para autocompletado y generación de funciones en un IDE local sin depender de la nube.
- Investigación sobre alineación y censura: al ser una variante abliterated, permite estudiar el comportamiento del modelo sin mecanismos de rechazo y comparar con la versión stock, útil en estudios de seguridad y evaluación de sesgos.
- Asistentes conversacionales de contexto largo: el prefill de 3.710 tok/s con prompts de 9.300 tokens permite conversaciones multi-turno con historial extenso en hardware de consumo.
- Procesamiento de imágenes con la torre de visión: activando `HALOGEN_VISION_TOWER=1` se puede usar para tareas de descripción de imágenes o extracción de información visual en local.
- Servicio OpenAI-compatible interno: al exponer una API compatible con OpenAI en el puerto 8731, se integra en pipelines existentes que ya consumen ese formato, sin reescribir clientes.
- Evaluación comparativa de motores de inferencia: el repo incluye scripts y datos crudos para reproducir las mediciones de velocidad frente a llama.cpp Vulkan, útil para decidir motor en hardware AMD.

## Benchmarks y rendimiento

Datos de velocidad medidos por el autor en un Ryzen AI Max+ 395 (128 GB), halogen 0.22.4, una petición a la vez, greedy, thinking off, mediana de 3 ejecuciones, sin reutilización de caché de prompt:

| Motor / fichero | Respuesta corta (tok/s) | Código 512 tokens (tok/s) | Prefill 9,3k tokens (tok/s) |
|---|---|---|---|
| halogen, este repo | 116 | 159 | 3.710 (2,5 s) |
| halogen, stock ht4 | 116 | 164 | 3.728 |
| llama.cpp Vulkan, GGUF Q4_K_M + MTP | 60 | 68 | 1.059 |
| llama.cpp Vulkan, GGUF Q4_K_M | 53 | 53 | 1.133 |
| llama.cpp Vulkan, GGUF Q8_0 | 42 | 42 | 1.139 |

Calidad medida con `halogen verify --measure` frente al stock peonist-ai/halogen-qwen4-35b-a3b-ht4:

| Métrica | Stock ht4 | Este repo |
|---|---|---|
| Quiz halogen, semilla 1 | 77 / 120 | 80 / 120 |
| Quiz halogen, semilla 2 | 83 / 120 | 80 / 120 |
| Quiz total | 160 / 240 | 160 / 240 |
| Decode (bloques de velocidad) | 102,3 tok/s | 100,8 tok/s (−1,45 %, IC 95 % −1,8 a −1,1 %) |
| Prefill | 1.428 tok/s | 1.428 tok/s (sin diferencia) |

El autor indica que la diferencia en el quiz no es significativa (delta 0,0, IC 95 % ±5,4 puntos) y que halogen marca la prueba como infrapotenciada: 240 respuestas no descartan una pérdida de 5 puntos. La divergencia KL no se midió porque la herramienta de perplejidad de halogen 0.22.4 falló sobre el fichero de referencia stock. Los rechazos no se volvieron a medir en este fichero; la model card upstream reporta 97 → 2 de 100 rechazos con thinking off para el modelo BF16.

## Requisitos de hardware

- VRAM/memoria: el checkpoint `.hgn` ocupa 18,4 GB; la tabla n-gram 20,5 GB (leída de disco, no residente); el cabezal borrador 510 MB; la torre de visión 893 MB. En total, el repo pesa 1,4 GB según Hugging Face, aunque los ficheros individuales suman más de 40 GB.
- GPU recomendada: AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada (Strix Halo, gfx1151). Es el único hardware soportado por halogen según la información disponible.
- GPU de consumo: no cabe en GPUs consumer convencionales (RTX 4090, etc.) porque el formato `.hgn` solo carga en halogen y este motor está orientado a Strix Halo.
- Opciones de despliegue: halogen 0.22.4 mediante contenedor Docker o Podman (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.22.4`), con API OpenAI-compatible en el puerto 8731. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 116 tok/s en respuestas cortas, 159 tok/s en código, prefill de 3.710 tok/s con prompts de 9.300 tokens (medidos en el hardware indicado).
- Nota de despliegue: con Podman rootless, `--group-add keep-groups` solo funciona con el runtime `crun`; con `runc` el contenedor no puede abrir `/dev/kfd`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-uncensored-ht4 (este) | 35B totales / ~3B activos | no disponible | `.hgn` (solo halogen) | Apache 2.0 | Hugging Face, comunidad |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 (stock) | 35B totales / ~3B activos | no disponible | `.hgn` (solo halogen) | Apache 2.0 | Hugging Face, oficial de peonist-ai |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / ~3B activos | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otras familias (Llama, Mistral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Los pesos `.hgn` solo cargan en halogen; no son portables a transformers, vLLM ni llama.cpp. Para esos motores hay que usar los pesos BF16 o GGUF del repo de OpenUncensored.
- Es una compilación no oficial: no está respaldada por peonist-ai ni por OpenUncensored.
- El modelo es "uncensored" (abliterated): no aplica mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, sesgado o inapropiado. No es apto para producción orientada al público sin filtros adicionales.
- La divergencia KL no se midió; la evaluación de calidad se basa en un quiz de 240 respuestas marcado como infrapotenciado por el propio motor.
- Los rechazos no se re-midieron en este fichero cuantizado; solo se dispone del dato del modelo BF16 (97 → 2 de 100).
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de lenguaje.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza sin censura del modelo puede incumplir políticas de plataformas o normativas sectoriales.
- El hardware objetivo es muy específico (Strix Halo, gfx1151); fuera de ese entorno el modelo no es utilizable.
- La cuantización a 4 bits introduce error adicional respecto al BF16, aunque el autor reporta que la velocidad y el quiz son equivalentes al stock.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/wanleung/halogen-qwen4-35b-a3b-uncensored-ht4
- Modelo base BF16: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base GGUF: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Repo stock de peonist-ai: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Guía de configuración del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Scripts y datos crudos del autor: https://github.com/wanleung/halogen-qwen4-35b-a3b-uncensored
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
