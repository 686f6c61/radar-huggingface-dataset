# pcteja/Gemma-4-E2B-CPU-Optimized

## Resumen

Gemma 4 E2B CPU Optimized es un perfil de despliegue publicado por el usuario pcteja sobre el modelo base google/gemma-4-E2B-it de Google. No se trata de un fine-tune ni de una nueva versión del modelo, sino de una réplica byte a byte de la cuantización GGUF realizada por Unsloth, acompañada de configuraciones de ejecución probadas, scripts de lanzamiento y evidencia de benchmarks de latencia orientados a inferencia en CPU sin GPU dedicada. El repositorio incluye el checkpoint UD-IQ2_M de 2,13 GiB y utilidades para levantar un servidor llama.cpp con chat local en el navegador.

El objetivo declarado es habilitar conversaciones multi-turno cortas en inglés sobre hardware de bajos recursos, con un consumo máximo medido de 2,31 GiB de RAM del proceso servidor. La ficha también documenta un perfil anterior de "CPU Voice Lab" con decodificación especulativa mediante multi-token prediction y un borrador Q4_0, que reduce la latencia de primera respuesta y de respuesta completa en comparación con una línea base de cuatro hilos sin drafter.

Los parámetros totales reportados en safetensors ascienden a 4.647.450.147, aunque el tamaño del repositorio es de 2,3 GB, coherente con la cuantización de 2 bits. El contexto documentado en el perfil Lite Chat es de 1.024 tokens. La licencia del artefacto es Apache 2.0, heredada del modelo base, y el idioma soportado declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), detalles de capas y atención no disponibles |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens (perfil Lite Chat documentado) |
| Tipos de cuantizacion | UD-IQ2_M (2,13 GiB), Q3_K_S (2,28 GiB), Q4_0 (2,65 GiB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it más allá de su pertenencia a la familia Gemma 4 de Google. No se especifican el número de capas, la dimensión de los embeddings, el tipo de atención ni si emplea mecanismos híbridos o de atención lineal. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El artefacto publicado es una cuantización GGUF del modelo instruct original, realizada por Unsloth y replicada sin modificaciones por pcteja. La innovación técnica destacable del perfil no reside en el modelo sino en la configuración de inferencia: el perfil "CPU Voice Lab" emplea decodificación especulativa mediante multi-token prediction (MTP) con un drafter Q4_0 emparejado, y el perfil Lite Chat utiliza decodificación greedy con caché a nivel de petición deshabilitada para la medición. El checkpoint incluye además un fichero imatrix, lo que sugiere que la cuantización IQ2_M se calibró con una matriz de importancia.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de historial multi-turno corto dentro de la ventana de 1.024 tokens.
- Razonamiento básico y aritmética simple, verificado en las pruebas del autor con prompts de arithmetic dentro de los seis chats de evaluación.
- Resolución de referencias y correcciones dentro de una conversación, evaluada en los checks de reference resolution y corrections.
- Reescritura de texto con restricciones, incluyendo reescrituras de longitud fija (el benchmark incluye una reescritura exacta de cuatro palabras).
- Seguimiento de restricciones y allowlists, como listas de bebidas permitidas ampliadas a infusiones de hierbas y frutas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales: el perfil Lite Chat es explícitamente solo texto y no carga proyector multimodal.
- Modo thinking: no disponible en la información proporcionada.
- Voz: el perfil CPU Voice Lab documenta síntesis con Piper, pero el perfil Lite Chat no accede al micrófono ni sintetiza audio.

## Casos de uso

- Chat local offline en equipos sin GPU: el perfil Lite Chat levanta un servidor llama.cpp en 127.0.0.1:8080 y permite conversaciones multi-turno en el navegador sin conexión, con 2,31 GiB de RSS pico y el checkpoint UD-IQ2_M de 2,13 GiB. Es adecuado para portátiles antiguos o entornos air-gapped donde no se puede instalar un runtime con aceleración por hardware.
- Asistente de voz en CPU para prototipos: el perfil CPU Voice Lab combina el modelo con Piper para sintetizar respuestas; con MTP y drafter Q4_0 logra una mediana de 238,6 ms hasta el primer texto visible y 1.797,6 ms hasta completar la respuesta en siete prompts, lo que sirve para validar interfaces conversacionales por voz antes de invertir en infraestructura GPU.
- Evaluación de latencia en hardware restringido: los scripts chat_eval.py y los JSON de ejecuciones crudas permiten reproducir las mediciones de tiempo a primer token y tiempo a respuesta completa con uno o dos hilos, útil para equipos que necesitan caracterizar el rendimiento antes de comprometerse con un despliegue.
- Sustituto de bajo consumo para tareas de reescritura y formato: el modelo cumple restricciones de longitud y allowlists en las pruebas del autor, por lo que puede emplearse en pipelines de normalización de texto o generación de respuestas acotadas donde la latencia importa más que la calidad máxima.
- Educación y demostraciones de IA local: al requerir solo Python 3, la CLI de Hugging Face y llama.cpp b12973, el perfil sirve para talleres o demos donde se quiere mostrar inferencia de un modelo de 4.600 millones de parámetros en una máquina de 8 GB de RAM.
- Baseline para comparación de cuantizaciones: el repositorio ofrece tres cuantizaciones (UD-IQ2_M, Q3_K_S, Q4_0) con métricas de RAM y latencia comparables, lo que permite decidir el equilibrio entre consumo y velocidad en un host concreto; Q3_K_S resultó más rápido que IQ2 con dos hilos a cambio de unos 0,13 GiB adicionales de RAM.

## Benchmarks y rendimiento

Los datos publicados son mediciones de latencia y consumo de memoria, no de calidad en benchmarks estándar como MMLU o HumanEval.

| Perfil | Cuantizacion | Hilos | RAM pico (RSS) | Primer texto (mediana) | Respuesta completa (mediana) | Checks superados |
|---|---|---:|---:|---:|---:|---:|
| Lite Chat | UD-IQ2_M | 2 | 2,31 GiB | 1.448 ms | 2,11 s | 5/6 |
| Lite Chat | Q3_K_S | 2 | 2,43 GiB | 1.066 ms | 1,46 s | 5/6 |
| Lite Chat | Q4_0 | 2 | 3,78 GiB | 747 ms | 1,18 s | 6/6 |
| Lite Chat | UD-IQ2_M | 1 | 2,31 GiB | 2.683 ms | 3,91 s | 5/6 |

| Metrica de voz (CPU Voice Lab) | Baseline | Optimizado | Variacion |
|---|---:|---:|---:|
| Mediana hasta primer texto visible | 333,7 ms | 238,6 ms | -28,5% |
| Mediana hasta completar respuesta | 2.928,6 ms | 1.797,6 ms | -38,6% |
| Mediana de transcripcion a primer audio sintetizado | 2.823,4 ms | 2.555,6 ms | -9,5% |

La línea base de voz usó cuatro hilos sin drafter; el perfil optimizado usó ocho hilos con MTP y drafter Q4_0. Las siete respuestas de texto coincidieron exactamente a temperatura 0. El autor advierte de un outlier de 14,45 s en la respuesta completa del perfil optimizado durante el cribado de configuración, y de que la prueba es de un solo host y no garantiza latencias de cola. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el perfil está diseñado para CPU sin GPU dedicada.
- RAM: 2,31 GiB de RSS pico del servidor con UD-IQ2_M y dos hilos; 2,43 GiB con Q3_K_S; 3,78 GiB con Q4_0. El autor indica que 4 GB de RAM total es un objetivo Linux no verificado, no un mínimo, y recomienda 8 GB como presupuesto inicial seguro, especialmente en Windows, por el consumo del sistema operativo y el navegador.
- CPU de referencia: Xeon Platinum 8573C con 9,7 GiB de RAM de host, restringido a uno o dos CPUs lógicos. No se probaron conjuntos de instrucciones antiguos, ARM ni una máquina real de 4 GB.
- GPU recomendadas: no disponible; el perfil no contempla aceleración por GPU.
- Opciones de despliegue: llama.cpp b12973 mediante llama-server, con el script chat_presets.py como lanzador; descarga del GGUF con la CLI de Hugging Face. El autor no documenta vLLM, TGI ni Ollama para este perfil.
- Latencia y throughput: con dos hilos, el tiempo mediano hasta el primer texto oscila entre 747 ms (Q4_0) y 1.448 ms (UD-IQ2_M); con un solo hilo, UD-IQ2_M sube a 2.683 ms. El límite de respuesta del benchmark fue de 48 tokens, por lo que el throughput sostenido no se caracteriza más allá de esa cota.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion probada | RAM pico | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| pcteja/Gemma-4-E2B-CPU-Optimized | 4.647.450.147 | 1.024 tokens (perfil Lite Chat) | UD-IQ2_M, Q3_K_S, Q4_0 | 2,31-3,78 GiB | apache-2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | 4.647.450.147 | no disponible en la información | no aplica (pesos originales) | no disponible | apache-2.0 | Hugging Face |
| unsloth/gemma-4-E2B-it-GGUF (origen de la cuantizacion) | 4.647.450.147 | no disponible en la información | UD-IQ2_M entre otras | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad que permitan comparar este perfil con alternativas de la misma categoría. Las diferencias frente al modelo base y a la cuantización de Unsloth son de empaquetado y configuración de inferencia, no de pesos.

## Limitaciones y advertencias

- El perfil Lite Chat está limitado a inglés; no se declaran otros idiomas.
- La ventana de contexto es de 1.024 tokens; al agotarse es necesario iniciar una nueva sesión de chat.
- El autor advierte de que las pruebas son estrechas: seis chats de dos turnos escritos a mano, con decodificación greedy, límite de 48 tokens y caché a nivel de petición deshabilitada. No constituyen un benchmark amplio de precisión ni de compatibilidad de hardware.
- IQ2 falló una reescritura exacta de cuatro palabras y alcanzó el límite de respuesta del benchmark; su respuesta de seguimiento más lenta tardó 17,9 s. Los checks pueden pasar por alto otros errores semánticos, por lo que el autor recomienda inspeccionar las transcripciones crudas.
- Riesgo de alucinación: no cuantificado en la información disponible; las pruebas se centran en latencia y en checks de restricciones, no en veracidad factual.
- El outlier de 14,45 s en el perfil de voz optimizado indica que no hay garantía de latencia de cola; la prueba es de un solo host.
- La guía de 4 GB de RAM total es un objetivo no verificado; el autor no probó ARM, conjuntos de instrucciones antiguos ni una máquina real de 4 GB.
- El perfil Lite Chat no carga proyector multimodal ni drafter especulativo, y no accede al micrófono ni sintetiza voz.
- La licencia Apache 2.0 se aplica al artefacto, pero la autoría del checkpoint permanece con sus creadores originales (Google y Unsloth); conviene revisar los términos del modelo base para uso comercial.
- El repositorio tiene 732 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-04), lo que limita la evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pcteja/Gemma-4-E2B-CPU-Optimized
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Cuantización original de Unsloth en la revisión probada: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF/blob/0314792d7f1f7e229411f620751375812bb9faf2/gemma-4-E2B-it-UD-IQ2_M.gguf
- Descarga directa del GGUF probado: https://huggingface.co/pcteja/Gemma-4-E2B-CPU-Optimized/resolve/main/gemma-4-E2B-it-UD-IQ2_M.gguf?download=true
- Replay del chat: https://pcteja-gemma-4-e2b-cpu-lab.static.hf.space/index.html#chat
- llama.cpp b12973: https://github.com/ggml-org/llama.cpp/releases/tag/b12973
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
