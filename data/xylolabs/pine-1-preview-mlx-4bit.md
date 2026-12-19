# Xylolabs/Pine-1-Preview-MLX-4bit

## Resumen

Pine-1-Preview-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Pine-1-Preview de Xylolabs, un MoE híbrido de 35B parámetros totales con 3B activos por token, derivado de Qwen/Qwen4-35B-A3B. El modelo base combina una arquitectura híbrida de Gated DeltaNet y atención dispersa con un codificador de visión y un cabezal nativo de predicción multi-token (MTP), y ha sido ajustado con SFT y RL verificable en inglés y coreano para razonamiento, código y uso de herramientas.

Esta variante cuantizada reduce el peso total a 36,15 GB (frente a los 61,15 GB de la versión MLX-8bit), lo que permite ejecutar el modelo en Macs Apple Silicon de 48-64 GB de memoria unificada. La cuantización aplica 4/5 bits afines a los expertos enrutados, 4 bits a PLE, 8 bits a atención, DeltaNet, embeddings y `lm_head`, y mantiene normas, routers y visión en BF16/FP32. Incluye además el codificador de visión en BF16 (893 MB) y un drafter MTP de 8 bits (913 MB) para decodificación especulativa.

Su relevancia radica en ofrecer un MoE multimodal de 35B con contexto de hasta 1.048.576 tokens en hardware de consumo Apple, con pérdida de precisión medida y documentada frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Gated DeltaNet + atención dispersa) + codificador de visión + MTP nativo |
| Parametros totales | 35B (+ 20B de embedding n-gram) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings) |
| Tipos de cuantizacion | 4-bit MLX (expertos 4/5-bit afín, group_size=64; PLE 4-bit; atención/DeltaNet/embeddings/lm_head 8-bit; normas/routers/visión BF16/FP32; MTP 8-bit) |
| Idiomas soportados | Inglés y coreano (según la model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 36,2 GB |

## Arquitectura y entrenamiento

El modelo base Pine-1-Preview parte de Qwen/Qwen4-35B-A3B y conserva su tokenizador de 248.320 tokens y su codificador de visión. La arquitectura tiene 40 capas organizadas como 10 bloques de (3 × Gated DeltaNet + 1 × atención dispersa), dimensión oculta de 2.048, 32 cabezas V / 16 QK en DeltaNet (dim 128) y 16 Q / 2 KV en atención dispersa (dim 256). El MoE cuenta con 256 expertos enrutados, de los que se activan 8 más 1 compartido, con dimensión 512. El post-entrenamiento consistió en SFT y RL verificable en inglés y coreano.

Destaca el cabezal MTP nativo de 31 tensores (K=1..3), entrenado con los pesos base congelados y con una deriva de logits base de 0,000000; reporta tasas de aceptación de tokens del 82,0% (K=1), 74,1% (K=2) y 66,4% (K=3). La cuantización MLX-4bit mantiene el codificador de visión en BF16 y añade shards PLE n-gram de capa 2 y un drafter MTP de 8 bits.

## Capacidades

- Generación de texto multimodal (texto e imagen) con pipeline `text-generation`.
- Razonamiento, código y uso de herramientas, según el ajuste del modelo base.
- Decodificación especulativa mediante MTP nativo (K=1..3).
- Contexto largo de hasta 1.048.576 tokens.
- Capacidades multilingües en inglés y coreano.
- Soporte de conversación multi-turno (`conversational`).
- Visión mediante codificador BF16 incluido en el repo.

## Casos de uso

- Asistente de razonamiento en local para Macs de 48-64 GB: el modelo cabe en memoria unificada con 36,15 GB de pesos y permite consultas de razonamiento complejo sin depender de la nube.
- Análisis de documentos e imágenes en escritorio: el codificador de visión BF16 incluido permite tareas multimodales combinadas con el contexto de 1M tokens para documentos extensos.
- Generación y revisión de código con tool calling: el ajuste en RL verificable y el soporte de herramientas lo hacen adecuado para pipelines de desarrollo asistido en entornos Apple Silicon.
- Agentes multi-paso con contexto largo: la ventana de 1.048.576 tokens permite mantener historiales extensos de herramientas y observaciones en flujos agénticos.
- Despliegue con decodificación especulativa: el drafter MTP de 8 bits acelera la generación en `oMLX` con `mtp_enabled = true`, útil para aplicaciones interactivas con requisitos de latencia.
- Procesamiento de texto en inglés y coreano: aplicaciones de atención al cliente o resumen bilingüe aprovechando el ajuste específico en ambos idiomas.
- Evaluación e investigación de cuantización: el repo incluye métricas de KL y top-1 frente a BF16, útil para estudiar el impacto de la cuantización 4-bit en MoE multimodales.

## Benchmarks y rendimiento

Precisión de la cuantización medida en `mlx-lm` frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 61,15 GB | 0,021141 | 93,76% | 0,027666 | 0,020919 | 94,16% | 7/7 |
| Xylolabs MLX-4bit | 36,15 GB | 0,035871 | 92,10% | 0,041362 | 0,043594 | 92,02% | 7/7 |

Benchmarks del modelo base (parcial, datos disponibles en la model card):

| Categoría | Benchmark | Pine-1-Preview (Full) | Pine-1-Preview (Std) | Qwen4-35B-A3B |
|---|---|---:|---:|---:|
| Razonamiento | AIME 2026 | 83,3% | 53,3% | 50,0% |

El resto de resultados de benchmarks del modelo base se presenta en una imagen de la model card y no está disponible en texto.

## Requisitos de hardware

- Memoria: 36,15 GB de pesos; recomendado para Macs Apple Silicon de 48-64 GB o más.
- En Macs de 48 GB se indica habilitar `qwen4_ple_ssd_offload` en `oMLX` para descargar PLE a SSD.
- En Macs de 96 GB o más se recomienda la variante MLX-8bit (61,15 GB).
- No cabe en GPU consumer NVIDIA convencionales por el formato MLX; está orientado a Apple Silicon.
- Despliegue: `mlx-lm >= 0.32.3` con `mlx >= 0.32.5` para texto; `oMLX >= 0.8.6rc1` para visión, offload PLE y decodificación MTP.
- Comandos: `mlx_lm.generate --model Xylolabs/Pine-1-Preview-MLX-4bit --prompt "Hello"` o `omlx serve --model-dir ./models`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Preview-MLX-4bit | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Hugging Face (MLX) |
| Pine-1-Preview-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Hugging Face (MLX, 61,15 GB) |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Raon-1-mini | no disponible | no disponible | no disponible | no disponible |
| Kanana-2-30B-Inst | 30B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación medible: KL de 0,035871 en WikiText-2 y top-1 del 92,10% frente a BF16.
- El ajuste del modelo base está orientado a inglés y coreano; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de seguridad o sesgos en la información disponible.
- Requiere hardware Apple Silicon y versiones específicas de `mlx`, `mlx-lm` u `oMLX`; no es directamente desplegable en vLLM, TGI o llama.cpp.
- En Macs de 48 GB puede requerir offload de PLE a SSD, con impacto en latencia no cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El repositorio tiene 69 descargas y 0 likes; es una variante reciente con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Homepage: https://xylolabs.com/en/
- GitHub: https://github.com/XylolabsInc
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
