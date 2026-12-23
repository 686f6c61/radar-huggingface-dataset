# Xylolabs/MiniMax-H3-Image-NVFP4

## Resumen

MiniMax-H3-Image-NVFP4 es una cuantización en formato NVFP4 de MiniMax-H3-Image, un modelo de difusión texto-a-imagen desarrollado por MiniMax (publicado bajo pesos abiertos). La conversión la realiza Xylolabs como proyecto comunitario independiente, y redistribuye el checkpoint en un único archivo safetensors compatible directamente con ComfyUI. El modelo original emplea una arquitectura de difusión con un transformer (DiT) de 50 bloques (`blocks.0..49`), del que se han cuantizado 200 matrices mediante cuantización OBS (Optimal Brain Surgeon) a 4 bits.

La relevancia de esta versión radica en la reducción del peso del checkpoint a 12,5 GB, lo que permite ejecutar un modelo de generación de imágenes de alta calidad en GPUs de consumo y en entornos ComfyUI estándar, a cambio de una pérdida medible de fidelidad frente al BF16 original (PSNR de 17,19 dB en modo W4A16 y 16,49 dB en W4A4 dinámico). Se distribuye bajo la MiniMax-H3-Image Community License Agreement, con las restricciones de uso aceptable que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image) con transformer DiT de 50 bloques (`blocks.0..49`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 dinamico), 200 matrices cuantizadas con OBS |
| Idiomas soportados | no disponible (prompts en texto; el modelo base no declara lista de idiomas) |
| Licencia | MiniMax-H3-Image Community License Agreement (license: other) |
| Formato de pesos | safetensors (single-file, `diffusion_models/minimax_h3_image_pruned_nvfp4.safetensors`) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un modelo de difusión texto-a-imagen con un transformer de difusión (DiT) compuesto por 50 bloques. Esta versión cuantizada no modifica la arquitectura: sustituye los pesos de 200 matrices de los bloques por representaciones NVFP4 (4 bits) obtenidas mediante cuantización OBS, manteniendo el resto de componentes (encoder de texto y VAE) en sus versiones originales de ComfyUI. El checkpoint es un archivo único ("single-file") que se carga en ComfyUI estándar con `comfy-kitchen 0.2.43` y un sampler Euler simple de 6 pasos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización se evaluó en NVIDIA H200 con PyTorch `2.15.0+cu132`, a resolución 1024x1024, con 6 pasos PDD y 8 prompts de validación, comparando frente a BF16 podado y sin podar. La versión W4A4 dinámica se emuló por software en SM90 (arquitectura Hopper).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resolución 1024x1024.
- Edición de imágenes y expansión de prompts, disponibles en el modelo base MiniMax-H3-Image (documentadas en la API de MiniMax).
- Carga directa en ComfyUI como checkpoint single-file, sin necesidad de nodos personalizados adicionales.
- Ejecución con sampler Euler simple en 6 pasos, lo que reduce el coste de inferencia.
- Compatible con el ecosistema de pesos cuantizados NVFP4 (W4A16 y W4A4).
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes: es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Generación de ilustraciones y concept art en flujos ComfyUI: el checkpoint single-file se carga directamente en ComfyUI y permite generar imágenes a 1024x1024 con 6 pasos, adecuado para prototipado rápido en estaciones de trabajo con GPU de consumo.
- Prototipado de pipelines de difusión en investigación: al reducir el peso a 12,5 GB, permite validar arquitecturas DiT y comparar configuraciones de cuantización (W4A16 frente a W4A4) en hardware limitado antes de escalar a BF16.
- Integración en herramientas de diseño asistido por IA: el modelo puede servir como backend local de generación de imágenes para aplicaciones de diseño que requieran privacidad de datos y no puedan depender de una API externa.
- Evaluación de cuantización NVFP4: útil para investigadores que estudien el impacto de la cuantización de 4 bits en modelos de difusión, con métricas publicadas (PSNR, SSIM, MSE latente) frente a BF16.
- Generación de recursos para videojuegos y multimedia: producción de texturas, fondos y assets a 1024x1024 en entornos con GPUs de gama media-alta, aprovechando la reducción de memoria del checkpoint.
- Despliegue en entornos de inferencia con vLLM: la model card enlaza una guía de despliegue con vllm-project/vllm, orientada a servir el modelo en infraestructura de producción.
- Comparación de formatos: el mismo autor publica una versión Tenstorrent-Tensix, lo que permite comparar el rendimiento de NVFP4 frente a otros formatos de cuantización en el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en NVIDIA H200 (PyTorch `2.15.0+cu132`, 1024x1024, 6 pasos PDD, 8 prompts de validación, W4A4 emulado por software en SM90) frente a BF16:

| Cuantizacion | Tamano (GB) | PSNR vs BF16 podado (dB) | SSIM vs podado | MSE latente vs podado | PSNR vs BF16 sin podar (dB) | SSIM vs sin podar |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 12,538 | 17,187 | 0,75226 | 0,160061 | 17,226 | 0,74703 |
| Xylolabs NVFP4 (W4A4 dinamico, SM90 emulado) | 12,538 | 16,488 | 0,67158 | 0,240309 | 16,266 | 0,67670 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son de fidelidad de reconstrucción de imagen frente al modelo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 12,5 GB; con el encoder de texto y el VAE de ComfyUI, se estima un uso total en torno a 16-20 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA H200 (validada por el autor), GPUs Hopper (SM90) para soporte nativo de NVFP4; en arquitecturas anteriores el formato NVFP4 puede requerir emulación por software.
- Cabe en GPU de consumo: no confirmado; el peso de 12,5 GB sugiere que podría caber en GPUs de 24 GB (RTX 4090), pero no hay validación publicada.
- Opciones de despliegue: ComfyUI estándar (`comfy-kitchen 0.2.43`), vllm-project/vllm (según la guía de Model Zoo de Xylolabs), y carga directa del safetensors.
- Latencia y throughput estimados: no disponibles; la model card indica 6 pasos Euler simple pero no publica tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-NVFP4 (este) | no disponible | no disponible | PSNR 17,19 dB (W4A16) vs BF16 podado | MiniMax-H3-Image Community License | Hugging Face, 12,5 GB |
| MiniMax-H3-Image (BF16, base) | no disponible | no disponible | Referencia BF16 | MiniMax-H3-Image Community License | Hugging Face |
| MiniMax-H3-Image-Tenstorrent-Tensix | no disponible | no disponible | no disponible | MiniMax-H3-Image Community License | Hugging Face (mismo autor) |
| Referencias GGUF Q4_K_M | no disponible | no disponible | Comparativas en BENCHMARKS.md | MiniMax-H3-Image Community License | Hugging Face |

No se dispone de datos de parámetros ni de contexto de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad frente a BF16: PSNR de 17,19 dB (W4A16) y 16,49 dB (W4A4) frente al modelo podado, con SSIM de 0,752 y 0,672 respectivamente; la cuantización a 4 bits degrada la calidad de imagen de forma medible.
- La variante W4A4 dinámica se evaluó mediante emulación por software en SM90; el rendimiento real en otras arquitecturas puede diferir.
- Licencia restrictiva: sujeta a la MiniMax-H3-Image Community License Agreement, incluyendo la Sección V y el Exhibit A (Acceptable Use Policy); el uso comercial y la redistribución están condicionados a esas cláusulas.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- No se declaran idiomas soportados para los prompts; el comportamiento multilingüe no está documentado.
- No hay datos publicados sobre sesgos, tasa de alucinación visual ni limitaciones de resolución más allá de 1024x1024.
- El modelo base está podado ("pruned"), lo que puede afectar a la calidad respecto a la versión sin podar; las métricas se ofrecen frente a ambas referencias.
- Requiere emparejar con el encoder de texto y el VAE originales de ComfyUI; no es un paquete autocontenido.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/MiniMax-H3-Image-NVFP4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Repositorio GitHub de MiniMax-H3-Image: https://github.com/MiniMax-AI/MiniMax-H3-Image
- Guía de ejecución Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/minimax-h3-image-nvfp4/
- vllm-project/vllm: https://github.com/vllm-project/vllm
- Version Tenstorrent-Tensix: https://huggingface.co/Xylolabs/MiniMax-H3-Image-Tenstorrent-Tensix
- ModelScope: https://modelscope.cn/models/MiniMax/MiniMax-H3-Image
- API global: https://platform.minimax.io/docs/guides/image-generation
- API China: https://platform.minimax.cn/docs/guides/image-generation
- WebApp global: https://hailuoai.video/
- Documentación de licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
