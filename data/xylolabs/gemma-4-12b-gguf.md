# Xylolabs/gemma-4-12B-GGUF

## Resumen

Gemma 4 12B es un modelo de lenguaje de Google DeepMind, distribuido originalmente en formato nativo y aquí en una versión cuantizada GGUF publicada por Xylolabs para su uso con `llama.cpp`. Con 11.907.350.576 parámetros totales (aproximadamente 11,9 mil millones), se sitúa en la gama media de la familia Gemma 4, ofreciendo un equilibrio entre calidad de generación y requisitos de hardware que permite su ejecución en GPUs de consumo de 24 GB e incluso en configuraciones con cuantizaciones agresivas en equipos más modestos.

Esta variante GGUF omite las proyecciones de entrada de visión y audio del modelo original, por lo que se limita a generación de texto. Incluye ocho niveles de cuantización (desde Q8_0 hasta Q2_K) más un fichero `imatrix` para cuantización asistida por importancia, con métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 publicadas por el autor de la cuantización. La licencia es Apache 2.0, lo que facilita su adopción comercial.

El modelo es relevante para desarrolladores que necesitan desplegar un LLM de tamaño medio en infraestructura propia, con soporte para contextos de 32K tokens según las recomendaciones de hardware del autor, y con la garantía de un ecosistema de herramientas maduro (`llama.cpp`, Ollama, servidores compatibles con la API de endpoints). La fecha de creación del repositorio (noviembre de 2026) y las métricas de velocidad medidas lo sitúan como una opción reciente y verificada empíricamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles específicos de atención y capas no disponibles en la información proporcionada) |
| Parámetros totales | 11.907.350.576 (≈11,9 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32K tokens (según tabla de recomendaciones de hardware del autor; contexto nativo del modelo base no disponible) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K, más fichero `imatrix` |
| Idiomas soportados | Inglés (en) y coreano (ko) según metadatos; cobertura multilingüe adicional del modelo base no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 de Google DeepMind. No se especifican el número de capas, la configuración de atención (si emplea atención lineal, ventanas deslizantes o mecanismos híbridos), ni la composición del dataset de entrenamiento, el número de tokens vistos o si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o modos de razonamiento extendido.

Lo que sí se documenta con rigor es el proceso de cuantización llevado a cabo por Xylolabs: se generaron ocho variantes GGUF con distintos esquemas (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K) y se incluye un fichero `imatrix` de 15 MB para cuantización asistida por matriz de importancia. El autor publica métricas de fidelidad frente a los pesos BF16 originales, medidas sobre WikiText-2 y un conjunto de texto crudo reservado (held-out), reportando divergencia KL y acuerdo top-1. La variante Q8_0 alcanza un KL medio de 0,0034 y un top-1 del 98,14 %, mientras que Q4_K_M baja a un KL de 0,0427 y top-1 del 92,91 %. La omisión de las proyecciones de visión y audio es una decisión explícita del cuantizador, no del modelo base.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano, con cobertura multilingüe adicional no confirmada en la información disponible.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4 12B (capacidades específicas no detalladas en la información proporcionada).
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible; depende de las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión y audio: **no incluidas** en esta variante GGUF (las proyecciones de entrada fueron omitidas por el cuantizador).
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con servidores compatibles con la API de endpoints, aunque los detalles no se especifican.

## Casos de uso

- **Asistente conversacional autoalojado en GPU de consumo**: con la cuantización Q4_K_M (7,38 GB) el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB dejando margen para contexto; adecuado para chatbots internos con requisitos de privacidad y sin dependencia de APIs externas.
- **Generación de texto en coreano e inglés**: el modelo declara soporte para ambos idiomas, lo que lo hace útil para pipelines de traducción, resumen o redacción bilingüe en entornos donde no se requiere cobertura multilingüe amplia.
- **Procesamiento de documentos largos**: con contexto de 32K tokens según las recomendaciones del autor, puede emplearse para resumir informes, extraer información de contratos o analizar hilos de conversación extensos en una sola pasada.
- **Prototipado rápido con Ollama o llama.cpp**: la disponibilidad de múltiples cuantizaciones permite iterar desde un portátil con Q2_K (4,83 GB) hasta un servidor con Q8_0 (12,67 GB) sin cambiar de modelo, facilitando el desarrollo y las pruebas.
- **Despliegue en estaciones de trabajo Apple Silicon**: las mediciones publicadas en un MacBook Pro M5 Max (128 GB) con Q4_K_M reportan 52,44 tok/s de generación y 1715,66 tok/s de prompt processing a profundidad 0, lo que valida su uso interactivo en hardware de Apple.
- **Servicios de generación de texto por lotes**: con una H100 (80 GB) o H200 (141 GB) y Q8_0, el modelo deja amplio margen de VRAM para batching y caché KV, adecuado para tareas de clasificación, etiquetado o generación masiva de contenido.
- **Base para fine-tuning o experimentación**: al ser Apache 2.0 y estar disponible en GGUF, sirve como punto de partida para evaluaciones comparativas o para experimentos de cuantización con el fichero `imatrix` incluido.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (no benchmarks de capacidad como MMLU o HumanEval):

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out | KL medio | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 12,670 GB | 0,002641 | 98,196 % | 0,004226 | 98,078 % | 0,003434 | 98,137 % |
| Q6_K | 9,786 GB | 0,006105 | 97,069 % | 0,008533 | 96,569 % | 0,007319 | 96,819 % |
| Q5_K_M | 8,547 GB | 0,012492 | 95,824 % | 0,017216 | 95,412 % | 0,014854 | 95,618 % |
| Q4_K_M | 7,381 GB | 0,036705 | 93,363 % | 0,048709 | 92,451 % | 0,042707 | 92,907 % |
| Q4_K_S | 7,024 GB | 0,042997 | 92,794 % | 0,057802 | 91,490 % | 0,050400 | 92,142 % |
| IQ4_XS | 6,635 GB | 0,051350 | 92,078 % | 0,069030 | 89,000 % | 0,060190 | 90,539 % |
| Q3_K_M | 6,087 GB | 0,127171 | 86,873 % | 0,174189 | 83,843 % | 0,150680 | 85,358 % |
| Q2_K | 4,830 GB | 0,436462 | 76,696 % | 0,607151 | 69,804 % | 0,521807 | 73,250 % |

Velocidad medida por el autor:

| Hardware | Runtime | Fichero | Prompt processing | Generación | Contexto |
|---|---|---|---:|---:|---:|
| MacBook Pro 14" M5 Max, 128 GB | llama-bench b12110, Metal | Q4_K_M | 1715,66 tok/s (pp512) | 52,44 tok/s (tg128) | profundidad 0 |
| MacBook Pro 14" M5 Max, 128 GB | llama-bench b12110, Metal | Q4_K_M | 1311,36 tok/s (pp512) | 49,29 tok/s (tg128) | profundidad 4096 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 4,83 GB (Q2_K) y 12,67 GB (Q8_0) solo para pesos; añadir espacio para caché KV según contexto (el autor recomienda 32K tokens con Q8_0 en GPUs de 24 GB o más).
- **GPU recomendadas**:
  - RTX 4090 / RTX 3090 (24 GB): Q8_0 con contexto de 32K.
  - RTX 5090 (32 GB): Q8_0 con contexto de 32K.
  - RTX 6000 Ada o 2 × 24 GB (48 GB): Q8_0 con contexto de 32K.
  - H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0 con contexto de 32K y margen para batching.
  - RTX PRO 6000 Blackwell (96 GB): Q8_0 con contexto de 32K.
- **Cabe en GPU de consumo**: sí. Q4_K_M (7,38 GB) en RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090; Q2_K (4,83 GB) en GPUs de 8 GB con contexto reducido.
- **Hardware unificado**: Mac Studio M5 Max/Ultra (128–512 GB), DGX Spark (128 GB unified) con Q8_0 y contexto de 32K.
- **Opciones de despliegue**: `llama.cpp` (versión b8730 o superior), Ollama, servidores compatibles con la API de endpoints, y cualquier runtime que consuma GGUF.
- **Latencia y throughput**: en MacBook Pro M5 Max con Q4_K_M, 52,44 tok/s de generación y 1715,66 tok/s de prompt processing a profundidad 0; 49,29 tok/s y 1311,36 tok/s a profundidad 4096. No hay mediciones publicadas para GPU en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad del modelo base Gemma 4 12B en la información proporcionada, por lo que la comparación se limita a aspectos estructurales:

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---:|---|---|---|
| Gemma 4 12B (este, GGUF) | 11,9 B | 32K (según recomendación) | Apache 2.0 | GGUF | Solo texto (sin visión/audio) |
| Gemma 4 12B (original, Google) | 11,9 B | No disponible | Apache 2.0 | Safetensors (presumiblemente) | Incluye visión y audio |
| Alternativas de ~12B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se han identificado en la información proporcionada modelos comparables concretos (por ejemplo, de la familia Llama, Qwen o Mistral) con los que establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- **Sin capacidades multimodales**: esta variante GGUF omite las proyecciones de visión y audio del modelo original; no puede procesar imágenes ni audio.
- **Cobertura de idiomas limitada según metadatos**: solo se declaran inglés y coreano; el rendimiento en castellano u otros idiomas no está verificado en la información disponible.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones de factualidad en la información disponible.
- **Pérdida de calidad por cuantización**: Q3_K_M y Q2_K muestran degradación notable (top-1 del 85,36 % y 73,25 % respectivamente frente a BF16); no se recomiendan para producción sensible a la calidad.
- **Sesgos**: no se documentan evaluaciones de sesgo en la información proporcionada; se heredan los sesgos del modelo base y del corpus de entrenamiento.
- **Contexto**: los 32K tokens son una recomendación del autor de la cuantización basada en memoria disponible, no una especificación confirmada del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial, pero debe conservarse el fichero `NOTICE` y la atribución correspondiente; conviene revisar la licencia del modelo base de Google por si impone condiciones adicionales.
- **Dependencia de versión**: requiere `llama.cpp` b8730 o superior; versiones anteriores pueden no cargar correctamente el modelo.
- **Fecha del repositorio**: creado en noviembre de 2026; verificar actualizaciones y posibles erratas en la model card antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos del cuantizador: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/BENCHMARKS.md
