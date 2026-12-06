# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

Gemma 4 12B Unified GGUF text decoder es una cuantización en formato GGUF del modelo google/gemma-4-12B-it, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de Google con 11.907.350.576 parámetros y una ventana de contexto de 256K tokens. Esta versión elimina los codificadores de visión y audio del modelo original, por lo que solo conserva el decodificador de texto.

El paquete ofrece cuatro niveles de cuantización (Q3_K_M-imat, IQ4_XS, IQ4_XS-imat y Q5_K_M) más la matriz de importancia (imatrix) empleada para generarlos. El objetivo es hacer viable el despliegue del modelo en hardware de consumo y estaciones de trabajo: el archivo Q5_K_M ocupa 8,55 GB y cabe en una RTX 4090 de 24 GB con el contexto completo de 256K tokens.

Es relevante ahora porque permite ejecutar un modelo de 12B con contexto largo en GPUs de gama alta consumer y en equipos con memoria unificada (Mac Studio, DGX Spark), con licencia Apache 2.0 y compatibilidad con endpoints. La model card reporta métricas de fidelidad frente a BF16 (divergencia KL media y acuerdo top-1) para cada cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto; sin codificadores de vision ni audio en esta version) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q3_K_M-imat, IQ4_XS, IQ4_XS-imat, Q5_K_M |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b8753 o superior); incluye fichero imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Google con 11,9 mil millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al informe técnico de Gemma 4 y a la model card original de google/gemma-4-12B-it, que esta ficha no recoge. La variante "Unified" del nombre sugiere una arquitectura multimodal en el modelo original, pero esta conversión deja fuera explícitamente los codificadores de visión y audio.

La innovación técnica de este repositorio es el proceso de cuantización: se publica la matriz de importancia (gemma-4-12B-it.imatrix, 14,97 MB) usada para las variantes -imat, y se reportan métricas de fidelidad frente a BF16 sobre 8 conversaciones de chat en inglés y coreano. La cuantización IQ4_XS-imat mejora notablemente a la IQ4_XS sin imatrix (KL media de 0,081309 frente a 0,153501; top-1 del 90,386% frente al 85,396%). El modelo soporta modo thinking configurable mediante chat-template-kwargs (enable_thinking) y plantillas Jinja.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento con modo thinking activable o desactivable por petición.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Integración con llama.cpp mediante plantilla de chat Jinja y parámetros de chat template.
- No incluye visión ni audio: los codificadores correspondientes fueron eliminados en esta conversión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 256K tokens de ventana, el modelo puede mantener conversaciones con documentos extensos adjuntos (manuales, contratos, historiales) sin truncar, usando el archivo Q5_K_M en una RTX 4090.
- Procesamiento de documentación técnica en inglés y coreano: adecuado para equipos que trabajan con documentación en ambos idiomas, aprovechando las dos lenguas declaradas en los metadatos.
- Despliegue en estaciones de trabajo sin GPU dedicada de datacenter: los archivos IQ4_XS-imat (6,64 GB) y Q3_K_M-imat (6,09 GB) permiten ejecución en CPU o en GPUs consumer con menos de 12 GB de VRAM mediante llama.cpp.
- Prototipado rápido de aplicaciones LLM: la licencia Apache 2.0 y el formato GGUF facilitan pruebas locales en Mac Studio o DGX Spark con memoria unificada, sin depender de infraestructura cloud.
- Generación de texto con control de latencia: el modo thinking desactivable permite respuestas directas en tareas simples y razonamiento extendido cuando se necesita, ajustando el coste computacional por petición.
- Servicio de inferencia compatible con endpoints: el tag endpoints_compatible indica que puede exponerse como API en infraestructuras que consumen modelos en formato GGUF mediante llama.cpp.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí reporta métricas de fidelidad de la cuantización frente a BF16 sobre 8 conversaciones de chat en inglés y coreano:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q3_K_M-imat | 6,087 GB | 0,220635 | 84,198% |
| IQ4_XS-imat | 6,635 GB | 0,081309 | 90,386% |
| IQ4_XS | 6,691 GB | 0,153501 | 85,396% |
| Q5_K_M | 8,547 GB | 0,044045 | 92,661% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q3_K_M-imat 6,09 GB; IQ4_XS-imat 6,64 GB; IQ4_XS 6,69 GB; Q5_K_M 8,55 GB (pesos; hay que sumar la memoria del contexto KV).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) con Q5_K_M y contexto de 256K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB, repartiendo capas); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 y RTX 5090 con el archivo Q5_K_M y contexto completo según la tabla del autor.
- Memoria unificada: Mac Studio M5 Max y M5 Ultra (128-512 GB), DGX Spark (128 GB unificada).
- Opciones de despliegue: llama.cpp b8753 o superior (llama-cli, servidor), con soporte CUDA, Metal y CPU. Otros motores (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Xylolabs gemma-4-12B-it-GGUF | 11,9B | 256K | Apache 2.0 | GGUF | Cuantizaciones con imatrix; solo texto |
| google/gemma-4-12B-it (base) | 11,9B | 256K | Apache 2.0 | safetensors | Modelo original con vision y audio |
| Otras cuantizaciones GGUF del mismo base (AtomicChat, Mungert, Unsloth, SoAIHQ, axteam y otros) | 11,9B | 256K | Apache 2.0 | GGUF | Añadidas al repo el 2026-11-29; sin datos de fidelidad en esta ficha |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: los codificadores de visión y audio del modelo base fueron eliminados, por lo que no puede procesar imágenes ni audio.
- Idiomas limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos generativos; no se reportan evaluaciones de veracidad.
- Las métricas de fidelidad se calcularon sobre solo 8 conversaciones, una muestra reducida que limita la generalización de los resultados.
- La cuantización Q3_K_M-imat presenta una divergencia KL media alta (0,220635) y un top-1 del 84,198%, lo que puede degradar tareas sensibles a la precisión.
- Requiere llama.cpp b8753 o superior; versiones anteriores pueden no cargar los archivos correctamente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y el fichero NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia del modelo base: https://ai.google.dev/gemma/apache_2
- llama.cpp (release b8753): https://github.com/ggml-org/llama.cpp/releases/tag/b8753
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
