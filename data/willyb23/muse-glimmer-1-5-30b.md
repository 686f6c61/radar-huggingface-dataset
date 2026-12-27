# willyb23/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal (image-text-to-text) de 30.000 millones de parámetros desarrollado por Meta, distribuido en pesos NVFP4 de 4 bits. El repositorio reseñado, publicado por willyb23, no contiene los pesos, sino una receta de despliegue sobre vLLM pensada para ejecutar el modelo completo en una única RTX 5090 de 32 GB, orientada a agentes de código.

La receta combina los pesos NVFP4 de Meta con su modelo borrador DFlash-2 para decodificación especulativa y una caché de KV de 4 bits, lo que eleva el rendimiento de generación de código de 83 tok/s a 296-310 tok/s con una sola petición, y permite sostener una ventana de 262.144 tokens. El interés actual reside en que demuestra que un modelo de 30B con contexto de 262K y capacidades multimodales puede servirse en una GPU de consumo Blackwell (RTX 5090) con un throughput competitivo.

El material publicado incluye resultados medidos el 19 de diciembre de 2026 con la tarjeta limitada por undervolt a 425 W, así como las pruebas superadas de imágenes, tool calling, JSON schema y los cuatro niveles de esfuerzo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (detalles de atención y capas no disponibles) |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B); parámetros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | NVFP4 (pesos 4 bits FP4); caché KV en `nvfp4_swa_fp8` o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 (pesos cuantizados de Meta); receta Docker con vLLM, sin pesos incluidos |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo (tipo de atención, número de capas, mecanismo de fusión de imagen y texto) ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí documenta la receta es que el modelo incluye una fase de razonamiento obligatoria: siempre "piensa" antes de responder y expone el parámetro `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`, este último por defecto). La model card menciona etiquetas think entre las características de la arquitectura de salida.

La innovación técnica destacada por la receta es la decodificación especulativa con el modelo borrador DFlash-2 de Meta, que propone hasta 15 tokens por paso y se configuran con `num_speculative_tokens`. La configuración óptima medida es 11 tokens borrador para peticiones únicas (296 tok/s escribiendo código) y 8 para cargas concurrentes (hasta 773 tok/s en total con ocho peticiones). Además, la caché KV cuantizada a NVFP4/SWA-FP8 reduce el consumo de memoria lo suficiente para sostener la ventana de 262K en 32 GB: con 38K de contexto, un agente escribe a 295-361 tok/s con `nvfp4_swa_fp8` frente a 192 tok/s con caché BF16.

La receta incluye dos parches sobre vLLM, uno de los cuales corrige que `response_format` con JSON schema se ignoraba en esa versión. El tamaño de chunk de prefill no mejora el rendimiento de lectura: se mantiene en torno a 8.000 tok/s con chunks de 2.048, 4.096 y 8.192, por lo que se usa el menor.

## Capacidades

