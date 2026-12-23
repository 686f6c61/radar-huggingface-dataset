# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una familia de cuantizaciones en formato GGUF del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs para su uso con llama.cpp y motores compatibles. El modelo original es un decodificador de texto de 2B de parámetros desarrollado por Qwen (Alibaba), con arquitectura híbrida que combina Gated Delta Networks (atención lineal) y atención con compuerta, además de un codificador de visión en el modelo completo. Esta versión GGUF está pensada para ejecutar el decodificador de texto en CUDA, Metal o CPU sin la torre de visión ni el bloque MTP.

La relevancia de esta ficha radica en que ofrece una matriz de 21 cuantizaciones con métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, chat y texto reservado, lo que permite elegir el equilibrio entre tamaño en disco y fidelidad numérica. El repositorio acumula 64.006 descargas y está liberado bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder (modelo base); híbrida Gated DeltaNet + Gated Attention |
| Parámetros totales | 1.881.825.088 (~1,88B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | no disponible en esta ficha (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj en Q8_0 y BF16 para multimodal |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida de 24 capas con dimensión oculta 2048 y embedding de tokens de 248.320 (con padding). El layout de capas es 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)). Las capas Gated DeltaNet usan 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las capas Gated Attention usan 8 cabezas para Q y 2 para KV con dimensión de cabeza 256. El modelo base se entrenó en dos fases (pre-entrenamiento y post-entrenamiento) con fusión temprana multimodal y RL escalado en entornos multiagente.

