# Slomin/Potato-CODER-24GB

## Resumen

Potato-CODER-24GB es una cuantización GGUF de Qwen3.8-27B, un modelo de lenguaje y visión de 27.320.697.856 parámetros desarrollado originalmente por Qwen y post-entrenado por UkisAI bajo el nombre Swift-Qwen3.8-27B para reducir la longitud de razonamiento. El autor de esta ficha (Slomin) no entrena nada: su aportación es una receta de cuantización calibrada específicamente para código (imatrix de coding, incluida la cabeza de salida) y un conjunto de ajustes de despliegue medidos de extremo a extremo.

El objetivo declarado es que un modelo de 27B con visión y ventana de 262.144 tokens quepa en una única tarjeta de 24 GB, tanto en NVIDIA (CUDA) como en AMD Radeon (Vulkan), manteniendo activa la decodificación especulativa por multi-token prediction (MTP). El modelo ocupa 13,7 GiB en disco (cabeza MTP incluida) más 0,6 GiB del proyector de visión en Q8_0, y alcanza un pico de 23.956 MiB de VRAM en una RTX 3090 con un turno de 261.808 tokens y una imagen de 8 MP.

La relevancia actual está en la combinación de contexto extremo, visión y especulación en hardware de consumo: la rama de llama.cpp del autor añade `--mmproj-swap-draft`, que mantiene el proyector fuera de la GPU y lo intercambia temporalmente por el contexto de draft cuando llega una imagen, con un coste de aproximadamente medio segundo por imagen y nulo en turnos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen35 híbrida (DeltaNet + atención completa cada 4 capas), 64 bloques + bloque MTP |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (receta "B3": `output.weight` en Q5_K, resto IQ4_XS, imatrix de coding; 4,31 bits/peso); proyector de visión Q8_0 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | swift-open-license-1.0 (modelo); Apache 2.0 para el modelo base |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.8-27B: un transformer híbrido Qwen35 que alterna capas DeltaNet con capas de atención completa cada cuatro capas, con 64 bloques más un bloque MTP dedicado a multi-token prediction. La torre de visión es la original de Qwen3.8-27B, sin modificar; el autor solo la recuantiza a Q8_0 desde el proyector F16 de UkisAI.

No hay entrenamiento en esta publicación. El post-entrenamiento de UkisAI sobre Qwen3.8-27B se orientó a acortar el razonamiento, y Slomin aplica después una cuantización IQ4_XS con matriz de importancia calibrada sobre código, incluyendo la cabeza de salida en esa calibración y elevando `output.weight` a Q5_K. El resultado son 4,31 bits por peso. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica relevante no está en los pesos sino en el despliegue: la rama `potato-os/llama.cpp` incorpora `--mmproj-swap-draft`, que presta la VRAM del contexto de draft a un proyector temporal en GPU cuando llega una imagen y la recupera después, y kernels de flash-attention q8_0/q5_0 compilados para la caché KV de 8 bits en claves y 5 bits en valores con la que se sirve el modelo.

## Capacidades

- Generación de texto y razonamiento con modo thinking y control de esfuerzo (`reasoning_effort`, con valores como `medium` en la configuración de referencia).
- Generación y edición de código, con evaluación específica en LiveCodeBench-80.
- Comprensión de imágenes: pipeline `image-text-to-text`, torre de visión de Qwen3.8-27B y proyector Q8_0; el modelo procesa imágenes de hasta 8 MP en las pruebas del autor.
- Contexto largo real: sesiones de 190k y 250k tokens con tareas ejecutables verificadas.
- Decodificación especulativa MTP con profundidad de draft 3, integrada en el GGUF y soportada por llama.cpp estándar.
- Soporte de plantilla de chat Jinja (`--jinja`) y parámetros de muestreo recomendados (temp 1.0, top-p 0.95, top-k 20, min-p 0.0).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Capacidades multilingües limitadas a inglés y chino.
- Tool calling y razonamiento multi-paso: no se documentan explícitamente en la información disponible.

## Casos de uso

- Asistencia de código en local con contexto de repositorio completo: con 262.144 tokens de ventana se puede cargar un árbol de proyecto entero, varios ficheros de test y el historial de una sesión de depuración en un solo turno, sin recuperación por trozos. El autor verifica tareas ejecutables tras sesiones reales de 190k y 250k tokens (8/8 y 6/8).
- Estación de trabajo de desarrollador con una sola GPU de 24 GB: una RTX 3090 o una RX 7900 XTX bastan para servir el modelo con visión y contexto completo, lo que permite integrarlo en el flujo diario sin depender de APIs externas ni de clústeres.
- Revisión de código con capturas de pantalla: al aceptar entrada de imagen, el modelo puede analizar diagramas de arquitectura, mensajes de error capturados o maquetas de interfaz junto al código correspondiente, con un sobrecoste de aproximadamente medio segundo por imagen por el intercambio del proyector.
- Servidor de inferencia para equipos pequeños: `llama-server` expone una API HTTP local en `127.0.0.1:8080` con plantilla Jinja, adecuada para conectar editores, bots de revisión o scripts internos sin salir de la red local.
- Procesamiento de documentación técnica extensa: manuales, especificaciones o bases de código de más de 200k tokens se pueden resumir o consultar en un único contexto, con velocidades de decodificación de 43 tok/s a 190k y 29 tok/s a 262k en una RTX 3090.
- Despliegue en hardware AMD: la ruta Vulkan documentada (96 tok/s en decodificación corta, 22.664 MiB de pico a 262k en una RX 7900 XTX) permite usar el modelo en estaciones Radeon sin CUDA.
- Evaluación comparativa de cuantizaciones: la model card publica controles frente a una receta IQ4_XS estándar de la misma familia y frente a caché f16 en dos tarjetas, lo que sirve como referencia para decidir entre velocidad y fidelidad numérica en producción.

## Benchmarks y rendimiento

| Benchmark / metrica | Potato-CODER-24GB | Referencia indicada por el autor |
|---|---|---|
| LiveCodeBench-80 (medium effort, tope 16k) | 63/80 | 60/80 con IQ4_XS de receta estándar y caché q8 (dentro del ruido de ±5 puntos) |
| LiveCodeBench-80, tier difícil | 8/20 | no disponible |
| Tareas ejecutables tras sesión de 190k | 8/8 | 8/8 con control de caché f16 en dos tarjetas |
| Tareas ejecutables tras sesión de 250k | 6/8 | 7/8 con control de caché f16 en dos tarjetas |
| Decodificación, RTX 3090, MTP activo | 86 tok/s corto; 64 a 33k; 55 a 75k (thinking); 43 a 190k; 29 a 262k | no disponible |
| Prefill, RTX 3090 | 990 tok/s a 33k; 470 tok/s a 262k | no disponible |
| Decodificación, RX 7900 XTX (Vulkan), MTP activo | 96 tok/s corto; 58 a 33k; 50 a 75k (thinking); 39 a 190k; 24 a 262k | no disponible |
| Prefill, RX 7900 XTX | 746 tok/s a 33k; 371 tok/s a 262k | no disponible |
| VRAM pico, RTX 3090 | 23.956 MiB (turno de 261.808 tokens + imagen de 8 MP; 169 MiB libres) | no disponible |
| VRAM pico, RX 7900 XTX | 22.664 MiB a 262k (1,9 GiB libres) | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites estándar para este modelo.

## Requisitos de hardware

