# toriset/Qwen4-35B-A3B-EXL3-Lite

## Resumen

Qwen4-35B-A3B-EXL3-Lite es una cuantizacion experimental en formato EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario toriset y ejecutable con ExLlamaV3. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, orientado a tareas agenticas y de generacion de codigo. Esta version comprime los pesos de texto a 9,45 GB (2,105 bits por peso almacenados) con el objetivo de que el modelo quepa en GPUs de 12 GB de VRAM sin podar expertos ni recurrir a offload de expertos a RAM.

La relevancia de esta ficha es practica: demuestra que un MoE de 35B puede servirse en una GPU de consumo (RTX 4080 SUPER, 12 GB) manteniendo los 256 expertos por capa, a costa de una perdida de calidad medible frente a la cuantizacion v2 del mismo autor y frente al BF16 original. El autor es explicito: la calibracion usada para Lite no se diseno para este rango tan bajo de bits por peso, por lo que debe validarse en las tareas propias antes de confiar en ella.

El repo incluye ademas una torre de vision de 6 bits (0,56 GB), una tabla de n-gramas de 10,56 GB que se mapea en memoria (no ocupa VRAM) y compatibilidad con un drafter de decodificacion especulativa DFlash2 opcional. La licencia del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos por capa, con cabeza MTP y torre de vision |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 200k con el motor de servido del autor (K/V en RAM); 64k con cache K/V de 4 bits en GPU en ExLlamaV3 estandar |
| Tipos de cuantizacion | EXL3 a 2,105 bits por peso almacenados (9,45 GB de pesos de texto); torre de vision en 6 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa y aproximadamente 3.000 millones de parametros activos por token, lo que permite un coste de computo por token mucho menor que un denso de 35B. Esta cuantizacion EXL3 conserva la totalidad de los expertos (sin pruning ni offload) y anade una cabeza MTP (multi-token prediction) y una torre de vision de 6 bits empaquetada en los shards principales. El repo incluye ademas una tabla de n-gramas de 10,56 GB que se mapea en memoria y no consume VRAM.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni las fases de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. En cuanto a la innovacion tecnica de esta publicacion, destaca el formato EXL3 de ExLlamaV3 y la posibilidad de usar un drafter DFlash2 de decodificacion especulativa (0,46 GB) que, segun el autor, alcanza una aceptacion de borrador de aproximadamente el 45% con velocidades de decodificacion observadas de 180-260 tokens por segundo. El autor advierte que la calibracion de Lite no fue disenada para 2,105 bits por peso, lo que explica la perdida de calidad frente a v2.

## Capacidades

- Generacion de texto conversacional, con el chat general como el area mas debil segun el autor.
- Generacion de codigo en multiples lenguajes (Python, C++, JavaScript/TypeScript, Go, Rust, Ruby y Elixir en las pruebas del autor).
- Razonamiento agentico de corto y largo plazo, incluido el uso en sesiones largas (hasta 64k tokens en las pruebas de calibracion).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision de 6 bits incluida.
- Modo de razonamiento configurable mediante el parametro reasoning_effort (por ejemplo, "low").
- Soporte de decodificacion especulativa con el drafter DFlash2 opcional.
- Compatibilidad con plantilla de chat Qwen4 y tokens especiales propios (<|im_end|>).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para GPUs de 12 GB: el modelo puede generar funciones y parches en varios lenguajes dentro de una RTX 4080 SUPER, con un coste de VRAM de aproximadamente 10,4 GiB en ExLlamaV3 estandar, lo que lo hace viable en estaciones de trabajo de consumo.
- Agente de automatizacion de tareas de desarrollo: con contexto de hasta 200k tokens usando el motor del autor (K/V en RAM), puede mantener sesiones largas de refactorizacion o depuracion sin perder el hilo.
- Generacion de codigo en pipelines de CI/CD: el bajo coste por token del MoE (3B activos) y la velocidad de 180-260 t/s con drafter permiten integrarlo en verificaciones automatizadas o generacion de tests.
- Prototipado rapido de asistentes multi-turno: la ventana de contexto larga y el modo de razonamiento configurable permiten construir chatbots tecnicos con historial extenso.
- Procesamiento de capturas y diagramas tecnicos: la torre de vision permite extraer texto o describir imagenes de interfaces, aunque el autor no la ha evaluado en benchmarks.
- Experimentacion e investigacion en cuantizacion extrema: sirve como caso de estudio de hasta donde se puede comprimir un MoE de 35B sin podar expertos, con metricas KL frente a BF16 publicadas.
- Despliegue en entornos con VRAM limitada y RAM abundante: el esquema de cache K/V en RAM del motor del autor permite contextos de 200k con solo 0,12 GiB de indice en GPU.

## Benchmarks y rendimiento

Metricas de divergencia frente a BF16 publicadas por el autor (160k tokens, 8 dominios, KV en FP16; menor KL y mayor top-1 es mejor):

