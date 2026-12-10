# ngquocvinh/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto orientado a razonamiento y uso agéntico, desarrollado por el equipo de Nanbeige. Este repositorio concreto, publicado por el usuario ngquocvinh, contiene la colección de cuantizaciones GGUF del modelo original en BF16, pensadas para ejecución local con llama.cpp y compatible con ecosistemas como Ollama. El modelo base emplea una arquitectura de tipo Looped Transformer con 22 capas y 2 bucles, lo que le permite reutilizar parámetros en profundidad y lograr una ventana de contexto nativa de 512K tokens con solo unos 3.880 millones de parámetros totales (3B no-embedding).

La relevancia de esta ficha reside en que ofrece 36 variantes de cuantización calibradas con imatrix, desde Q8_0 hasta Q1_0, medidas frente a BF16 sobre WikiText-2 con métricas de fidelidad (KLD, ΔPPL, Top-1). Esto permite a desarrolladores e investigadores elegir el compromiso óptimo entre tamaño en disco, VRAM y calidad para despliegues en portátiles, GPUs de consumo o entornos ARM/CPU. El modelo soporta modos Thinking y Non-Thinking, además de tool calling en XML y JSON, lo que lo posiciona como una opción interesante para agentes locales de bajo coste.

La licencia Apache 2.0 y el soporte de inglés y chino facilitan su adopción tanto en prototipado como en producción, siempre que se asuman las limitaciones propias de un modelo de 3B parámetros. Este repositorio es una cuantización comunitaria: no incluye pesos originales ni resultados de benchmarks propios, que remiten al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas x 2 bucles) |
| Parametros totales | 4.169.800.704 (~3.88B totales; 3B no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K nativo (modelo base) |
| Tipos de cuantizacion | 36 variantes GGUF: F16, Q8_K_XL, Q8_0, Q6_K_XL, Q6_K, Q5_K_XL, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_XL, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_XS_XL, IQ4_XS, IQ4_NL, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M_XL, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ2_M_XL, Q1_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura Looped Transformer con 22 capas repetidas en 2 bucles, un diseño que incrementa la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. Según la model card del repositorio de cuantización, el entrenamiento se realizó mediante On-Policy Distillation (OPD) a partir de Nanbeige4.3-33B, un modelo mayor de la misma familia. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO.

La innovación principal es la combinación de un contexto nativo de 512K tokens con un tamaño compacto, lo que habilita tareas de razonamiento largo y agentes multi-paso en hardware modesto. El modelo soporta dos modos de inferencia (Thinking y Non-Thinking) y tool calling estructurado en XML y JSON. Las cuantizaciones de este repositorio se generaron directamente desde los pesos oficiales BF16 bloqueados y se calibraron con imatrix, con validación sobre particiones hold-out de WikiText-2 usando llama.cpp (build b1-1e6f04a).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento profundo en modo Thinking y respuestas rápidas en modo Non-Thinking.
- Tool calling / function calling en formatos XML y JSON.
- Soporte para flujos agénticos y razonamiento multi-paso.
- Capacidades de código y matemáticas (implícitas en el enfoque agentic/reasoning del modelo base; sin benchmarks publicados en este repositorio).
- Contexto largo de hasta 512K tokens en el modelo base, útil para documentos extensos y conversaciones multi-turno.
- Compatibilidad con endpoints y ecosistema llama.cpp (etiqueta endpoints_compatible).
- No se reportan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Agentes locales de bajo coste: el modelo puede ejecutarse en un portátil con 8 GB de RAM usando IQ4_XS (2,38 GB) y gestionar bucles de tool calling en JSON/XML, lo que permite automatizar tareas como consultas a APIs o extracción de datos sin depender de la nube.
- Asistente de atención al cliente multi-turno: con 512K tokens de contexto nativo, puede mantener historiales largos de conversación y documentos de referencia en la misma ventana, reduciendo la pérdida de información en diálogos prolongados.
- Análisis de documentos extensos: informes, contratos o bases de conocimiento de cientos de miles de tokens pueden procesarse en una sola pasada, siempre que la VRAM/RAM permita la caché KV; con cuantización q8_0 de KV se recomienda Q4_K_M (2,57 GB) para dejar espacio.
- Generación de código en entornos con recursos limitados: la variante Q5_K_M (2,99 GB) ofrece un equilibrio razonable para autocompletado y revisión de código en IDE, con la ventaja de ejecutarse en GPUs de consumo de 6-8 GB.
- Despliegue en dispositivos ARM y CPU-only: las variantes Q4_0 y Q5_0 están optimizadas para ARM_NEON y AVX2, lo que permite inferencia en Raspberry Pi, portátiles sin GPU o servidores de bajo consumo.
- Prototipado e investigación de razonamiento: el modo Thinking permite experimentar con cadenas de razonamiento y evaluar el impacto de la cuantización en tareas de lógica, usando la tabla de fidelidad para elegir el nivel adecuado.
- Chat local con privacidad: al ejecutarse íntegramente en local mediante llama.cpp u Ollama, los datos no salen del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio incluye únicamente métricas de fidelidad de cuantización frente a BF16 sobre WikiText-2 (4 chunks x 2.048 tokens), que se resumen a continuación para las variantes recomendadas:

| Variante | Tamano (GB) | KLD medio | Top-1 vs BF16 | ΔPPL | RMS Δp |
|---|---:|---:|---:|---:|---:|
| F16 | 8,344 | 0,006040 | 97,605% | +2,856% | 1,288% |
| Q8_0 | 4,435 | 0,022832 | 95,332% | +3,734% | 2,614% |
| Q6_K | 3,425 | 0,047407 | 93,157% | +3,988% | 4,302% |
| Q5_K_M | 2,987 | 0,144724 | 89,736% | +5,201% | 6,879% |
| Q4_K_M | 2,575 | 0,267576 | 85,533% | +2,851% | 9,771% |
| IQ4_XS | 2,378 | 0,265672 | 84,384% | +5,446% | 9,944% |
| Q3_K_M | 2,165 | 0,419779 | 78,348% | +1,177% | 13,103% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2,2 GB (Q3_K_M) hasta ~8,3 GB (F16), sin contar la caché KV. Para contexto largo se recomienda cuantizar la caché KV (q8_0) y reservar VRAM adicional.
- GPU recomendadas: RTX 3060/4060 (8 GB) para Q6_K o Q5_K_M; RTX 4090 o A100/H100 para F16 o contextos de 128K-512K con caché KV grande.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB (Q3_K_M, IQ4_XS) hasta 8 GB (Q6_K, Q8_0). Para 6-8 GB se recomienda Q5_K_M como opción diaria.
- Opciones de despliegue: llama.cpp (build b1-1e6f04a usado en las mediciones), Ollama, y servidores compatibles con endpoints (etiqueta endpoints_compatible). No se mencionan vLLM ni TGI para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Las variantes Q4_0 y Q5_0 están optimizadas para ARM_NEON y AVX2, lo que sugiere mejor throughput en CPU/ARM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la información proporcionada, por lo que la comparación se limita a características estructurales. Se incluyen alternativas de tamaño similar ampliamente conocidas, con datos de sus fichas públicas (no verificados en esta búsqueda):

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Nanbeige4.3-3B (este) | ~3,88B totales | 512K | Apache 2.0 | GGUF / BF16 |
| Qwen2.5-3B | 3,09B | 32K (128K en algunas variantes) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3,21B | 128K | Llama 3.2 Community License | safetensors, GGUF |
| Phi-3.5-mini | 3,8B | 128K | MIT | safetensors, GGUF |

La ventaja diferencial de Nanbeige4.3-3B es su contexto nativo de 512K y el modo Thinking, aunque carece de benchmarks publicados que permitan comparar calidad. No se dispone de datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés y chino; el rendimiento en castellano no está documentado y probablemente sea limitado.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- El contexto nativo de 512K requiere VRAM/RAM considerable para la caché KV; en la práctica, la ventana efectiva puede verse limitada por el hardware.
- Las cuantizaciones de 3 bits o inferiores (Q3_K_M, IQ3, IQ2, Q1_0) degradan notablemente la fidelidad (Top-1 por debajo del 80% en Q3_K_M y mucho menor en IQ2/Q1), por lo que no se recomiendan para producción sensible a calidad.
- Este repositorio es una cuantización comunitaria; no es el repositorio oficial del modelo y no incluye garantías del autor original más allá de la licencia Apache 2.0.
- No se han publicado benchmarks de tareas en la información disponible, por lo que la idoneidad para casos concretos debe validarse empíricamente.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia y condiciones del modelo base Nanbeige4.3-3B por si hubiera términos adicionales.
- El repositorio ocupa 97,1 GB, lo que implica una descarga considerable si se quieren todas las variantes; se recomienda descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/ngquocvinh/Nanbeige4.3-3B-GGUF
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Análisis de cuantización (imagen en el repo): reproducibility/quantization-analysis.png
- Mediciones de fidelidad (TSV): reproducibility/fidelity-measurements.tsv
- Manifiesto de reproducibilidad: reproducibility/manifest.md
- llama.cpp (build b1-1e6f04a): no disponible como enlace directo en la información proporcionada
