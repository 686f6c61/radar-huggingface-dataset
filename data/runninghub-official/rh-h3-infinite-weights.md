# RunningHub-Official/RH-H3-Infinite-Weights

## Resumen

RH-H3-Infinite-Weights es un repositorio de pesos cuantizados en NVFP4 (formato propietario NVFP4-RHT16) para el sistema RH-H3-Infinite, un pipeline de generación de vídeo con audio en tiempo real construido sobre MiniMax-H3 y SenseNova-Realita-V1.0. Lo publica RunningHub-Official y su propósito no es distribuir un modelo nuevo, sino ofrecer dos checkpoints single-file optimizados para servidores con 1, 4 u 8 GPU NVIDIA RTX 5090 (32 GiB) conectadas mediante PCIe Gen5 Switch sin NVLink.

Cada archivo `.safetensors` empaqueta las 50 capas del transformer en un layout de tiles `SWIZZLE_32_4_4` (`[N//128, K//64, 512]`), junto con pesos no-bloque, proyecciones y cachés AdaLN y metadatos `config.json`. El objetivo declarado es eliminar la cuantización online en inferencia y evitar descargar los 135 GB de pesos BF16 de Realita o los 60+ GB del transformer BF16 de MiniMax-H3.

Es relevante porque propone un formato de despliegue topology-agnostic para hardware Blackwell consumer (SM120, CUDA 13.0) que reduce drásticamente el peso en disco y en VRAM por GPU, aunque con una compatibilidad restringida explícitamente a esa combinación de GPU, driver y topología.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo con audio (50 capas en el checkpoint H3); detalles internos no disponibles |
| Parámetros totales | No disponible (checkpoint H3: 11,67 GiB, 932 tensores; checkpoint Realita: 11,91 GiB, 844 tensores) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 con layout NVFP4-RHT16 (`SWIZZLE_32_4_4`, tiles `[N//128, K//64, 512]`) |
| Idiomas soportados | en, zh |
| Licencia | other (`minimax-h3-and-sensenova-realita-upstream-licenses`) |
| Formato de pesos | safetensors (single-file, con `config.json` embebido) |

## Arquitectura y entrenamiento

Los checkpoints son pesos cuantizados a NVFP4 derivados de dos modelos base: `MiniMaxAI/MiniMax-H3` (modelo de generación de vídeo con audio) y `sensenova/SenseNova-Realita-V1.0`. El checkpoint de H3 incorpora un LoRA `exp4c_g080` con `rank=alpha=128` fusionado en FP32, además de una componente denominada `Curve-AdaLN`. El checkpoint de Realita incluye `non_block`, `time_embedder` y cachés `adaln_b4` / `adaln_std` embebidas.

El diseño técnico clave es el formato NVFP4-RHT16: cada tensor se almacena en un layout de tiles fijo que permite, según la model card, ejecutar el mismo archivo en 1, 4 u 8 GPU mediante zero-copy tile slicing, sin cuantización online en tiempo de inferencia. Los pesos se compilan para `sm_120` con CUDA 13.0. No se proporcionan datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en los modelos base; esa información correspondería a las model cards de MiniMax-H3 y SenseNova-Realita, no a este repositorio.

## Capacidades

- Generación de vídeo a partir de imagen (pipeline `image-to-video`).
- Generación de vídeo con audio sincronizado (audio-video).
- Ejecución en tiempo real, según los tags del repositorio.
- Despliegue multi-GPU en topologías 1×, 4× y 8× RTX 5090 sobre PCIe Gen5 Switch sin NVLink.
- Upscaling de latentes 2D mediante el componente externo LBH-2D Latent Upscaler, para modos `2+2`, `3+3`, `4+4` y 1080p.
- Uso de Qwen3-VL-32B como text encoder (componente upstream de MiniMax-H3).
- Modo "cinema" con storyboard y guard VLM (`--no-vlm-guard`), según los ejemplos de CLI.
- Soporte de idiomas inglés y chino en los prompts.

## Casos de uso