Esta variante GGUF es una cuantización del decodificador de texto: no incluye la torre de visión ni el bloque MTP. Las cuantizaciones se generaron con técnicas OBS/GPTQ en algunas versiones (reconstruidas el 2026-12-08: IQ3_M, IQ3_S, Q2_K, Q4_0, Q4_K_S y Q5_K_M) y con imatrix, según las etiquetas del repositorio. La model card reporta divergencia KL y acuerdo top-1 frente a BF16, lo que permite auditar la pérdida de fidelidad de cada nivel de compresión.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y matemáticas (capacidades heredadas del modelo base Qwen3.5-2B).
- Generación de código.
- Capacidades multimodales si se carga el proyector `mmproj` (Q8_0 o BF16) con `llama-mtmd-cli`; sin él, solo texto.
- Soporte multilingüe amplio según el modelo base (201 idiomas y dialectos), aunque esta ficha no detalla la lista.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el formato de chat Jinja (`--jinja`).
- No se documenta en esta ficha soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Prototipado local en portátiles y equipos sin GPU: las cuantizaciones Q4_K_M (1,340 GB) o Q5_K_M (1,435 GB) caben en RAM y ofrecen una divergencia KL baja (0,0086 y 0,0044 en WikiText-2), adecuadas para pruebas de concepto.
- Asistentes conversacionales en el borde: con 32.768 tokens de contexto y un tamaño en disco de ~1,3 GB, el modelo puede gestionar conversaciones multi-turno en dispositivos con recursos limitados.
- Generación de código asistida en entornos de desarrollo: el modelo base está orientado a código y razonamiento; la cuantización Q6_K (1,575 GB) mantiene una KL de 0,0030, útil para autocompletado y explicación de fragmentos.
- Análisis multimodal ligero: cargando `mmproj-Qwen3.5-2B-Q8_0.gguf` con `llama-mtmd-cli` se habilita entrada de imagen para descripción o preguntas visuales básicas.
- Fine-tuning y experimentación académica: el modelo base está pensado para investigación y ajuste específico; esta versión GGUF sirve para evaluar el comportamiento antes de entrenar.
- Despliegue en servidores con llama.cpp (`llama-server`): la compatibilidad con endpoints y el formato Jinja facilita integrarlo como backend de chat en aplicaciones internas.
- Evaluación de compromiso precisión/tamaño: la tabla de KL y top-1 permite seleccionar la cuantización óptima según el presupuesto de memoria y la tolerancia a errores.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a BF16) sobre WikiText-2, chat y texto reservado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 2,012 GB | 0,001003 | 0,001141 | 0,001221 |
| Q6_K | 1,575 GB | 0,003011 | 0,003318 | 0,003675 |
| Q5_K_M | 1,435 GB | 0,004360 | 0,005393 | 0,005634 |
| Q5_K_S | 1,388 GB | 0,004772 | 0,006337 | 0,006703 |
| Q4_K_M | 1,340 GB | 0,008638 | 0,010258 | 0,010763 |
| Q4_K_S | 1,224 GB | 0,015275 | 0,021465 | 0,020324 |
| Q4_0 | 1,218 GB | 0,016046 | 0,022093 | 0,021395 |
| IQ4_NL | 1,217 GB | 0,016605 | 0,023336 | 0,022375 |
| IQ4_XS | 1,173 GB | 0,030864 | 0,037144 | 0,037749 |
| Q3_K_L | 1,152 GB | 0,037412 | 0,051320 | 0,045021 |
| Q3_K_M | 1,111 GB | 0,040729 | 0,058417 | 0,057588 |
| IQ3_M | 1,064 GB | 0,056207 | 0,070682 | 0,069500 |
| IQ3_S | 1,055 GB | 0,058617 | 0,073439 | 0,072874 |
| Q3_K_S | 1,034 GB | 0,065940 | 0,086921 | 0,089472 |
| IQ3_XS | 1,031 GB | 0,075598 | 0,098208 | 0,099789 |
| Q2_K | 1,005 GB | 0,083120 | 0,113319 | 0,108705 |
| IQ3_XXS | 0,934 GB | 0,089848 | 0,119437 | 0,121834 |
| IQ2_M | 0,863 GB | 0,154919 | 0,198754 | 0,213733 |
| IQ2_S | 0,836 GB | 0,303472 | 0,385462 | 0,435679 |
| IQ2_XS | 0,829 GB | 0,339047 | 0,419821 | 0,475441 |
| IQ2_XXS | 0,772 GB | 0,344426 | 0,491696 | 0,497966 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,8 GB (IQ2_XXS) y ~2,0 GB (Q8_0) para los pesos en disco; el uso real en memoria incluye el contexto KV y el overhead del runtime, por lo que con 32.768 tokens de contexto el consumo puede superar ampliamente el tamaño del fichero.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; A100, H100 y RTX 4090 son sobredimensionadas para un modelo de 2B, pero funcionan con `-ngl 99`.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida para cuantizaciones bajas (Q3/Q4).
- Opciones de despliegue: llama.cpp (b12343 o superior para cargar el conjunto completo de ficheros), `llama-server`, `llama-mtmd-cli` para multimodal, y cualquier motor compatible con GGUF (Ollama, entre otros).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-GGUF | ~1,88B | 32.768 tokens (ejemplo de ejecución) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | Hugging Face Transformers, vLLM, SGLang, KTransformers |
| Otras cuantizaciones GGUF de 2B (p. ej. Llama, Gemma) | ~2B | variable | variable | GGUF en Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Esta versión GGUF omite la torre de visión y el bloque MTP del modelo base; para multimodal hay que cargar el `mmproj` correspondiente.
- Las cuantizaciones de 2 y 3 bits (IQ2_*, Q2_K, IQ3_*) presentan divergencias KL muy altas (hasta 0,49 en IQ2_XXS), lo que degrada la calidad de forma significativa; no son recomendables para producción.
- La model card no publica sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas específicas; el modelo base declara 201 idiomas, pero no se detalla el rendimiento por idioma.
- El tamaño del modelo (2B) lo hace adecuado para prototipado y ajuste, no necesariamente para tareas de razonamiento complejo o agentes de largo horizonte.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Requiere llama.cpp b12343 o superior para cargar el conjunto completo de ficheros; versiones anteriores pueden fallar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3.5-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/BENCHMARKS.md
