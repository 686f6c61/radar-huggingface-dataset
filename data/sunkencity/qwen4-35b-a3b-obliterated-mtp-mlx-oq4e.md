# sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ4e

## Resumen

`Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ4e` es una cuantización de 4,96 bits por peso (formato oQ4e) del modelo Qwen4-35B-A3B en su variante "OBLITERATED", una versión abliterada (sin los mecanismos de rechazo del modelo original) publicada por el usuario `OBLITERATUS`. La ficha la mantiene `sunkencity` y está empaquetada específicamente para Apple Silicon mediante la librería MLX, con un único directorio que incluye el modelo de lenguaje, el codificador de visión, el embedding n-gram y la cabeza oficial de predicción multi-token (MTP) para decodificación especulativa.

El modelo es un MoE de 35B parámetros totales con 3B activos por token (de ahí "A3B"), multimodal (image-text-to-text) y con soporte de razonamiento en modo thinking. La relevancia de esta ficha concreta es de ingeniería: el autor publica mediciones reproducibles en un MacBook Pro con M4 Max y 128 GB de memoria, comparando esta build de 35,2 GB frente al GGUF Q8_0 de 60,6 GB ejecutado sobre llama.cpp, con mejoras de velocidad de entre 1,39× y 1,92× según la tarea y el uso de MTP.

La información disponible es la de la model card del repositorio; no hay acceso a la ficha del modelo base ni a resultados de benchmarks académicos, por lo que todos los datos de rendimiento que se citan son mediciones de velocidad y fidelidad de cuantización realizadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal con cabeza MTP; transformer, detalles de capas no disponibles |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible (la model card menciona pruebas con prompts de 9.200 tokens y memoria medida a 16k de contexto) |
| Tipos de cuantización | oQ4e (4,96 bits por peso, MLX); existen builds hermanas oQ6e (6,86 bpw) y oQ8e (8,74 bpw), además de GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 35,2 GB en total |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, con capacidades multimodales (pipeline `image-text-to-text`) y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. Esta ficha es una cuantización de ese modelo base: no hay información sobre el entrenamiento original (número de tokens, composición del dataset, si hubo RLHF o DPO) en la información proporcionada.

La innovación técnica destacable de esta build es el empaquetado en un solo directorio de todos los componentes (modelo de lenguaje, codificador de visión, embedding n-gram y cabeza MTP con los pesos actualizados de Qwen del 7-8 de diciembre de 2026) y la cuantización oQ4e a 4,96 bits por peso, que reduce el tamaño un 42% frente al GGUF Q8_0. El autor reporta que la perplejidad en WikiText-2 (6,575) queda dentro del error de medición del GGUF (6,559 ± 0,17), mientras que en código Python (1,589 frente a 1,557) queda fuera del intervalo (± 0,02), con un 89,7% y un 95,2% de coincidencia en el token más probable frente al GGUF. La variante "OBLITERATED" implica que el modelo base ha sido abliterado, es decir, se han eliminado o reducido los mecanismos de rechazo, lo que afecta al comportamiento de seguridad pero no a la arquitectura.

## Capacidades

- Generación de texto y razonamiento, con modo thinking (la model card menciona "default thinking mode").
- Generación de código: la model card incluye pruebas de escritura de módulos Python con tests.
- Comprensión de imágenes: pipeline `image-text-to-text`, con codificador de visión incluido y 4 de 4 comprobaciones de lectura de imagen superadas.
- Resumen y procesamiento de documentos largos: se han medido prompts de 9.200 tokens.
- Decodificación especulativa mediante cabeza MTP propia, que acelera la generación sin cambiar el contenido.
- Capacidades multilingües: solo inglés declarado.
- Tool calling / function calling y soporte de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en 33-34 GB de memoria a 16k de contexto, por lo que es viable en equipos con 64 GB o más de memoria unificada, ejecutado con MLX u oMLX, sin depender de la nube.
- Generación de código en local: la model card mide 116,5 tokens/s escribiendo un módulo Python con tests (175,5 tokens/s con MTP), lo que lo hace adecuado para autocompletado y generación de tests en un flujo de desarrollo individual.
- Resumen de documentos largos: con prompts de 9.200 tokens procesados a 1.558 tokens/s de lectura y 104,4-141,5 tokens/s de generación, sirve para resumir informes o documentación técnica extensa en local.
- Análisis de imágenes y documentos escaneados: al incluir el codificador de visión y superar las 4 comprobaciones de lectura de imagen, puede extraer información de capturas o páginas escaneadas en un pipeline local.
- Prototipado de agentes y razonamiento multi-paso: el modo thinking y la ventana de contexto permiten cadenas de razonamiento largas, aunque el soporte de tool calling no está documentado.
- Evaluación de cuantizaciones y reproducibilidad: el repositorio incluye `results/` y `reproduce/` con scripts y resultados brutos, útil para investigadores que quieran replicar las mediciones de velocidad y fidelidad en su propio hardware.
- Uso en entornos con restricciones de contenido: al ser una variante abliterada, se plantea para aplicaciones donde los filtros del modelo original son un obstáculo, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos publicados son mediciones de velocidad y fidelidad de cuantización realizadas por el autor en un MacBook Pro M4 Max con 128 GB de memoria el 17 de diciembre de 2026:

| Métrica | GGUF Q8_0 (llama.cpp) | oQ4e (oMLX) | Mejora |
|---|---|---|---|
| Ensayo, 400 tokens, thinking off | 68,8 tok/s | 117,1 tok/s | 1,70× |
| Ensayo con MTP | 65,6 tok/s | 125,6 tok/s | 1,92× |
| Módulo Python con tests | 68,8 tok/s | 116,5 tok/s | 1,69× |
| Módulo Python con tests, MTP | 105,7 tok/s | 175,5 tok/s | 1,66× |
| Resumen de documento de 9.200 tokens | 67,2 tok/s | 104,4 tok/s | 1,55× |
| Resumen con MTP | 87,0 tok/s | 141,5 tok/s | 1,63× |
| Lectura de prompt de 9.200 tokens | 1.121 tok/s | 1.558 tok/s | 1,39× |
| Time to first token (prompt de 9.200 tokens) | 8,22 s | 5,91 s | 1,39× antes |

| Métrica de fidelidad | GGUF Q8_0 | oQ4e |
|---|---|---|
| Perplejidad WikiText-2 | 6,559 | 6,575 |
| Perplejidad código Python | 1,557 | 1,589 |
| Coincidencia de token más probable (WikiText-2 / Python) | referencia | 89,7% / 95,2% |
| Batería de tareas graduadas | 24/24 | 24/24 |
| Comprobaciones de lectura de imagen | 4/4 | 4/4 |

## Requisitos de hardware

- VRAM/memoria unificada: 33-34 GB en ejecución con 16k de contexto, según la medición del autor; el repositorio ocupa 35,2 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 48-64 GB; las mediciones se hicieron en un MacBook Pro M4 Max con 128 GB.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: runtime oMLX (recomendado por el autor; en LM Studio hay que seleccionar el motor oMLX), LM Studio. La model card advierte de que con el motor MLX por defecto de LM Studio la build hermana de 6 bits fue más lenta que el GGUF (62 tok/s).
- Latencia y throughput: 117,1 tok/s en generación de ensayo y 1.558 tok/s de lectura de prompt en el M4 Max citado; time to first token de 5,91 s con un prompt de 9.200 tokens.
- Requisito adicional: el modelo necesita Trust Remote Code activado, porque el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio (idéntico byte a byte al del repositorio oficial de Qwen, según el autor).

## Comparativa con modelos similares

| Build | Tamaño | Bits por peso | Ensayo (tok/s) | Código (tok/s) | Licencia | Formato |
|---|---|---|---|---|---|---|
| oQ4e (esta ficha) | 35,2 GB | 4,96 | 117,1 | 116,5 | Apache 2.0 | MLX |
| oQ6e | 48,7 GB | 6,86 | 106,0 | 106,1 | Apache 2.0 | MLX |
| oQ8e | 62,1 GB | 8,74 | 100,8 | 100,5 | Apache 2.0 | MLX |
| GGUF Q8_0 | 60,6 GB | 8,51 | 68,8 | 68,8 | Apache 2.0 | GGUF (llama.cpp) |

El autor recomienda oQ6e como la opción equilibrada (coincide con 8 bits en todas las comprobaciones realizadas y es 13 GB más pequeña que oQ8e), mientras que oQ4e es la más rápida y pequeña, con una deriva medible en las predicciones frente a 8 bits. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos y seguridad: la variante "OBLITERATED" está abliterada, es decir, se han eliminado los mecanismos de rechazo; puede generar contenido que el modelo original rechazaría. No hay evaluación de seguridad publicada en la información disponible.
- Alucinación: no hay datos específicos; la cuantización a 4,96 bits introduce una deriva medible frente a 8 bits (89,7% de coincidencia de token más probable en WikiText-2), lo que puede aumentar la probabilidad de errores en tareas sensibles a la precisión.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado.
- Contexto: la longitud máxima no está especificada; las mediciones se hicieron a 16k de contexto.
- Licencia: Apache 2.0, permite uso comercial, pero el modelo base es una modificación abliterada de un modelo Qwen cuyos términos originales no se detallan en la información disponible.
- Producción: requiere Trust Remote Code activado (ejecución de código Python del repositorio), lo que supone un riesgo de seguridad en entornos gestionados; el rendimiento depende del runtime oMLX y no está garantizado con otros motores MLX.
- Hardware: exclusivo de Apple Silicon; no hay soporte para CUDA ni para GPU consumer NVIDIA en este formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ4e
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Build hermana oQ6e: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e
- Build hermana oQ8e: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ8e
- Build GGUF: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Resultados brutos: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ4e/tree/main/results
- Scripts de reproducción: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ4e/tree/main/reproduce
