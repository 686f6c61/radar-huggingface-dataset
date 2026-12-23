# rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1

## Resumen

Qwen4-35B-A3B-PrismaQuant-UTQ1 es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario rdtand mediante la herramienta PrismaQuant 1.0 en formato `pqx-1.0`. Se trata de un modelo de arquitectura híbrida GatedDeltaNet + QSA con 40 capas y 256 expertos MoE (top_k=8), por lo que el modelo base combina mecanismos de atención lineal y atención estándar con mezcla de expertos.

El repositorio agrupa en un único espacio de Hugging Face múltiples ramas (`--revision`) con distintos niveles de compresión: desde 2,22 bits por parámetro (12 GB) hasta 5,67 bpp (equivalente a FP16 sin pérdida), incluyendo variantes con visión BF16 completa y cabezas MTP para decodificación especulativa. La rama principal (`main` / `2.69bit-16GB`) aplica UTQ1 PACT + SVH-QAD y está pensada para GPUs de 16 GB.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B parámetros totales en GPUs de consumo (RTX 4060 Ti 16G, 4070, 4080, 4090, AMD RX 9070 XT) mediante vLLM con el plugin `vllm-pqx`, con asignación de sensibilidad PACT por capa Linear y embeddings por capa (PLE) transmitidos desde RAM del host.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida GatedDeltaNet + QSA (MoE, 40 capas, 256 expertos, top_k=8) |
| Parámetros totales | 34,13B cuantizables (metadatos del Hub: 6.645.780.096 pesos en el repo) |
| Parámetros activos | No disponible (el nombre indica A3B, ~3B activos, pero no se detalla en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | UTQ1 (Unrotated Continuous-Rate Trellis Quantization), precisión mixta PACT + SVH-QAD; ramas de 2,22 / 2,69 / 3,45 / 4,10 / 5,67 bpp |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `pqx-1.0`, plugin vLLM `pqx`; librería `mlx` declarada en el Hub) |
| Tamaño del repositorio | 119,3 GB (todas las ramas deduplicadas) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas GatedDeltaNet (atención lineal con estado recurrente) con capas QSA (atención cuadrática estándar), organizadas en 40 capas con 256 expertos MoE y enrutamiento top_k=8. La cuantización PrismaQuant 1.0 aplica asignación de sensibilidad PACT por cada capa Linear y excluye cero hojas del proceso de cuantización, cubriendo los 34,13B parámetros cuantizables.

El proceso UTQ1 (Unrotated Continuous-Rate Trellis Quantization) produce ficheros con tasas de bits variables por capa, complementados con Per-Layer Embeddings (`ngram_embedding.safetensors`) que en los niveles de 12–24 GB usan K=4 (10,56 GB) y en el nivel de máxima calidad K=8 (20,80 GB, con -0,000775 KL frente a K=4). Las ramas con visión conservan el codificador visual BF16 exacto del modelo original (+0,89 GB), y las ramas de 20 GB o más incluyen una cabeza MTP cuantizada a 4,0 bpp denso + 2,0 bpp enrutado (260 MB, 6,6 veces menor que el MTP BF16 de 1,72 GB) para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y multilingüe.
- Razonamiento y matemáticas (capacidad esperable del modelo base, no verificada con benchmarks en la información disponible).
- Generación de código (capacidad esperable del modelo base, no verificada).
- Soporte de visión en las ramas `*-vision` mediante codificador visual BF16 completo.
- Decodificación especulativa mediante cabeza MTP cuantizada (opt-in con `--speculative-config` en vLLM).
- Modo de razonamiento con etiquetas think (según la nomenclatura del modelo base Qwen4; no confirmado explícitamente en la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: la rama `2.69bit-16GB` (rama principal) permite servir el modelo en tarjetas de 16 GB como RTX 4060 Ti 16G, RTX 4070/4080/4090 o AMD RX 9070 XT mediante vLLM con `--enforce-eager --gpu-memory-utilization 0.88`, manteniendo los Per-Layer Embeddings transmitidos desde RAM del host.
- Servidores de memoria unificada: en DGX Spark 128 GB o Strix Halo, la rama principal se ejecuta con todos los pesos residentes y CUDA Graphs activados, aprovechando la memoria unificada para no paginar los PLE.
- Inferencia multilingüe de propósito general: el modelo soporta inglés y multilingüe, adecuado para tareas de generación de texto y resumen en varios idiomas.
- Análisis de imágenes en producción: las ramas `3.45bit-20GB-vision` y `4.10bit-24GB-vision` incorporan el codificador visual BF16 completo (+0,89 GB), útil para pipelines de descripción de imágenes o extracción de información visual.
- Decodificación de baja latencia: las ramas de 20 GB o más incluyen la cabeza MTP UTQ1 (260 MB) que, activada con `--speculative-config`, acelera la generación mediante decodificación especulativa sin coste de VRAM cuando no se usa.
- Evaluación de cuantización en investigación: el repositorio ofrece siete niveles de compresión con métricas KL held-out publicadas, útil para estudiar el compromiso entre tasa de bits y calidad en modelos MoE híbridos.
- Sustitución de FP16 en entornos con restricciones de memoria: la rama `5.67bit-lossless-vision` (KL crudo 0,0179 frente al suelo FP16↔BF16 de 0,0176) permite ejecutar el modelo con calidad equivalente a FP16 en menos memoria.

## Benchmarks y rendimiento

La model card publica métricas de calidad de cuantización (KL held-out frente al modelo BF16, sobre 61.313 objetivos, 0 exclusiones):

| Rama (`--revision`) | bpp | Cuerpo (GB) | Visión | MTP | Disco total (GB) | KL BF16 held-out (`kl_max`) | Top-1 | PPL |
|---|---:|---:|---|---|---:|---:|---:|---:|
| `2.22bit-12GB` | 2,2165 | 11,28 | No | No | No disponible | No disponible | No disponible | No disponible |
| `main` / `2.69bit-16GB` | 2,69 | No disponible | No | No | No disponible | No disponible | No disponible | No disponible |
| `3.45bit-20GB` | 3,45 | No disponible | No | 260 MB opt-in | No disponible | No disponible | No disponible | No disponible |
| `3.45bit-20GB-vision` | 3,45 | No disponible | BF16 (+0,89 GB) | 260 MB opt-in | No disponible | No disponible | No disponible | No disponible |
| `4.10bit-24GB` | 4,10 | No disponible | No | 260 MB opt-in | No disponible | No disponible | No disponible | No disponible |
| `4.10bit-24GB-vision` | 4,10 | No disponible | BF16 (+0,89 GB) | 260 MB opt-in | No disponible | No disponible | No disponible | No disponible |
| `5.67bit-lossless-vision` | 5,67 | No disponible | BF16 (+0,89 GB) | 260 MB opt-in | No disponible | 0,0179 raw KL (suelo FP16↔BF16: 0,0176) | No disponible | No disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 12 GB (rama `2.22bit-12GB`) hasta 24 GB (rama `4.10bit-24GB`) para el cuerpo cuantizado; la rama de visión añade 0,89 GB y el MTP 260 MB (0 B si no se activa `--speculative-config`).
- GPUs recomendadas: NVIDIA CUDA con kernels `pqx-ext` para `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120` y `sm_121a` (A100, H100, RTX 30/40/50); AMD ROCm 7.14 en RDNA 3/3.5/4 (`gfx1100`, `gfx1151`, `gfx1200`, `gfx1201`, p. ej. RX 9070 XT 16 GB).
- GPU de consumo: sí, en RTX 4060 Ti 16G, 4070, 4080, 4090, 5070 Ti, 5080 y AMD RX 9070 XT 16 GB con `--enforce-eager --gpu-memory-utilization 0.88`.
- Memoria unificada: DGX Spark 128 GB y Strix Halo admiten todos los pesos residentes con CUDA Graphs.
- Despliegue: vLLM >= 0.36 con `vllm-pqx >= 0.2.0` (plugin `pqx` autodetectado por `config.json`); la librería `mlx` está declarada en el Hub y SGLang se menciona como soporte futuro. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PrismaQuant-UTQ1 (este) | 34,13B cuantizables (base 35B-A3B) | No disponible | Apache-2.0 | safetensors `pqx-1.0` | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos (según nomenclatura) | No disponible | Apache-2.0 | safetensors BF16 | Hugging Face |
| Otras cuantizaciones del mismo base (p. ej. GGUF/AWQ/GPTQ) | 35B | No disponible | Apache-2.0 | GGUF, etc. | No verificado en la información disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 23 de diciembre de 2026; no hay evidencia comunitaria de validación en producción.
- La cuantización UTQ1 requiere el plugin `vllm-pqx` y kernels precompilados específicos por arquitectura GPU; no funciona con vLLM estándar sin el plugin.
- Las ramas de texto (`--language-model-only`) omiten el codificador visual; para multimodal hay que usar las ramas `*-vision`.
- Los Per-Layer Embeddings en tarjetas de 12–24 GB se transmiten desde RAM del host, lo que introduce dependencia de ancho de banda PCIe y puede aumentar la latencia.
- La rama `2.22bit-12GB` no publica métricas KL en la información disponible, por lo que su degradación de calidad no está cuantificada.
- El modelo base está entrenado principalmente en inglés y multilingüe; no se detalla la cobertura de idiomas concretos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo generativo de este tipo.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El tamaño del repositorio (119,3 GB) exige descargar solo la rama necesaria mediante `--revision` para evitar descargas completas.

## Enlaces

- Hugging Face: https://huggingface.co/rdtand/Qwen4-35B-A3B-PrismaQuant-UTQ1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio PrismaQuant: https://github.com/RobTand/prismaquant
- Plugin vLLM: https://github.com/RobTand/vllm-pqx
- Índice ROCm de paquetes: https://prismaquant.org/whl/rocm714
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