- Generación de vídeo en tiempo real en estaciones de trabajo con una RTX 5090: el checkpoint de 11,67 GiB cabe en los 32 GiB de una sola GPU y evita la cuantización online, lo que reduce la latencia de arranque en flujos interactivos.
- Servidores de inferencia multi-GPU sin NVLink: el formato de tiles permite repartir el mismo archivo entre 4 u 8 GPU con PCIe Gen5 Switch mediante zero-copy slicing, sin necesidad de shards TP4 separados ni de descargar los pesos BF16 completos.
- Pipelines de image-to-video con audio para publicidad o redes sociales: el modelo base MiniMax-H3 genera vídeo y audio conjuntamente, y el checkpoint NVFP4 mantiene el pipeline completo en memoria reduciendo el footprint de almacenamiento.
- Upscaling a 1080p de vídeo generado: combinando el checkpoint con el LBH-2D Latent Upscaler se pueden producir salidas de mayor resolución a partir de latentes de menor coste.
- Investigación en cuantización NVFP4 sobre Blackwell: el repositorio sirve como referencia reproducible de un formato de pesos con layout de tiles fijo y verificación SHA-256, útil para estudiar zero-copy slicing y fusión de LoRA en FP32.
- Despliegue en entornos con almacenamiento limitado: al sustituir los 135 GB de BF16 de Realita y los 60+ GB del transformer de H3 por archivos de ~12 GiB, se reduce drásticamente el espacio en disco y el tiempo de descarga en clústeres.
- Evaluación de generación de vídeo bilingüe (en/zh) con prompts en chino o inglés, aprovechando el text encoder Qwen3-VL-32B del stack upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: cada checkpoint ocupa ~11,7-11,9 GiB en disco; en inferencia se reparte entre 1, 4 u 8 GPU según la topología. No se especifica el pico de VRAM por GPU.
- GPU recomendadas: NVIDIA RTX 5090 (32 GiB), en configuraciones de 1, 4 u 8 unidades con PCIe Gen5 Switch y sin NVLink.
- Compatibilidad: compilado para `sm_120` con CUDA 13.0; la model card advierte explícitamente que no es una garantía de compatibilidad genérica con SM120 ni con otras GPU Blackwell.
- Cabe en GPU consumer: sí, en RTX 5090; no se indica soporte para otras GPU consumer.
- Opciones de despliegue: CLI propio `rh-infinite` (`download`, `doctor`, `cinema`), con backends `1gpu` y multi-GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Componentes adicionales necesarios: VAE, Audio VAE, Qwen3-VL-32B, tokenizers, schedulers y `transformer/config.json` del repo `MiniMaxAI/MiniMax-H3`, más el upscaler `LBH-123-AI/Minimax_h3_latent_Upscaler`.
- Latencia y throughput: no disponibles; la model card menciona "real-time" como tag sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RH-H3-Infinite-Weights (H3 NVFP4) | 11,67 GiB en disco, 932 tensores | No disponible | No disponible | other (upstream MiniMax-H3 + SenseNova-Realita) | Hugging Face, repo RunningHub-Official |
| RH-H3-Infinite-Weights (Realita NVFP4) | 11,91 GiB en disco, 844 tensores | No disponible | No disponible | other (upstream) | Hugging Face, repo RunningHub-Official |
| MiniMax-H3 (BF16 upstream) | Transformer 60+ GB | No disponible | No disponible | Según repo MiniMaxAI/MiniMax-H3 | Hugging Face, MiniMaxAI |
| SenseNova-Realita-V1.0 (BF16 upstream) | ~135 GB | No disponible | No disponible | Según repo sensenova/SenseNova-Realita-V1.0 | Hugging Face, sensenova |

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos están compilados para `sm_120` con CUDA 13.0 y verificados solo en RTX 5090 con PCIe Gen5 Switch sin NVLink; la model card niega explícitamente que sea una garantía de compatibilidad genérica con Blackwell.
- Licencia `other` con nombre `minimax-h3-and-sensenova-realita-upstream-licenses`: el uso comercial está sujeto a las licencias de MiniMax-H3 y SenseNova-Realita, cuyos términos no se detallan en este repositorio.
- Dependencia de componentes upstream no incluidos: sin el VAE, Audio VAE, Qwen3-VL-32B y el upscaler de LBH-123-AI, los checkpoints no son funcionales por sí solos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia pública de validación independiente.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- No hay información sobre sesgos, tasas de alucinación, límites de contexto ni comportamiento en producción más allá de lo indicado en la model card.
- El pipeline de generación de vídeo con audio puede producir contenido sintético; no se documentan mecanismos de filtrado o moderación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RunningHub-Official/RH-H3-Infinite-Weights
- Código RH-H3-Infinite: https://github.com/RunningHubAI/RH-H3-Infinite
- Avisos de terceros y licencias: https://github.com/RunningHubAI/RH-H3-Infinite/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base SenseNova-Realita-V1.0: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Upscaler de latentes: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
- Sitio de RunningHub: https://www.runninghub.ai
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit
