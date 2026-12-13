# robrrrrt/Qwen4-35B-A3B-oQ3.5h-v2-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-v2-mtp es una cuantización de precisión mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario robrrrrt. Se trata de un checkpoint orientado al ecosistema MLX (Apple silicon) que reduce el peso del modelo base mediante la herramienta oQ de oMLX, con un promedio efectivo de 4,178 bits por peso (excluyendo la tabla de embeddings N-gram) o 4,474 bits por peso para el checkpoint completo. El modelo base es un MoE con 35B parámetros nominales y 3B activos por token; el checkpoint cuantizado contiene 27.228.957.403 parámetros almacenados y ocupa 31,8 GB en disco.

La relevancia de esta ficha es doble: por un lado documenta el estado del arte en cuantización mixta asistida por GPU (el checkpoint se generó en una NVIDIA H200 con el backend CUDA de MLX, no en un Mac), y por otro ilustra las limitaciones prácticas de estos artefactos, que requieren builds específicas de oMLX y no cargan con mlx-lm ni mlx-vlm estándar. El autor lo marca explícitamente como beta y sin benchmarks de calidad publicados.

El checkpoint incluye la cabeza MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre de 2026, que acelera la decodificación, y el tower de visión del modelo base. Está pensado para inferencia en Apple silicon con memoria unificada de 36 GB o superior, y su ventana de contexto efectiva depende de la RAM disponible por la tabla de lookup N-gram de 12,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP y tower de visión |
| Parametros totales | 27.228.957.403 almacenados (modelo base nominal: 35B, 3B activos) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | 1024K tokens (límite del modelo); efectivo según RAM del equipo |
| Tipos de cuantizacion | Precisión mixta oQh v2 con códigos trellis; media efectiva 4,178 bits/peso (sin tabla N-gram) y 4,474 bits/peso (checkpoint completo); etiquetado como 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, al que se le añade una cabeza MTP (multi-token prediction) para decodificación especulativa y un tower de visión. Esta cuantización no reentrena el modelo: parte de los pesos en bfloat16 de la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8` y aplica cuantización de precisión mixta con el writer oQh v2 de oMLX v0.8.6rc1, sobre una rama de desarrollo (`feat/standalone-cuda-oqh`) que no es una release oficial.

El proceso técnico es destacable: las matrices de Gram y el error feedback se calcularon con el backend CUDA de MLX en una NVIDIA H200 de 140 GiB, la búsqueda trellis corrió en un helper CUDA y las factorizaciones en CPU con NumPy. La calibración usó 128 muestras de 512 tokens y se forzó `MLX_ENABLE_TF32=0` para que todas las matmul en float32 se ejecutaran a precisión completa, lo que implica que el resultado no es byte-idéntico a una conversión hecha en un Mac con GPU de clase M5. Los expertos enrutados se almacenan como códigos trellis oQh v2 (`tq_words`, signos de rotación y escalas de fila por experto), un layout que solo leen builds de oMLX compatibles con oQh v2.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código: en las pruebas del autor resolvió 8 de 10 tareas pequeñas de programación con tests propios (falló en separación de CSV y frecuencia de palabras).
- Procesamiento de visión: el tower de visión está incluido en el checkpoint.
- Decodificación especulativa mediante la cabeza MTP incluida (actualización de Qwen del 7 de diciembre de 2026), con una tasa de aceptación de tokens draft del 77–93 % según el autor.
- Capacidades multilingües: no disponible en la información proporcionada (los idiomas del modelo base no se detallan).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Apple silicon: con 30,10 GB cargados y 170–190 tokens/s de decodificación en un M5 Max de 48 GB, el modelo es viable para autocompletado, refactorización y generación de tests en un flujo de desarrollo sin conexión, siempre que se acepte su tasa de acierto observada (8/10 en tareas pequeñas).
- Procesamiento de documentos largos con contexto extendido: la ventana de 1024K tokens del modelo base permite analizar repositorios o expedientes completos; en un Mac de 64 GB con la tabla N-gram en SSD se alcanza el contexto completo, y en 48 GB se llega a 719K tokens.
- Análisis de imágenes y documentos escaneados: el tower de visión incluido permite tareas de descripción de imágenes o extracción de información de capturas y PDFs renderizados, ejecutadas íntegramente en el equipo.
- Prototipado de agentes con decodificación rápida: la cabeza MTP con aceptación del 77–93 % reduce el coste por token generado, lo que resulta útil en bucles de agente con muchas llamadas cortas.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia reproducible para investigadores que comparan layouts oQh v1 frente a v2, precisión mixta frente a uniforme, o conversión en CUDA frente a conversión en Metal.
- Inferencia privada en estaciones de trabajo Apple: al no requerir GPU dedicada ni servicios en la nube, encaja en entornos con requisitos de confidencialidad donde el texto no puede salir del dispositivo.
- Generación de código en pipelines internos: para integraciones en CI/CD sería necesario verificar primero el soporte de tool calling del modelo base, dato no disponible en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente que no hay benchmarks de calidad y que las pruebas realizadas son de carga y generación. Los únicos datos medidos son de rendimiento en inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Tamano cargado | 30,10 GB | oMLX 0.8.6rc1, M5 Max 48 GB |
| Velocidad de decodificacion | 170–190 tokens/s | batch 1, memory guard agresivo |
| Aceptacion de tokens MTP | 77–93 % | decodificacion especulativa |
| Tareas de codigo superadas | 8 de 10 | tests propios del autor |
| Parser ISO-8601 | 3 de 4 ejecuciones correctas | sampling recomendado, temperatura 1.0 |
| KV cache | ~2,5 GiB por 128K tokens | fp16 |

## Requisitos de hardware

- VRAM/RAM estimada: 30,10 GB de modelo cargado más la tabla N-gram (12,8 GB si reside en RAM). Con la tabla en RAM se necesitan al menos 48 GB de memoria unificada; con la tabla en SSD, 36 GB como mínimo.
- Memoria unificada por equipo (memory guard balanced de oMLX): 24 GB no cabe; 36 GB alcanza 154K tokens (límite 2/3) o 295K (límite 75 %) con tabla en SSD; 48 GB alcanza 79K con tabla en RAM o 719K con tabla en SSD; 64 GB alcanza 644K en RAM o 1024K completo en SSD; 96 GB alcanza 1024K completo en ambos modos.
- GPU recomendadas: Apple silicon de clase M5 Max o superior con 48 GB o más. El autor probó en un M5 Max de 48 GB con macOS 27.2.1.
- GPU consumer: no está pensado para GPU NVIDIA o AMD consumer; el formato es MLX y requiere el runtime de Apple. La cuantización se generó en una H200, pero el artefacto no es para inferencia en CUDA.
- Opciones de despliegue: exclusivamente oMLX (build que lea oQh v2; la app 0.8.6rc1 con build local funcionó). No carga con mlx-lm ni mlx-vlm estándar. Requiere activar Trust remote code y el paquete `xgrammar`.
- Latencia y throughput: 170–190 tokens/s de decodificación en M5 Max de 48 GB, batch 1. No hay datos de throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-v2-mtp (este) | 27,2B almacenados (35B/3B activos) | 1024K | oQh v2 mixta, ~4,2–4,5 bits/peso | Apache 2.0 | MLX, solo oMLX con oQh v2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1024K | bfloat16 | Apache 2.0 | Safetensors, ecosistema estándar |
| Otras cuantizaciones del mismo base | no disponible | 1024K | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks que permitan comparar calidad frente a otras cuantizaciones del mismo modelo base ni frente a alternativas de tamaño similar.

## Limitaciones y advertencias

- Estado beta: el autor lo declara explícitamente y no hay benchmarks de calidad; las pruebas son de carga y generación.
- Compatibilidad restringida: solo carga en builds de oMLX que lean oQh v2; mlx-lm y mlx-vlm estándar fallan. Requiere Trust remote code y `xgrammar`.
- Procedencia no oficial: la herramienta de conversión es una rama de desarrollo (`feat/standalone-cuda-oqh`, 22 commits sobre upstream), no una release de oMLX.
- Reproducibilidad: la conversión se hizo en CUDA con TF32 desactivado, por lo que no es byte-idéntica a una conversión en Mac; los resultados pueden diferir de otras copias del mismo modelo.
- Calidad observada limitada: 8/10 en tareas pequeñas de código y 3/4 en el parser ISO-8601; con decodificación greedy generó un parser con un bug (leyó un grupo de regex no definido). El autor recomienda usar el sampling de `generation_config.json`.
- Contexto efectivo dependiente del hardware: aunque el modelo soporta 1024K, en la práctica la ventana se reduce según la RAM y el modo de la tabla N-gram (por ejemplo, 79K en un Mac de 48 GB con tabla en RAM).
- Idiomas, sesgos y riesgo de alucinación: no disponibles en la información proporcionada; deben evaluarse contra el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las dependencias de oMLX antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ3.5h-v2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Rama de cuantización CUDA: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor helper CUDA: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