| Metrica | Lite | v2 | Unsloth UD-IQ1_S |
|---|---:|---:|---:|
| Pesos de texto | 9,45 GB | 11,57 GB | 9,75 GB |
| KL macro | 0,1650 | 0,0948 | 0,1545 |
| Top-1 | 89,37% | 91,93% | 89,07% |
| Codigo | 0,0614 | 0,0383 | 0,0705 |
| Agentico corto | 0,1242 | 0,0816 | 0,1151 |
| Sesiones | 0,0704 | 0,0349 | 0,0748 |
| Chat en ingles | 0,2889 | 0,1578 | 0,2557 |

Prueba de codigo en vivo (15 tareas en Python, C++, JS/TS, Go y Rust, 4 muestras por tarea, T=1, top_p=0,95, top_k=20, effort=low, tope de 16k):

| Modelo | Aciertos por ejecucion /15 | Total /60 | Tokens por peticion | Topes alcanzados |
|---|---|---:|---:|---:|
| Lite | 10, 10, 9, 9 | 38 | 1.202 | 0 |
| v2 | 8, 7, 11, 11 | 37 | 973 | 0 |
| v2 (repeticion) | 14, 9, 10, 10 | 43 | 945 | 0 |

El autor califica estas ejecuciones como exploratorias y senala que no establecen un ganador, ya que el motor midio la decodificacion especulativa al arrancar y las dos ejecuciones de v2 produjeron respuestas distintas con las mismas semillas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,38 GiB de pico con ExLlamaV3 1.7.0 estandar y cache K/V de 4 bits en GPU a 64k; aproximadamente 10.010 MiB de pico de proceso con el motor del autor (contexto de 200k, K/V en RAM, indice de 0,12 GiB en GPU, DFlash2).
- GPU objetivo: 12 GB de VRAM; el autor midio en una RTX 4080 SUPER.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (RTX 4080 SUPER, RTX 4070 Ti, RTX 3060 de 12 GB), con margen limitado (282 MiB por encima de un objetivo de 9,5 GiB de proceso), por lo que hay que reservar espacio para el escritorio y otras aplicaciones.
- Despliegue: ExLlamaV3 1.7.0 o superior (libreria exllamav3); el drafter DFlash2 opcional requiere los taps Qwen4 del motor del autor, ya que ExLlamaV3 estandar pierde aceptacion.
- Almacenamiento: 20,57 GB de descarga total (9,45 GB de texto, 0,56 GB de vision, 10,56 GB de tabla de n-gramas mapeada en memoria).
- Latencia y throughput: 180-260 t/s observados en decodificacion con drafter en la RTX 4080 SUPER del autor; sin datos de latencia por peticion.
- Muestreador recomendado: temperature=1,0, top_p=0,95, top_k=20, reasoning_effort="low".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Calidad (KL macro) |
|---|---|---|---:|---|---:|
| Qwen4-35B-A3B-EXL3-Lite | 35B totales, ~3B activos | 64k-200k | EXL3, 9,45 GB texto | Apache-2.0 | 0,1650 |
| Qwen4-35B-A3B-EXL3-2.0bpw-v2 | 35B totales, ~3B activos | 64k-200k | EXL3, 11,57 GB texto | Apache-2.0 | 0,0948 |
| Unsloth UD-IQ1_S | 35B totales, ~3B activos | No disponible | GGUF, 9,75 GB texto | Apache-2.0 | 0,1545 |

Frente a Unsloth UD-IQ1_S, de tamano similar, Lite es mejor en codigo y sesiones largas y peor en agentico corto, chat y KL macro; el autor los considera aproximadamente equivalentes en conjunto. No se dispone de datos de la version BF16 del modelo base para comparar rendimiento absoluto.

## Limitaciones y advertencias

- Calidad degradada: la KL macro de Lite (0,1650) es claramente superior a la de v2 (0,0948), y el chat en ingles es el area mas afectada (0,2889 frente a 0,1578).
- Calibracion no disenada para 2,105 bits por peso: el autor advierte que Lite es experimental y debe validarse en las tareas propias antes de usarlo en produccion.
- Recomendacion del autor: usar v2 si cabe en la GPU; Lite es la opcion de compromiso para 12 GB.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable en un modelo con compresion agresiva.
- La torre de vision de 6 bits no fue evaluada en benchmarks por el autor.
- Los resultados de codigo en vivo son exploratorios y no establecen un ganador frente a v2.
- Las mediciones de memoria se hicieron en una unica RTX 4080 SUPER; no garantizan el ajuste en cualquier GPU de 12 GB.
- Idiomas soportados no disponibles; el chat en ingles ya es el punto debil, por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 del modelo base, sin restricciones comerciales conocidas; conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- Requiere ExLlamaV3 1.7.0 o superior; el drafter DFlash2 solo funciona con el motor del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion v2 del mismo autor: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2
- Drafter DFlash2: https://huggingface.co/toriset/Qwen4-35B-A3B-DFlash2-EXL3-6.0bpw
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
