# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es una recuantización en formato GGUF del modelo NVIDIA Cosmos3-Nano, publicada por Xylolabs para su uso en llama.cpp en CUDA, Metal o CPU. El trabajo consiste en extraer la torre de texto del modelo original (que parte de Qwen3-VL-8B), convertirla a GGUF y cuantizarla con imatrix, generando variantes desde Q8_0 hasta IQ4_XS.

El modelo cuenta con 8.190.735.360 parámetros totales, soporta inglés y coreano y está orientado a generación de texto conversacional. La relevancia práctica de esta recuantización reside en que permite ejecutar un modelo de ~8B en GPU de 16 GB o en Apple Silicon con contextos de hasta 64K, manteniendo una divergencia KL media de 0.0013 frente a BF16 en la variante Q8_0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, torre de texto extraída de Qwen3-VL-8B |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64K (según la model card, con Q8_0) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, IQ4_XS (con imatrix) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | OpenMDW-1.1 (incluye Apache License 2.0 del Qwen Team) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original NVIDIA Cosmos3-Nano; únicamente indica que se trata de la torre de texto de un modelo que parte de Qwen3-VL-8B. La recuantización se realizó con pesos calibrados mediante imatrix y se mide la fidelidad con métricas de KL y top-1 frente a BF16 sobre texto en inglés y coreano. No se especifican datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento multi-turno con plantilla Jinja (`--jinja`).
- Soporte multilingüe limitado a inglés y coreano.
- Compatible con llama.cpp (`llama-cli`, `llama-server`) y, por extensión, con Ollama y otros frontends GGUF.
- No se mencionan capacidades de visión, audio ni tool calling en la model card disponible.

## Casos de uso

- Chat local en GPU de 16 GB o Apple Silicon: usar `Cosmos3-Nano-Text-Q8_0.gguf` (8.7 GB) con `llama-server` a contextos de hasta 64K, ideal para asistentes desplegados en hardware consumer.
- Servicio conversacional bilingüe inglés-coreano: útil para atención al cliente o soporte técnico en entornos con usuarios de ambos idiomas.
- Integración en pipelines de agentes de código: el formato GGUF y la plantilla Jinja permiten su uso con `llama-cli` y `llama-server` dentro de orquestadores de agentes locales.
- Inferencia en CPU para entornos sin GPU: la variante IQ4_XS (4.56 GB) ofrece un equilibrio razonable (KL 0.0222, top-1 92.26%) para servidores sin aceleración gráfica.
- Prototipado y evaluación offline: al ser una cuantización con métricas de fidelidad publicadas frente a BF16, sirve para validar pipelines de generación antes de migrar a un despliegue mayor.
- Despliegue en Mac con Metal: la plataforma soporta Metal, lo que permite usar el modelo en portátiles Apple Silicon sin infraestructura adicional.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización publicadas por el autor (KL y top-1 frente a BF16, sobre inglés y coreano):

| Cuantización | Tamaño | KL media vs BF16 | Top-1 igual vs BF16 |
|---|---|---|---|
| Xylolabs Q8_0 | 8.71 GB | 0.0013 | 97.84% |
| Xylolabs Q6_K | 6.73 GB | 0.0044 | 96.10% |
| Xylolabs Q5_K_M | 5.85 GB | 0.0090 | 94.79% |
| Xylolabs IQ4_XS | 4.56 GB | 0.0222 | 92.26% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~11 GB para Q8_0 (considerando pesos de 8.7 GB más caché KV a 64K), ~4.5 GB para IQ4_XS.
- GPU recomendadas: cualquier GPU de 16 GB o superior (según la model card), incluyendo RTX 4080/4090, A100, H100.
- En consumer GPU: cabe en GPU de 16 GB y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), CUDA, Metal y CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Nano-Text-GGUF | 8.19B | 64K | OpenMDW-1.1 | Hugging Face, GGUF |
| nvidia/Cosmos3-Nano (original) | ~8B (torre texto de Qwen3-VL-8B) | No disponible | OpenMDW-1.1 | Hugging Face |
| Qwen3-VL-8B | ~8B | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo cubre inglés y coreano; el rendimiento en castellano no está evaluado ni garantizado.
- La torre de visión del modelo original no está incluida en esta recuantización (solo texto).
- No se han publicado benchmarks de tareas, por lo que el rendimiento cualitativo frente a otros modelos de tamaño similar no está verificado.
- Requiere una versión de llama.cpp igual o posterior al commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`.
- La licencia OpenMDW-1.1 puede imponer condiciones de uso comercial distintas a Apache 2.0; conviene revisar `LICENSE` y `APACHE_LICENSE` antes de usar en producción.
- Riesgo de alucinación inherente a cualquier modelo generativo; no hay evaluación específica en la información disponible.

## Enlaces

- [Xylolabs/Cosmos3-Nano-Text-GGUF (Hugging Face)](https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF)
- [nvidia/Cosmos3-Nano (modelo base)](https://huggingface.co/nvidia/Cosmos3-Nano)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/cosmos3-nano-text-gguf/)
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Xylolabs Inc (tensix-bfp-gptq)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- Benchmarks de la model card: `./BENCHMARKS.md` (repositorio del modelo)