- VRAM: 13,7 GiB de pesos del modelo (cabeza MTP incluida) más 0,6 GiB del proyector de visión en Q8_0. El pico medido con contexto completo es de 23.956 MiB en RTX 3090 y 22.664 MiB en RX 7900 XTX.
- Para el contexto completo en una sola tarjeta de 24 GB son obligatorios todos estos ajustes: caché KV con claves de 8 bits y valores de 5 bits (`-ctk q8_0 -ctv q5_0`), profundidad de draft MTP 3, micro-batch 256, proyector en Q8_0 e intercambio por imagen (`--mmproj-swap-draft`).
- GPU recomendadas: RTX 3090 (medida por el autor), RTX 20xx a 40xx con driver 551+ y RTX 50xx con driver 580+ en Windows; RX 7900 XTX en Vulkan. En Linux, driver NVIDIA 570+.
- Cabe en GPU de consumo de 24 GB; no se documenta funcionamiento en tarjetas de menos VRAM ni con offload parcial a RAM.
- Despliegue: exclusivamente llama.cpp, y para el contexto completo y el intercambio de proyector se requiere la rama `potato-os/llama.cpp` (stock `master` más las adiciones). Las compilaciones estándar de llama.cpp no soportan `--mmproj-swap-draft`; sí soportan la cabeza MTP embebida. Se distribuyen binarios precompilados para Linux x64 CUDA 12.8, Windows x64 CUDA 12.4 y Windows x64 CUDA 13.4, además de scripts `serve-potato.bat` y `serve-potato-amd.bat`.
- Throughput y latencia: ver la tabla de benchmarks. El intercambio del proyector añade aproximadamente medio segundo por imagen y nada en turnos de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Potato-CODER-24GB | 27,3B | 262.144 | IQ4_XS, 13,7 GiB + 0,6 GiB proyector | swift-open-license-1.0 | Visión y MTP en una tarjeta de 24 GB; LiveCodeBench-80 63/80 |
| Qwen3.8-27B (base) | 27,3B | 262.144 | safetensors (no cuantizado en esta ficha) | Apache 2.0 | Modelo original de Qwen; sin el post-entrenamiento de UkisAI ni la imatrix de código |
| Swift-Qwen3.8-27B (UkisAI) | 27,3B | 262.144 | safetensors / F16 | no disponible | Post-entrenado para razonamiento más corto; origen directo de esta cuantización |
| IQ4_XS de receta estándar de la misma familia | 27,3B | 262.144 | IQ4_XS con caché q8 | no disponible | 60/80 en LiveCodeBench-80, dentro del ruido de ±5 puntos frente a este modelo |

## Limitaciones y advertencias

- Solo inglés y chino: no hay soporte declarado de castellano ni de otros idiomas, lo que limita su uso en producción en España sin evaluación previa.
- La licencia es swift-open-license-1.0, no Apache 2.0: es necesario revisar el fichero `LICENSE` del repositorio antes de cualquier uso comercial. El modelo base sí es Apache 2.0, pero la licencia del post-entrenamiento y de esta distribución es distinta.
- Los pesos están cuantizados a 4,31 bits por peso: la model card reconoce que la diferencia frente a una receta estándar (63/80 frente a 60/80) está dentro del ruido del benchmark, y el control con caché f16 obtiene 7/8 frente a 6/8 en sesiones de 250k, lo que sugiere cierta pérdida de fidelidad en contextos muy largos.
- El contexto completo en 24 GB depende de una combinación estricta de ajustes; desviarse de ella (por ejemplo, caché KV en f16 o micro-batch mayor) hace que el modelo no quepa en la tarjeta.
- El despliegue recomendado exige una rama no oficial de llama.cpp: introduce dependencia de mantenimiento de terceros y riesgo de divergencia respecto a upstream, aunque el autor indique que se mantiene rebasada.
- No se han publicado resultados de benchmarks generales (MMLU, GSM8K y similares) en la información disponible, por lo que la evaluación de capacidades fuera de código es limitada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse antes de usar el modelo en dominios sensibles.
- El número de descargas (432) y de likes (1) es bajo, y la versión es v1.0-rc1: se trata de una publicación reciente y poco contrastada por la comunidad.
- El modelo se distribuye con `preserve_thinking: false` como valor recomendado en la plantilla de chat; conviene revisar el efecto de esta opción en flujos que dependan del razonamiento intermedio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Slomin/Potato-CODER-24GB
- Modelo base post-entrenado: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Rama de llama.cpp del autor: https://github.com/potato-os/llama.cpp
- Binarios precompilados: https://github.com/potato-os/llama.cpp/releases
- llama.cpp upstream (runtime CUDA y releases): https://github.com/ggml-org/llama.cpp/releases
