# NeuralNotwerk/gavel-1-nano-Glint-d1q

## Resumen
`NeuralNotwerk/gavel-1-nano-Glint-d1q` es una conversión cuantizada del modelo `grafanalabs/gavel-1-nano` (un modelo de decisión/atención, con torre de visión) a los formatos `d1q` del Glint Decision Server (`gds`), un servidor especializado que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. La conversión re-codifica 150 matrices del modelo de lenguaje (156 lineares enteros) en códigos de 8 y 4 bits, enteros o de coma flotante, y mantiene la torre de visión y su proyector sin cuantizar (copiados byte a byte del original).

El interés del repositorio está en que ofrece un abanico de variantes (W8A8, W4A8, int4/int4 híbrido, int4-all, FP8 E4M3, MXFP8, etc.) con calibración de GPTQ sobre estadísticas reales de activación, y publica mediciones de derivación frente al modelo original (cambios en 180 respuestas) además de tasas de tokens/s en distintas aceleraciones (CPU, SYCL/Intel, HIP/AMD, CUDA/NVIDIA hasta Ada y Blackwell, Vulkan y Metal). No obstante, según la propia model card, casi todas las variantes quedan «fuera de sus límites» de fidelidad, y `w8a8` y `w4a8` se declaran explícitamente como tales.

Es relevante ahora porque propone un modelo de decisión pequeato, autocontenido, ejecutable nativamente en hardware entero (incluidas tarjetas Intel, AMD y NVIDIA) o en CPU, y con un formato propio (`d1q`) que busca explotar multiplicación entera de 8 y 4 bits sin depender de float. Su uso está restringido al servidor Glint: no es un checkpoint genérico de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base `grafanalabs/gavel-1-nano` con torre de visión y proyector; estructura interna del checkpoint d1q: 150 matrices del LM en 156 lineares enteros (bloques `gdn_in`, `gdn_out`, `attention input/output`, feed-forward input/output por niveles L0–L23) |
| Parametros totales | no disponible (tamaño de repo: 32,2 GB; ficheros de pesos de 2,73–3,46 GB por variante) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8, W4A8, int4 híbrido (int4×int4 en FFN input L16–L22 y FFN output L16–L22; int8×int8 en el resto), int4-all, FP8 E4M3, MXFP8; torre de visión sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (formato propio de Glint Decision Server); el directorio `release/` contiene los ficheros del original que lee `gds` |

## Arquitectura y entrenamiento
El modelo base es `grafanalabs/gavel-1-nano`, del que este repositorio no aporta la ficha técnica. Lo que sí se documenta es la transformación: 150 matrices del LM se re-codifican en códigos enteros o de pequeño float; los pesados se cuantizan con GPTQ, que «resuelve cada código de peso frente a estadísticas de activación de peticiones reales» y busca las escalas de peso sobre esas mismas estadísticas (no hay redondeo directo). Para las entradas, los ficheros enteros usan un factor de paso calibrado por matriz; los ficheros float toman el paso de cada fila de su valor máximo en tiempo de ejecución, y los pesos se resuelven teniendo en cuenta el ruido que introduce ese redondeo dinámico.

La particularidad arquitectónica de los d1q es que los bloques no son lineares uniformes: hay `gdn_out`, `gdn_in`, atención y feed-forward por nivel (L0–L23), y la variante `int4` híbrida asigna precisión según una política explícita (int4×int4 cubre el 19 % del trabajo de multiplicación y el 4 % del fichero; int8×int8 el 81 % del trabajo y el 34 % del fichero). La torre de visión se conserva sin cuantizar y solo es necesaria para imágenes y vídeo.

## Capacidades
- Respuesta a preguntas tipadas sobre un estado: `noul`, `choice` y `score`, que son la interfaz del Glint Decision Server (`gds`).
- Clasificación de texto (`pipeline_tag: text-classification`).
- Procesamiento de imágenes y vídeo mediante la torre de visión, siempre que se cargue `gavel-1-nano.vision.safetensors` (sin cuantizar).
- Ejecución nativa en enteros de 8 y 4 bits sobre GPUs Intel, AMD y NVIDIA (con SYCL, HIP y CUDA) y sobre CPU; soporte declarado también de Vulkan y Metal.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Triage automatizado de tickets: el modelo devolvería un `choice` entre categorías predefinidas para cada incidencia, con la ventaja de ser un modelo de decisión pequeño y editable en local sin dependencias de servicios externos.
- Puntuación de candidatos en un pipeline de selección (`score`): serviría para ordenar propuestas o respuestas según un criterio numérico ya fijado, ejecutándose en GPU de gama media o en CPU.
- Enrutamiento de peticiones en un servidor interno: responder a `noul`/`choice` sobre el estado de la petición (p. ej. qué cola o qué módulo debe atenderla) con latencias altas en hardware enteropero simples de gestionar.
- Inspección visual con clasificación: usando la torre de visión sin cuantizar, clasificar fotografías de producto, cámaras de control o capturas de pantalla según etiquetas cerradas.
- Inferencia en el borde sobre hardware no NVIDIA: la variante `w4a8` o `int4` puede desplegarse en CPU, SYCL (Intel) o HIP (AMD), lo que permite colocar el modelo en equipos donde CUDA no es opción.
- Prototipos de decisión en investigación: como bánico de referencia para comparar fidelidad y velocidad entre formatos d1q (W8A8 frente a int4 híbrido o FP8) en el mismo servidor Glint, con métricas de deriva publicadas (cambios en 180 respuestas).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de fidelidad frente al modelo float32 del original y tasas de tokens/s por backend. Se recogen a continuación los datos disponibles por variante:

| Variante | Fidelidad (media / p99 / máx. de deriva; respuestas cambiadas de 180) | CPU | SYCL (Intel) | HIP (AMD) | CUDA (NVIDIA, hasta Ada) |
|---|---|---|---|---|---|
| `w8a8` (3,42 GB) | 0,0088 / 0,069 / 0,072; 4 cambiadas (2,2 %); fuera de límites | corre, 189 tok/s | nativo, 11.561 tok/s, 4 cambiadas | nativo, 12.480 tok/s, 1 cambiada | nativo, 18.774 tok/s, 3 cambiadas |
| `w4a8` (2,73 GB) | 0,0347 / 0,267 / 0,278; 11 cambiadas (6,1 %); fuera de límites | corre | nativo, 11 cambiadas | sin probar | sin probar |
| `int4` híbrido (3,28 GB) | 0,0109 / 0,077 / 0,084; 5 cambiadas (2,8 %); fuera de límites | corre | nativo, 5 cambiadas | sin probar | sin probar |
| `int4-all` (2,73 GB) | 0,0931 / 0,364 / 0,425; 30 cambiadas (16,7 %); fuera de límites; no recomendado | corre | nativo, 30 cambiadas | sin probar | sin probar |
| `fp8` E4M3 (3,42 GB) | 0,0136 / 0,077 / 0,112; 1 cambiada (0,6 %); fuera de límites | corre | a float16, 1 cambiada | sin probar | sin probar |
| `mxfp8` (3,46 GB) | 0,0159 / 0,099 / 0,111; 2 cambiadas (1,1 %); fuera de límites | corre | sin probar | sin probar | sin probar |

En `w8a8` también se reportan 5.765 tok/s en Vulkan Intel (3 cambiadas), 5.242 tok/s en Vulkan AMD (1 cambiada), 6.460 tok/s en Vulkan NVIDIA (3 cambiadas) y 12.480/18.774 tok/s en HIP/CUDA; en Blackwell, Metal y PDK RK3588 no hay pruebas. La model card advierte que NVFP4 es nativo solo en Blackwell y que no se ha probado allí.

