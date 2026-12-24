# Xylolabs/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una recopilación de cuantizaciones en formato `.strata` v1.2 (tiers Compact, Balanced y Ultra) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Xylolabs. El objetivo es ofrecer versiones comprimidas del modelo base para despliegue local con requisitos de VRAM acotados (desde 12-16 GB hasta 32 GB+), manteniendo la torre de visión en BF16 y añadiendo sidecars complementarios (PLE-Q4/PLE-Q8_0 y drafter MTP).

El modelo base Qwen4-35B-A3B es un LLM causal con encoder de visión, arquitectura híbrida de atención lineal y atención dispersa, con 35B de parámetros totales y 3B activos (MoE), más 20B de embeddings n-gram y 2B de MTP. Su contexto nativo alcanza 1.000.000 de tokens, lo que lo orienta a cargas agénticas de horizonte largo y tareas multimodales.

La relevancia actual de esta ficha reside en que permite ejecutar un modelo de la familia Qwen4 en hardware de consumo o estaciones de trabajo con 24-32 GB de VRAM, empleando el runtime `strata-q4-lite` (Strata v0.2.27 o posterior).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención dispersa) con encoder de visión y MoE; embeddings n-gram; MTP |
| Parámetros totales | 35B base (3B activos) + 20B n-gram embedding + 2B MTP; pesos del repo cuantizado: 20.480.395.008 |
| Parámetros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card del base) |
| Tipos de cuantización | Strata `.strata` v1.2 en tiers Compact (11,49 GB), Balanced (22,63 GB) y Ultra (28,08 GB); trunk S8_K/S6_K, expertos en slabs mixtos, MTP S4_K, visión BF16; sidecars PLE-Q4 (11,52 GB) y PLE-Q8_0 (21,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.strata` (runtime `strata-q4-lite`), `.gguf` (sidecars PLE), tag `gguf` en el repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, orientada a reducir el coste de caché KV en secuencias largas y habilitar un contexto nativo de 1.000.000 de tokens. Incluye un MoE con 35B totales y 3B activos, hidden dimension de 2048, token embedding de 248.320 (padded) y 10.000.000 de embeddings n-gram (bigramas/trigramas en la capa 2). Adicionalmente incorpora un módulo MTP (multi-token prediction) de 2B parámetros y un encoder de visión.

La cuantización Strata de Xylolabs aplica pesos densos S8_K/S6_K en el trunk con normas, routers y `conv1d` en BF16/FP32, slabs de bits mixtos para los expertos enrutados, S4_K para los expertos del MTP y mantiene la torre de visión en BF16 (0,89 GB). El drafter MTP ocupa 0,36 GB. Los sidecars PLE-Q4 y PLE-Q8_0 codifican los embeddings n-gram en formato GGUF. No se indica si el base tuvo RLHF/DPO explícitos; la model card menciona pre-training y post-training sin detallar la composición del dataset.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`): entrada de imagen y texto con encoder de visión en BF16.
- Razonamiento y tareas agénticas de horizonte largo con contexto nativo de 1.000.000 tokens.
- Programación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (según la model card del base).
- Eficiencia de tokens: niveles de esfuerzo de razonamiento separados y thinking más conciso.
- Despliegue local/self-hosted con tres niveles de compresión seleccionables según presupuesto de memoria.
- Uso con drafter MTP para decodificación especulativa (archivo MTP opcional).
- Capacidades multilingües: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo admite entradas de imagen y texto con contexto de 1.000.000 de tokens, lo que permite conversaciones multi-turno con historiales extensos e imágenes adjuntas en un mismo hilo.
- Asistentes agénticos de horizonte largo: el contexto nativo y la eficiencia de tokens lo hacen adecuado para tareas con muchas iteraciones de tool calling y planificación sostenida, reduciendo el número de rondas necesarias.
- Desarrollo frontend asistido: generación de código y razonamiento sobre capturas de UI, con compresión Balanced (22,63 GB) para servir en una estación de trabajo con 24 GB de VRAM.
- Análisis documental con imágenes: procesamiento de capturas y documentos escaneados combinando visión BF16 con cuantización agresiva del tronco (tier Ultra para 32 GB+ de VRAM).
- Despliegue en dispositivos con memoria limitada: el tier Compact (11,49 GB) permite ejecutar el modelo en GPUs de 12-16 GB usando PLE-Q4 (requiere 16-32 GB de RAM host), orientado a prototipado y entornos con VRAM ajustada.
- Generación de razonamiento económico con MTP: el drafter de 0,36 GB acelera la inferencia en modo especulativo cuando la latencia importa y se dispone de VRAM adicional.
- Investigación sobre cuantización mixta: las métricas KL y top-1 publicadas por tier permiten evaluar el compromiso precisión/memoria y reproducir comparativas con BF16.

