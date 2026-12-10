# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-GGUF es una conversión a formato GGUF del modelo Qwen3.5-9B de Alibaba Qwen, publicada por Xylolabs. El modelo original es un transformer de 8.953.803.264 parámetros (aproximadamente 9B) orientado a generación de texto y conversación, y esta versión GGUF está pensada para su uso con llama.cpp en entornos de inferencia local o con recursos limitados. La cuantización principal, Q4_K_M, ocupa 5,580 GB, lo que permite ejecutar el modelo en GPUs de consumo como una RTX 4090 o RTX 3090 de 24 GB con una ventana de contexto declarada de 256K tokens.

La relevancia de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones (desde IQ1_S de 2,743 GB hasta Q8_0 de 9,515 GB) con métricas de fidelidad respecto a los pesos BF16 de referencia, algo poco habitual en repositorios GGUF de terceros. Además, incluye módulos mmproj para entrada multimodal, lo que sugiere capacidades de visión en el modelo base, aunque la model card se centra en generación de texto.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés y coreano. La fecha de creación del repositorio (2026-11-14) y su actualización (2026-12-10) indican que se trata de una publicación reciente dentro del ecosistema Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles específicos de atención no disponibles) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M, Q8_0, Q6_K, Q5_K_M, Q4_K_S, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B más allá de que se trata de un transformer de aproximadamente 9B parámetros. La model card de esta conversión no describe el dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, aunque se menciona que el archivo GGUF incluye el módulo de predicción multi-token (multi-token prediction module), lo que sugiere que el modelo base incorpora esa técnica.

El trabajo de Xylolabs consiste en la conversión de los pesos BF16 a GGUF y su cuantización con distintos esquemas. La model card indica que algunos archivos (Q3_K_M, Q8_0, Q6_K, Q5_K_M, Q4_K_S, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) están marcados como "pending" y que sus tipos de tensor se ajustaron al tamaño de una cuantización pública equivalente. Solo Q4_K_M aparece como archivo principal con métricas de precisión publicadas. No se dispone de información sobre la composición del dataset de entrenamiento original.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y respuesta a instrucciones (el modelo base Qwen3.5 está orientado a tareas de lenguaje).
- Codigo y matematicas: no se confirma explícitamente en la información disponible, pero es esperable en la familia Qwen; se indica "no disponible" como confirmación.
- Soporte multimodal: la presencia de archivos mmproj (BF16 y Q8_0) y la instrucción de usar `llama-mtmd-cli` con `--mmproj` indica capacidad de entrada de imágenes, aunque la model card se centra en texto.
- Tool calling / function calling: no se menciona explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no se menciona explícitamente.
- Capacidades multilingües: inglés y coreano declarados.
- Modo thinking: no se menciona en la información disponible.
- Predicción multi-token: el archivo incluye el módulo correspondiente según la model card.

## Casos de uso

- Inferencia local en GPU de consumo: con Q4_K_M (5,580 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB y permite contextos de hasta 256K tokens, adecuado para asistentes personales o prototipos en estación de trabajo.
- Despliegue en equipos con memoria unificada: en un Mac Studio M5 Max o DGX Spark con 128 GB, el modelo puede ejecutarse con llama.cpp y contexto completo, útil para desarrollo sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada, siempre que el hardware lo soporte.
- Atención al cliente automatizada: al ser un modelo conversacional con contexto amplio, puede gestionar diálogos multi-turno y mantener el hilo de conversaciones largas en inglés o coreano.
- Análisis de imágenes con entrada multimodal: usando `llama-mtmd-cli` y los archivos mmproj, se puede emplear para describir imágenes o responder preguntas sobre ellas en flujos de trabajo locales.
- Entornos con restricciones de memoria: las cuantizaciones IQ2/IQ1 (desde 2,743 GB) permiten ejecutar el modelo en GPUs de 8 GB o en sistemas con poca VRAM, a costa de menor fidelidad.
- Generación de texto en coreano: el soporte declarado de coreano lo hace apto para aplicaciones de contenido o asistencia en ese idioma, aunque no se detalla la calidad.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización Q4_K_M respecto a los pesos BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, etc.).

| Metrica | Q4_K_M |
|---|---|
| Tamano | 5,580 GB |
| WikiText-2 KL | 0,015133 |
| WikiText-2 top-1 | 94,603% |
| Held-out KL | 0,014435 |
| Held-out top-1 | 95,069% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere unos 5,6 GB solo para los pesos; con contexto de 256K y overhead de llama.cpp, se recomienda al menos 24 GB para uso cómodo. Las cuantizaciones IQ2/IQ1 bajan de 3 GB y pueden caber en GPUs de 8 GB.
- GPU recomendadas: RTX 4090, RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), B200 (192 GB), B300 (288 GB); también Mac Studio M5 Max/Ultra y DGX Spark con memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M y contexto completo según la tabla del autor; en GPUs de 8 GB con cuantizaciones IQ2/IQ1.
- Opciones de despliegue: llama.cpp (build específico enlazado en la model card), `llama-cli`, `llama-mtmd-cli` para multimodal; compatible con endpoints según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con alternativas. Se indica "no disponible" para una comparativa cuantitativa fiable. Como referencia estructural, el modelo base Qwen3.5-9B compite en la categoría de transformers de ~9B, pero no se han proporcionado resultados de otros modelos en la información.

## Limitaciones y advertencias

- Idiomas limitados: solo inglés y coreano declarados; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Cuantizaciones agresivas: los archivos IQ2/IQ1 y los marcados como "below 4.5 bits per weight" sacrifican fidelidad; solo Q4_K_M tiene métricas publicadas.
- Archivos "pending": muchas cuantizaciones están marcadas como pendientes y sus tipos de tensor se ajustaron por tamaño, no necesariamente por una conversión verificada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-9B por si hubiera condiciones adicionales.
- Capacidades multimodales: aunque se incluyen mmproj, la model card no detalla el alcance de la visión ni su calidad.
- Tool calling y agentes: no confirmados en la información disponible; verificar antes de usarlos en producción.
- Fecha de creación futura (2026): la información puede corresponder a un modelo no verificado en el momento de la consulta; contrastar con la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/LICENSE
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