## Requisitos de hardware
- Tamaño de pesos entre 2,73 GB (`w4a8`, `int4-all`) y 3,46 GB (`mxfp8`); el repo completo ocupa 32,2 GB.
- Caben en GPUs de consumo de gama media-alta (8–12 GB de VRAM) por el tamaño de cada variante, siempre que el runtime sea el Glint Decision Server, no un servidor de transformers.
- Backends documentados: CPU (sin juicio de fidelidad), SYCL para Intel, HIP para AMD, CUDA para NVIDIA hasta Ada y Blackwell, Vulkan (Intel, AMD, NVIDIA) y Metal (Apple); RK3588 NPU sin probar.
- Rendimiento declarado: hasta 18.774 tok/s en CUDA hasta Ada, 12.480 tok/s en HIP, 11.561 tok/s en SYCL, 5.242–6.460 tok/s en Vulkan y 189 tok/s en CPU.
- Formatos como `int4-all`, `int4`, `fp8`, `mxfp8` solo son nativos en parte del hardware; en el resto se ensanchan a int8/float16 o se emulan con dos productos int8, por lo que la velocidad real puede bajar.
- Despliegue: Glint Decision Server (`gds`), repositorio `github.com/NeuralNotwerk/Glint-Decision-Server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares
No se han documentado modelos comparables en la información disponible. La comparativa interna más útil es entre las propias variantes d1q del mismo modelo, según la tabla de benchmarks: la de mejor fidelidad declarada es `fp8` (1 respuesta cambiada de 180) y la de mayor deriva `int4-all` (30 de 180, no recomendada).

| Variante | Tamaño | Respuestas cambiadas (peor ejecución) | Hardware nativo | Estado |
|---|---|---|---|---|
| `w8a8` | 3,42 GB | 4 de 180 (2,2 %) | SYCL, HIP, CUDA, Vulkan | fuera de límites del autor |
| `w4a8` | 2,73 GB | 11 de 180 (6,1 %) | SYCL | fuera de límites; sin probar en HIP/CUDA |
| `int4` híbrido | 3,28 GB | 5 de 180 (2,8 %) | SYCL | fuera de límites; sin probar en HIP/CUDA |
| `int4-all` | 2,73 GB | 30 de 180 (16,7 %) | SYCL | fuera de límites; no recomendada |
| `fp8` | 3,42 GB | 1 de 180 (0,6 %) | SYCL | fuera de límites; sin probar en HIP/CUDA |
| `mxfp8` | 3,46 GB | 2 de 180 (1,1 %) | no probado en ningún backend | fuera de límites |

## Limitaciones y advertencias
- El autor declara **todas** las variantes «fuera de sus límites» de fidelidad frente al modelo float32; `int4-all` está explícitamente no recomendada (16,7 % de respuestas cambiadas en la peor ejecución).
- Solo funciona dentro de Glint Decision Server (`gds`); no es un checkpoint utilizable directamente en transformers, vLLM u otros runtimes.
- La torre de visión y su proyector no se cuantizan y ocupan espacio adicional; sin cargarla no hay soporte de imágenes ni vídeo.
- Muchas aceleraciones (AMD, NVIDIA Blackwell, Apple Metal, NDK RK3588) aparecen como «sin probar» o con ensanchado a int8/float16; el rendimiento real en esos entornos no está verificado.
- NVFP4 no se ha ejecutado nunca en Blackwell, según la propia documentación.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- No hay informes de sesgos, alucinación ni evaluación ética; al ser un modelo de decisión la salida es una etiqueta o puntuación, pero conviene validar la deriva frente a la versión float antes de automatizar decisiones.
- El repo mezcla ficheros de pesos, originales sin cuantizar (`release/` y visión) y documentación, por lo que las herramientas genéricas pueden cargar más datos de los necesarios.
- Licencia Apache 2.0: no se han documentado restricciones adicionales de uso comercial en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/NeuralNotwerk/gavel-1-nano-Glint-d1q
- Modelo base: https://huggingface.co/grafanalabs/gavel-1-nano
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