## Benchmarks y rendimiento

La model card publica métricas de degradación frente a BF16 (KL divergence y top-1) medidas en `strata-q4-lite` con `--kv fp16` y `PLE-Q8_0.gguf`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Tier | Tamaño | VRAM | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---|---:|---:|---|---|---|
| Compact | 11,49 GB | 12-16 GB | 0,337735 | 0,417236 / 75,97% | 0,238948 / 79,05% | 0,357021 / 72,57% |
| Balanced | 22,63 GB | 24 GB | 0,042947 | 0,052017 / 90,62% | 0,025514 / 92,81% | 0,051308 / 88,93% |
| Ultra | 28,08 GB | 32 GB+ | 0,032505 | 0,037684 / 91,87% | 0,018979 / 93,70% | 0,040851 / 90,22% |

Compact está por debajo de 4,5 bpw y se recomienda solo en configuraciones con memoria limitada.

## Requisitos de hardware

- VRAM estimada: 12-16 GB (Compact), 24 GB (Balanced), 32 GB+ (Ultra).
- RAM host: 16-32 GB con PLE-Q4; 32 GB o más con PLE-Q8_0.
- GPUs recomendadas: RTX 4090 (24 GB) para Balanced, A6000/A100/H100 o GPUs similares de 32 GB+ para Ultra.
- GPU de consumo: la serie RTX con 12-16 GB puede ejecutar Compact; una RTX 4090 de 24 GB ejecuta Balanced.
- Despliegue: el modelo `strata` requiere el runtime `strata-q4-lite` (Strata v0.2.27+), con opción `--serve`. No se indica compatibilidad directa con vLLM, llama.cpp u Ollama empaquetada por el autor.
- Repo total: 96,7 GB (incluye los tres tiers y sidecars).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El propio autor compara cada tier Strata contra el modelo base BF16 de Qwen4-35B-A3B en términos de KL y top-1 (ver tabla de benchmarks).

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Strata | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | apache-2.0 | Hugging Face (`.strata`, GGUF sidecars) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 | no disponible | Hugging Face, vLLM, SGLang, TokenSpeed |

## Limitaciones y advertencias

- El tier Compact tiene una degradación notable (Mean KL 0,338 y top-1 de 75,97% en WikiText-2); no debe usarse en tareas sensibles a precisión.
- El modelo requiere el runtime `strata-q4-lite` (Strata v0.2.27+), no estándar, lo que limita la interoperabilidad con vLLM, llama.cpp u Ollama.
- Los sidecars PLE-Q4/PLE-Q8_0 consumen RAM host adicional; con PLE-Q8_0 se requieren 32 GB+.
- Sesgos conocidos y datos de alucinación no disponibles en la información proporcionada.
- Idiomas soportados no disponibles; el comportamiento multilingüe no puede evaluarse con los datos aportados.
- Licencia apache-2.0 que permite uso comercial, pero las cuantizaciones deben respetar los términos del modelo base (no detallados aquí).
- El tamaño del repo (96,7 GB) obliga a planificar almacenamiento y descarga; conviene seleccionar un solo tier y un sidecar.
- El pipeline se declara `image-text-to-text`, pero no se han publicado evaluaciones de calidad multimodal del modelo cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Strata: https://github.com/Niko1221/Strata
- Repositorio tensix-bfp-gptq (assets Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark del base (blog Qwen): https://qwen.ai/blog?id=qwen4-max
- API Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
