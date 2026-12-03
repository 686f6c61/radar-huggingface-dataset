# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

Gemma 4 31B IT GGUF es la versión cuantizada en formato GGUF del modelo multimodal `google/gemma-4-31B-it`, publicada por Xylolabs. Se trata de una conversión de pesos orientada a inferencia local y en servidores con llama.cpp, que preserva la capacidad image-text-to-text del modelo original (procesa imagen y texto como entrada y genera texto). El repositorio incluye ocho niveles de cuantización (desde Q8_0 hasta Q2_K), los proyectores multimodales `mmproj` en F16 y Q8_0, y la matriz de importancia (`imatrix`) empleada para las cuantizaciones IQ.

El modelo base cuenta con 30.697.345.596 parámetros (aproximadamente 30,7 mil millones) y una licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales de atribución más allá de las habituales de dicha licencia. La ventana de contexto declarada por el autor del GGUF llega hasta 256K tokens en configuraciones de hardware con memoria suficiente, y el modelo está etiquetado para inglés y coreano.

Su relevancia actual reside en que permite ejecutar un modelo multimodal de ~31B en GPUs de consumo (RTX 4090/3090 con 24 GB usando Q3_K_M) o en estaciones con memoria unificada (Mac Studio, DGX Spark), manteniendo una fidelidad respecto a BF16 medida mediante divergencia KL y top-1 accuracy. El autor publica además comparativas directas con las cuantizaciones de Unsloth, lo que facilita la elección del fichero según el compromiso tamaño/calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4, multimodal image-text-to-text; detalles de capas y atención no especificados en la información proporcionada) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens según configuración de hardware (32K en 24 GB, 64K en 48 GB, 256K en 80 GB o más) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS-imat, Q3_K_M, IQ3_M, Q2_K; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); matriz de importancia `.imatrix` incluida |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (`google/gemma-4-31B-it`): no se especifican el número de capas, la configuración de atención, el esquema de positional encoding ni si emplea técnicas híbridas. Lo que sí se confirma es que se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imágenes junto con texto y genera texto, y que el repositorio incluye proyectores multimodales separados (`mmproj-...-F16.gguf` de 1,199 GB y `mmproj-...-Q8_0.gguf` de 0,810 GB) que deben cargarse junto al modelo principal para habilitar la entrada visual.

Respecto al entrenamiento, no se dispone del número de tokens, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias. El sufijo "IT" indica que es una versión instruction-tuned del modelo base. La model card menciona un modo "thinking" controlable mediante `--chat-template-kwargs '{"enable_thinking":false}'`, lo que sugiere que el modelo incorpora un modo de razonamiento explícito que puede desactivarse para respuestas directas. La innovación técnica destacable de esta publicación es el proceso de cuantización con matriz de importancia (imatrix) para los niveles IQ, con métricas de fidelidad publicadas frente a BF16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y coreano.
- Procesamiento de imágenes como entrada (image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Modo "thinking" (razonamiento explícito) activable o desactivable mediante parámetros de plantilla de chat.
- Razonamiento de varios pasos y tareas de instrucción complejas, al ser una variante IT.
- Compatibilidad con `llama-server`, lo que permite exponer el modelo mediante una API compatible con endpoints HTTP.
- Soporte de plantilla de chat Jinja (`--jinja`), necesaria para el formato correcto de conversaciones y tool calling si la plantilla lo define.
- Ejecución en CPU, CUDA y Metal mediante llama.cpp.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información proporcionada.

## Casos de uso

- Asistente conversacional local con privacidad de datos: desplegado con `llama-server` en una estación de trabajo con una RTX 4090 (Q3_K_M, 15,3 GB, contexto 32K), permite atender conversaciones multi-turno sin enviar datos a la nube, adecuado para sectores con requisitos de confidencialidad.
- Análisis de documentos con imágenes: usando el proyector `mmproj` en F16 junto al modelo, se pueden procesar capturas, diagramas o fotografías acompañadas de preguntas en inglés o coreano, por ejemplo para extracción de información de formularios escaneados.
- Atención al cliente en inglés y coreano: el modelo puede gestionar diálogos multi-turno con contexto largo (hasta 256K en H100 o Mac Studio con memoria unificada), manteniendo el hilo de conversaciones extensas.
- Prototipado e investigación en multimodalidad: al ser Apache 2.0 y ejecutable en llama.cpp, sirve como base para experimentos académicos sin coste de licencia ni dependencia de API.
- Despliegue en hardware Apple Silicon: en un Mac Studio M5 Max/Ultra con memoria unificada de 128 GB o más, se ejecuta Q8_0 (32,6 GB) con contexto de 256K, útil para equipos de desarrollo que trabajan íntegramente en macOS.
- Razonamiento con modo thinking en tareas de análisis: activando el modo thinking se puede usar para descomponer problemas complejos paso a paso; desactivándolo, para respuestas rápidas de baja latencia en producción.
- Evaluación comparativa de cuantizaciones: los ficheros con métricas KL y top-1 publicadas permiten a un equipo de MLOps seleccionar el nivel de cuantización óptimo para su presupuesto de memoria y tolerancia a la pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de las cuantizaciones respecto a BF16, evaluadas sobre texto en inglés y coreano:

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 32,636 GB | 0,0015 | 97,36% |
| Q6_K | 25,201 GB | 0,0048 | 95,78% |
| Unsloth Q6_K | 25,200 GB | 0,0054 | 95,47% |
| Q5_K_M | 21,846 GB | 0,0116 | 94,02% |
| Unsloth Q5_K_M | 21,660 GB | 0,0118 | 93,68% |
| IQ4_XS-imat | 16,736 GB | 0,0493 | 88,24% |
| Q3_K_M | 15,287 GB | 0,1086 | 83,72% |
| IQ3_M | 14,424 GB | 0,1230 | 83,13% |
| Q2_K | 11,916 GB | 0,4023 | 71,12% |

Los datos muestran que Q6_K y Q5_K_M de Xylolabs superan ligeramente a los equivalentes de Unsloth en top-1 (95,78% frente a 95,47% en Q6_K; 94,02% frente a 93,68% en Q5_K_M) y en divergencia KL. Q2_K presenta una degradación severa (top-1 71,12%, KL 0,4023) y no se recomienda para uso en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~12 GB (Q2_K, 11,916 GB) hasta ~33 GB (Q8_0, 32,636 GB), más el proyector mmproj (0,810 GB en Q8_0 o 1,199 GB en F16) si se usa entrada de imagen.
- GPU de consumo: RTX 4090 / RTX 3090 (24 GB) con Q3_K_M y contexto 32K; RTX 5090 (32 GB) con Q5_K_M y contexto 32K.
- GPU profesionales: RTX 6000 Ada o 2 x 24 GB con Q8_0 y contexto 64K; H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con Q8_0 y contexto 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB) con Q8_0 y contexto 256K.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`; compilación con `-DGGML_CUDA=ON` para NVIDIA y soporte Metal para Apple Silicon. No se mencionan otras herramientas (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it-GGUF | ~30,7B | Hasta 256K | Apache 2.0 | GGUF | Cuantizaciones Q8_0 a Q2_K con imatrix; top-1 97,36% en Q8_0 |
| Unsloth gemma-4-31B-it GGUF (referencia en la model card) | ~30,7B | No disponible | Apache 2.0 | GGUF | Solo se comparan Q6_K y Q5_K_M; top-1 95,47% y 93,68% respectivamente |
| google/gemma-4-31B-it (modelo base) | ~30,7B | No disponible | Apache 2.0 | Safetensors (BF16) | Referencia de precisión completa; requiere más memoria que cualquier GGUF |

No se dispone de información sobre otros modelos comparables de la misma categoría (multimodales de ~30B) en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Alucinación: no se han publicado evaluaciones de tasa de alucinación; como todo modelo generativo, puede producir contenido incorrecto con apariencia de veracidad, especialmente en tareas de razonamiento visual.
- Cuantización agresiva: Q2_K pierde más de 26 puntos de top-1 respecto a Q8_0 (71,12% frente a 97,36%) y una divergencia KL de 0,4023; desaconsejado para producción. IQ3_M y Q3_K_M también muestran degradación notable (top-1 ~83%).
- Contexto efectivo: aunque se declaran hasta 256K tokens, el contexto real depende de la memoria disponible; en 24 GB solo caben 32K según la tabla del autor.
- Dependencia de versión: requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no cargar correctamente los pesos o la plantilla de chat.
- Multimodalidad: para entrada de imagen es imprescindible cargar el fichero `mmproj` correspondiente; sin él, el modelo funciona solo con texto.
- Modo thinking: activado por defecto según la model card (se desactiva con `enable_thinking:false`), lo que puede aumentar la latencia y el consumo de tokens si no se configura.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `LICENSE` del repositorio y las condiciones del modelo base de Google por si hubiera avisos adicionales no reflejados en la información disponible.
- Sesgos: no se han publicado análisis de sesgos en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia en el repositorio: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfica de divergencia KL: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1 accuracy: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/resolve/main/accuracy-top1-dark.png