- Generación de texto y código, con modo de razonamiento obligatorio y cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`).
- Capacidades multimodal image-text-to-text: procesa imágenes como entrada, verificado en las pruebas (`features.py`, resultado 8/8 PASS).
- Tool calling / function calling verificado, con una escena de agente de código que usa tres herramientas.
- Razonamiento de múltiples pasos para agentes autónomos: lectura de un módulo, corrección y ejecución de tests en un repositorio de 38K tokens dentro del contexto.
- Salida estructurada mediante JSON schema (con el parche `0002` incluido en la receta).
- Computación matemática y razonamiento de propósito general (evaluada en GSM8K y MMLU-Pro).
- Recuperación en contextos largos: localización de una línea concreta en listas de 7K a 95K tokens (30 de 30 correctas).
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de código autónomo en un repositorio real: con un repositorio de 38K tokens en contexto y tres herramientas, la receta completa una tarea de leer módulo, corregir y ejecutar tests en 3,7-3,9 s por tarea, con 60 de 60 tareas superadas en tres arranques. Es adecuado por su ventana de 262K, su velocidad de escritura (295-361 tok/s) y el tool calling verificado.
- Servicio concurrente de agentes de código: con cuatro agentes en paralelo, cada tarea tarda 4,9-5,2 s y el modelo agregado alcanza 517-521 tok/s; con ocho peticiones sube a 675-692 tok/s. Los parámetros de sampling (temperatura 1, top_p 0,95, top_k 64) son los recomendados por el autor del modelo.
- Asistentes de programación en escritorio: la receta usa 28,4 GiB de la RTX 5090, por lo que un entorno de escritorio puede convivir en la misma tarjeta; el modelo atiende prompt corto a 243-262 tok/s según longitud de entrada.
- Procesamiento de documentos extensos con contexto largo: el modelo recupera información exacta en listas de hasta 95K tokens sin errores, lo que lo hace adecuado para búsqueda dentro de documentos largos con salida estructurada JSON schema.
- Análisis de capturas o interfaces que combinen visión y código: el soporte image-text-to-text permite pasar imágenes junto con el contexto de código para tareas de depuración visual.
- Generación de texto con requisitos de baja latencia por paso: el tiempo de espera antes de cada paso es de 0,14-0,15 s por agente, lo que se traduce en respuestas largas con interacción ajustada.
- Pipelines en contenedores con entorno offline: la receta se distribuye como Dockerfile con `HF_HUB_OFFLINE=1`, lo que permite despliegue reproducible en entornos sin salida a internet.

## Benchmarks y rendimiento

Resultados medidos por el autor de la receta el 19 de diciembre de 2026 sobre una RTX 5090 con undervolt a 425 W (stock 575 W), con el modelo y la imagen idénticos y la única diferencia de desactivar el borrador y usar caché BF16 ("without drafts"). Las filas de una sola petición se midieron con temperatura 0, prompts cortos y esfuerzo de razonamiento bajo; las de varias peticiones, con temperatura 1.

| Metrica | Sin borrador (BF16) | Con la receta |
|---|---|---|
| Escritura de código, una petición | 83 tok/s | 296-310 tok/s |
| Escritura de prosa, una petición | 83 tok/s | 164-167 tok/s |
| Cuatro peticiones simultáneas (total) | no disponible | 517-521 tok/s |
| Ocho peticiones simultáneas (total) | no disponible | 675-692 tok/s |
| GSM8K (500) | 98,0 % | 97,6 % |
| MMLU-Pro (300) | 82,3 % | 83,3 % |
| Búsqueda de una línea en listas de 7K-95K tokens (30) | no disponible | 30 correctas |

La diferencia en los dos benchmarks de precisión está dentro del azar (p = 0,69 en cada uno). El ahorro de energía medido es de 422 W de media en carga y temperatura de 58 °C o menos.

| Entrada | Meta, escritura | Receta, temperatura 0 | Receta, temperatura 1 | Meta, lectura | Receta, lectura |
|---|---|---|---|---|---|
| 128 tokens | 259 tok/s | 243 | 193 | no disponible | no disponible |
| 8K | 246 tok/s | 262 | 198 | 11.600 tok/s | 8.600 |
| 32K | 227 tok/s | 276 | 188 | 10.000 tok/s | 7.700 |
| 128K | 162 tok/s | 199 | 179 | 6.800 tok/s | 5.400 |

Advertencia del propio autor: los textos de prueba difieren, su tarjeta está limitada a 425 W y Meta no declara la potencia de la suya, por lo que la comparación es orientativa.

| Agente de código (38K tokens de contexto) | Un agente | Cuatro agentes simultáneos |
|---|---|---|
| Segundos por tarea | 3,7-3,9 s | 4,9-5,2 s |
| Espera antes de cada paso | 0,14-0,15 s | 0,18-0,19 s |
| Velocidad de escritura por agente | 295-361 tok/s | 208-232 tok/s |

## Requisitos de hardware

- VRAM: aproximadamente 28,4 GiB de los 32 GB de la RTX 5090 con la receta completa, incluyendo pesos NVFP4, modelo borrador y caché KV en `nvfp4_swa_fp8`.
- GPU: RTX 5090 (arquitectura Blackwell) de 32 GB, con soporte NVFP4. No se dan requisitos para otras GPU en la información disponible.
- Consumo: 422 W de media en carga con undervolt a 425 W; temperatura de 58 °C o menos.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB. Permite un entorno de escritorio simultáneo, pero no un segundo modelo.
- Despliegue: vLLM dentro de un contenedor Docker con `shm-size 8g`, `HF_HUB_OFFLINE=1` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Arranque: la primera ejecución compila kernels CUDA y tarda unos cinco minutos; los arranques posteriores tardan uno o dos minutos gracias al volumen `glimmer-cache`.
- Latencia y throughput: 296-310 tok/s escribiendo código con una petición, 164-167 tok/s en prosa, 675-692 tok/s con ocho peticiones, entre 5.400 y 8.600 tok/s leyendo entradas de 8K a 128K.

## Comparativa con modelos similares

| Modelo / paquete | Tamaño | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (receta vLLM de willyb23) | 30B | 262K | 296-310 tok/s código (RTX 5090, 425 W); 675-692 tok/s con 8 peticiones; GSM8K 97,6 %; MMLU-Pro 83,3 % | Apache 2.0 | Docker + vLLM + NVFP4 |
| Muse Glimmer 1.5 30B (JMNI-Labs FLARE) | 30B | 262K, con espacio para 1,79M tokens en caché | Mediana de 320,9 tok/s en su test de código con sampling por defecto; 7.009 tok/s leyendo 128K | Apache 2.0 (según pesos base) | Paquete FLARE |
| Muse Glimmer 1.5 30B (referencia de Meta) | 30B | 262K | 162-259 tok/s escribiendo según longitud de entrada; 6.800-11.600 tok/s leyendo | Apache 2.0 | Pesos NVFP4 |
| Muse Glimmer 1.5 30B sin decodificación especulativa | 30B | 262K | 83 tok/s escribiendo código | Apache 2.0 | vLLM con caché BF16 |

No se dispone de datos de modelos de otros fabricantes de la misma categoría en la información proporcionada. Los tests del paquete FLARE difieren de los de esta receta y su página no declara la potencia de la tarjeta, por lo que la comparación no es estricta.

## Limitaciones y advertencias

- No se dispone de datos sobre sesgos del modelo ni sobre el idioma o idiomas efectivamente soportados; la model card no los lista.
- Riesgo de alucinación: no evaluado en la información disponible. Los benchmarks publicados (GSM8K 97,6 %, MMLU-Pro 83,3 %) proceden de un autor externo y muestras pequeñas (500 y 300 preguntas).
- La receta fija los pesos en dos revisiones concretas del repositorio de Meta (`10be8b0...` y `29586efd...`); cambiarlas invalida los resultados medidos.
- La decodificación especulativa reduce el throughput agregado cuando hay muchos agentes simultáneos: 11 tokens borrador dan 675-692 tok/s con 8 peticiones frente a 773 tok/s con 8 tokens borrador. El autor recomienda ajustar `num_speculative_tokens` según el patrón de carga.
- Los resultados están medidos en una RTX 5090 con undervolt a 425 W y en un conjunto limitado de 8 tareas de código y 8 de razonamiento por longitud (4 y 4 a 128K). No son comparables directamente con los números publicados por Meta ni por el paquete FLARE.
- La cuantización NVFP4 requiere hardware Blackwell; no hay información sobre el comportamiento en GPU anteriores.
- El modelo siempre piensa antes de responder, lo que añade tokens de razonamiento a cada petición y afecta al coste de generación.
- La receta requiere compilar kernels CUDA en el primer arranque (unos cinco minutos) y usa un volumen de caché de Docker para persistirlos.
- La licencia Apache 2.0 se aplica a la receta y, según la model card, a los pesos base; no se documentan condiciones adicionales de uso comercial de Meta.
- Los resultados de JSON schema requieren aplicar el parche `patches/0002` sobre la versión de vLLM incluida en la imagen.

## Enlaces

- Repositorio de la receta en Hugging Face: https://huggingface.co/willyb23/Muse-Glimmer-1.5-30B
- Pesos base NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo borrador (assistant): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Blog de Meta con las cifras de RTX 5090: https://research.meta.ai/blog/muse-glimmer-1-5
- Paquete FLARE de JMNI-Labs para los mismos pesos: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE
