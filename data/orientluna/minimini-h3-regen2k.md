# OrientLuna/MiniMini-H3-Regen2K

## Resumen

MiniMini-H3-Regen2K es un checkpoint de refinamiento latente de vídeo en etapa 2 (Stage-2), desarrollado por OrientLuna, que integra los adaptadores de refinamiento de Open-H3-Regenerate-2K dentro de una base MiniMax-H3 podada y cuantizada en formato mixto W3A8/W4A8 con SVDQuant. Su función es actuar como motor compacto de superresolución y regeneración de latentes para llevar vídeo de 1080p a 2K, partiendo de los latentes generados en una primera pasada (Pass-1) por el modelo base MiniMax-H3.

El modelo resuelve un problema concreto: la pérdida de legibilidad de rótulos y texto CJK (chino/japonés) durante el refinamiento agresivo de vídeo. Para ello incorpora perfiles de ruido (`regen_profiles.json`) que permiten ajustar el punto de arranque del refinamiento (`t_start`) y así preservar la fidelidad de los trazos frente a la síntesis de microtextura. El checkpoint pesa 8,8 GiB y se distribuye con un workflow de ComfyUI listo para usar.

Es relevante ahora porque ofrece refinamiento 1080p/2K en GPUs de consumo (16 GB o más), con tiempos medidos en una RTX 4090 de aproximadamente 176 s de refinamiento más 10,5 s de decodificación a 1080p, y porque empaqueta una base cuantizada SVDQuant que reduce el peso del motor sin renunciar a los adaptadores de la etapa de regeneración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) derivada de MiniMax-H3, con FFN podada a `[8960, 14336]` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta W3A8 / W4A8 con SVDQuant |
| Idiomas soportados | no disponible (orientado a preservación de texto CJK e inglés en vídeo) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (`minimini-h3-regen2k-svdq-v1.0.safetensors`, 8,8 GiB) |

## Arquitectura y entrenamiento

El modelo se construye sobre MiniMax-H3, un modelo de difusión para vídeo, y sobre los adaptadores de refinamiento de Efficient-Large-Model/Open-H3-Regenerate-2K. La innovación principal es la co-diseño de un formato de cuantización mixta W3A8/W4A8 junto con SVDQuant, que permite comprimir el motor de refinamiento a 8,8 GiB manteniendo los adaptadores de la etapa de regeneración. La FFN está podada a anchos `[8960, 14336]`.

El entrenamiento y ajuste se orientan a la etapa 2 del pipeline: re-ruido de latentes escalados procedentes de la Pass-1 y refinamiento en 3 pasos con schedules de sigmas configurables. Los perfiles `creative` (`t_start = 0.909375`), `balanced` (`t_start = 0.50`) y `text_preserve` (`t_start = 0.30`) controlan la agresividad del re-ruido. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF/DPO. El checkpoint requiere un runtime específico (OrbitX2V >= 0.5.0) y no es compatible con el cargador estándar `Load Diffusion Model` de ComfyUI.

## Capacidades

- Superresolución y refinamiento latente de vídeo de 1080p a 2K en una etapa de difusión de 3 pasos.
- Preservación de texto CJK e inglés en rótulos y señalética (perfiles `balanced` y `text_preserve`).
- Refinamiento de microtextura y detalle fino (perfil `creative`, a costa de legibilidad de texto).
- Integración con el pipeline MiniMax-H3 (Pass-1 + Pass-2) mediante latentes escalados.
- Decodificación rápida con VAE no causal de 24 capas (`fast_h3_vae_noncausal_24l_bf16`), aproximadamente 10,5 s a 1080p frente a 33,8 s del VAE estándar de 36 capas.
- Soporte de modo streaming con ventanas (`keep=32`, `keep=8`, `window3 keep=36`) para reducir VRAM.
- No se documentan capacidades de tool calling, agentes, audio ni visión más allá del pipeline de vídeo.

## Casos de uso

- Restauración y escalado de vídeo generado: aplicar el modelo como Pass-2 sobre latentes de MiniMax-H3 para llevar una salida de 1080p a 2K preservando detalle, usando el perfil `balanced` como opción por defecto.
- Postproducción de escenas con rotulación: en planos con carteles en chino o japonés (por ejemplo, escaparates, señales de calle), el perfil `text_preserve` mantiene la legibilidad de los trazos donde `creative` los deforma.
- Pipelines de generación de vídeo en producción con ComfyUI: cargar el workflow `workflow_comfyui_1080p_balanced.json` y encadenar Pass-1 y Pass-2 para obtener clips finales de alta resolución con tiempos medidos.
- Prototipado en GPU de consumo: con 16 GB de VRAM y `--reserve-vram 3.5`, ejecutar el refinamiento a 1080p en una RTX 4090 en aproximadamente 176 s más decodificación.
- Investigación en cuantización de modelos de difusión: servir como referencia reproducible de formato mixto W3A8/W4A8 con SVDQuant para estudiar el impacto en calidad frente al modelo sin cuantizar.
- Evaluación de fidelidad de texto en vídeo generado: usar los demos comparativos (`compare_hanzi_t909_t500_t300.mp4`) para medir la degradación de rótulos según el schedule de ruido.
- Despliegue con memoria limitada: emplear el modo streaming (`keep=8` a 2K, 14,06 GiB; `window3 keep=36` a 2K, 13,08 GiB) para mantener la etapa 2 por debajo de 16 GiB.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de tiempo y VRAM del autor, no benchmarks de calidad estándar (MMLU, HumanEval, etc.).

| Perfil | Sigmas (3 pasos) | VAE | Refinamiento + decodificación 1080p (RTX 4090) | VRAM pico | Observación de rótulos |
|---|---|---|---|---|---|
| `creative` | `[0.9094, 0.8571, 0.6667, 0.0]` | Fast 24L | 176,26 s + 10,46 s (`keep=50`) / 175,76 s + 9,71 s (`keep=32`) | 14,38 GiB / 12,92 GiB | Deforma `居酒屋` / `RAMEN` → `RARIEN` |
| `balanced` | `[0.50, 0.30, 0.12, 0.0]` | Fast 24L | 176,04 s + 10,54 s (`keep=50`) | 18,07 GiB | Mantiene rótulos CJK/inglés legibles y detalle de lluvia |
| `text_preserve` | `[0.30, 0.18, 0.08, 0.0]` | Fast 24L | 176,01 s + 10,54 s (`keep=50`) | 18,07 GiB | Máxima fidelidad de trazos con deriva mínima |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,07 GiB con `keep=50` a resolución completa en RTX 4090; 12,92 GiB con `keep=32` a 1080p; 14,06 GiB con `keep=8` a 2K; 13,08 GiB con `window3 keep=36` a 2K.
- GPU recomendadas: RTX 4090 (mediciones del autor); se recomienda GPU con 16 GB o más. En GPUs físicas de 16 GB, iniciar ComfyUI con `--reserve-vram 3.5`.
- Cabe en GPU de consumo: sí, en RTX 4090 y en GPUs de 16 GB con modo streaming.
- Opciones de despliegue: ComfyUI con `ComfyUI-OrbitX2V >= 0.5.0` (que instala `orbit-x2v >= 0.5.0`), o CLI `orbit-x2v dense`. Requiere CUDA de NVIDIA, ComfyUI actualizado con soporte `w3a8_int8` y `comfy-kitchen >= 0.2.42`.
- Latencia y throughput: refinamiento 1080p de aproximadamente 176 s más decodificación de aproximadamente 10,5 s con VAE Fast 24L en RTX 4090.
- RAM de host: si es de 32 GB o menos, ejecutar Pass-1 y Pass-2 por separado o usar el CLI `orbit-x2v dense`.
- Modelos acompañantes: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_fp16.safetensors`, `minimax_h3_audio_vae_fp32.safetensors` (de Comfy-Org/MiniMax-H3); `minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors` y `fast_h3_vae_noncausal_24l_bf16.safetensors` (de Efficient-Large-Model/Open-H3-Regenerate-2K).

## Comparativa con modelos similares

| Modelo | Tipo | Peso | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Regen2K | Refinamiento latente Stage-2 (derivado) | 8,8 GiB | W3A8/W4A8 + SVDQuant | MiniMax H3 Community License | Hugging Face, ModelScope |
| Open-H3-Regenerate-2K | Refinamiento latente Stage-2 (base) | no disponible | bf16 | no disponible en la información | Hugging Face |
| MiniMax-H3 | Modelo base de difusión de vídeo | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Requiere runtime específico: no funciona con el cargador estándar `Load Diffusion Model` de ComfyUI; necesita `ComfyUI-OrbitX2V >= 0.5.0` u `orbit-x2v >= 0.5.0`.
- La licencia MiniMax H3 Community License Agreement incluye restricciones territoriales aplicables; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El perfil `creative` degrada la legibilidad de texto CJK e inglés (por ejemplo, `RAMEN` → `RARIEN`); para producción con rotulación usar `balanced` o `text_preserve`.
- El refinamiento a resolución completa con `keep=50` supera los 16 GiB (18,07 GiB), por lo que no cabe en GPUs de 16 GB sin modo streaming.
- Con RAM de host de 32 GB o menos es necesario separar Pass-1 y Pass-2 o usar el CLI.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática más allá de la preservación de texto en vídeo.
- El modelo es un derivado de investigación con 94 descargas y 0 likes en el momento de la ficha; madurez y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Regen2K
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Open-H3-Regenerate-2K: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Modelos acompañantes Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
