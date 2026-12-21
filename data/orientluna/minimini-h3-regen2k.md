# OrientLuna/MiniMini-H3-Regen2K

## Resumen

MiniMini-H3-Regen2K es un checkpoint de refinamiento latente en etapa 2 (Stage-2) para vídeo a 1080p/2K, desarrollado por el usuario OrientLuna y construido fusionando `Efficient-Large-Model/Open-H3-Regenerate-2K` dentro de **MiniMax-H3**. No es un modelo de lenguaje ni de generación de texto: es un módulo de superresolución y refinamiento de vídeo orientado a preservar texto CJK (chino, japonés) y latino en rótulos y cartelería mientras aumenta la nitidez de la microtextura.

La relevancia técnica está en que resuelve el problema típico de las etapas de upscaling de vídeo: el emborronamiento de detalle fino y la destrucción de texto en escenas con señalización. Para ello publica dos variantes cuantizadas: una *full-width* W4A8 de 11,68 GiB compatible con ComfyUI estándar y una *compact* podada con SVDQuant de 8,75 GiB que exige el motor OrbitX2V. Se integra en un pipeline de dos etapas (`Stage-1 FL2VA → LatentUpscaler → Stage-2 Regen2K → Fast 24L VAE`) verificado en una RTX 3080 de 20 GB.

El repositorio ocupa 31,4 GB e incluye los pesos, perfiles de *schedules* sigma (`regen_profiles.json`) y un *workflow* de ComfyUI para 1080p. La licencia es la MiniMax-H3 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (módulo de refinamiento latente de difusión sobre MiniMax-H3; conv 3D en el upscaler companion) |
| Parametros totales | No disponible (se publica el tamaño en disco de los pesos, no el recuento de parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | W4A8 (`asym_w4a8_int8` ConvRot) en la variante full-width; W3A8/W4A8 mixta con SVDQuant en la variante compacta podada |
| Idiomas soportados | No disponible como idioma de entrada; preserva texto CJK (chino/japonés) y latino en vídeo |
| Licencia | minimax-h3-community-license-agreement (`other`) |
| Formato de pesos | safetensors (dos checkpoints: 11,68 GiB y 8,75 GiB) |

## Arquitectura y entrenamiento

El modelo es un *checkpoint* de refinamiento latente de etapa 2 para vídeo 1080p/2K, obtenido fusionando `Efficient-Large-Model/Open-H3-Regenerate-2K` dentro de MiniMax-H3. La variante *flagship* mantiene el ancho completo `14336` con cuantización `asym_w4a8_int8` ConvRot; la variante compacta aplica poda a `[8960, 14336]` con cuantización mixta W3A8/W4A8 y SVDQuant. La variante podada se reentrenó con supervisión de gradiente espacial y laplaciano para reducir el emborronamiento observado en la v1.0 a 1080p.

El pipeline completo encadena una etapa 1 FL2VA (first-last-frame to video), un `LatentUpscaler` 3D conv bf16, la etapa 2 Regen2K y un VAE rápido no causal de 24 capas. Los *schedules* sigma (`balanced` `[0.50, 0.30, 0.12, 0.0]`, `text_preserve` `[0.30, 0.18, 0.08, 0.0]`, `creative`) controlan el equilibrio entre nitidez y preservación de texto. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Superresolución y refinamiento de vídeo de 1080p a 2K sobre latentes, con aproximadamente el doble de nitidez en microtextura en la variante full-width frente a la v1.0.
- Preservación de texto CJK (hanzi, kana) y latino en rótulos, carteles y señalización mediante los *schedules* `balanced` y `text_preserve`.
- Integración en pipelines vídeo-a-vídeo de dos etapas con upscaler latente 3D conv.
- Compatibilidad con LoRA de la comunidad (100 % en la variante full-width).
- Funcionamiento en ComfyUI estándar (`Load Diffusion Model` + `comfy-kitchen`) en la variante full-width, y mediante el motor OrbitX2V (`>= 0.5.1`, `>= 0.5.5` recomendado) en ambas.
- Ejecución con presupuesto de VRAM configurable (`--vram-budget-gb`, `--keep-gpu-blocks auto`, `--reserve-vram`).
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades de audio propias (el audio lo aporta el VAE companion `minimax_h3_audio_vae_fp32.safetensors`).

## Casos de uso

- **Postproducción de vídeo generado a 1080p/2K**: aplicar la etapa 2 sobre la salida de un modelo de generación vídeo para recuperar detalle fino en texturas (piel, tejidos, superficies metálicas) antes de la entrega final.
- **Recuperación de rótulos y cartelería en escenas urbanas**: usar el *schedule* `text_preserve` en planos con letreros en chino, japonés o inglés (por ejemplo `居酒屋`, `ラーメン`, `RAMEN`) para evitar que el upscaling destruya el texto.
- **Refinamiento de animación cel-shading**: la comparativa publicada de 56 fotogramas muestra que la variante podada (`12,92 GiB / 1,060×`) y la full-width (`14,49 GiB / 1,056×`) mantienen `SSIM 0.9985` frente a la entrada, útil en pipelines de anime donde el ruido de upscaling es crítico.
- **Flujos de trabajo en ComfyUI para artistas técnicos**: arrastrar `workflow_comfyui_1080p_balanced.json` y ejecutar el refinamiento con `--reserve-vram 3.5` en GPUs de 16 GB, sin necesidad de motores externos en la variante full-width.
- **Pipelines automatizados de vídeo-a-vídeo por CLI**: usar `orbit-x2v dense` con el preset `minimini_h3_regen2k_svdq_16g.json` para procesar lotes de clips con un presupuesto de VRAM fijo de 20 GB.
- **Restauración de material de archivo con texto**: aplicar el refinamiento sobre grabaciones de baja resolución con señalización para mejorar legibilidad manteniendo la coherencia temporal del vídeo.
- **Investigación en cuantización de modelos de difusión**: las dos variantes (W4A8 full-width y W3A8/W4A8 podada con SVDQuant) sirven como referencia reproducible para estudiar el impacto de la cuantización en calidad perceptual de vídeo.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| SSIM (cel-shading, 56f) | 0,9985 | Variante podada `12,92 GiB / 1,060×` y full-width `14,49 GiB / 1,056×` frente a la entrada |
| Nitidez de microtextura | ~2× | Variante full-width v1.1 frente a v1.0 a 1080p |
| VRAM pico (2 etapas, RTX 3080 20GB) | 19,355 GiB | `1920×1080 × 124f`, 943,66 s |
| VRAM pico (refinamiento compacto) | 14,42 GiB | Variante podada SVDQuant |

No se han publicado resultados de benchmarks estándar (PSNR, LPIPS, FVD) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 14,42 GiB pico en refinamiento con la variante compacta; 19,355 GiB pico en el pipeline completo de dos etapas a `1920×1080 × 124f`.
- **GPU recomendadas**: RTX 3080 20 GB verificada para el pipeline completo; en GPUs de 16 GB se recomienda `--reserve-vram 3.5`. No se especifican requisitos para A100, H100 ni RTX 4090.
- **Cabe en consumer GPU**: sí, en RTX 3080 20 GB y en GPUs de 16 GB con la variante compacta y reserva de VRAM.
- **Opciones de despliegue**: ComfyUI estándar (solo variante full-width, con `comfy-kitchen >= 0.2.42`), `ComfyUI-OrbitX2V` y CLI `OrbitX2V >= 0.5.1` (`>= 0.5.5` recomendado). Requiere GPU NVIDIA con CUDA.
- **Latencia y throughput**: 943,66 s para `1920×1080 × 124f` en RTX 3080 20 GB con el pipeline de dos etapas.
- **Almacenamiento**: repositorio de 31,4 GB; checkpoints individuales de 11,68 GiB y 8,75 GiB.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Regen2K v1.1 | Refinamiento latente 1080p/2K | No disponible | No disponible | MiniMax-H3 Community | Hugging Face y ModelScope |
| Efficient-Large-Model/Open-H3-Regenerate-2K | Base de refinamiento 2K | No disponible | No disponible | No disponible | Hugging Face |
| MiniMaxAI/MiniMax-H3 | Modelo base de vídeo | No disponible | No disponible | MiniMax-H3 Community | Hugging Face y Comfy-Org |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a rol, licencia y disponibilidad.

## Limitaciones y advertencias

- La variante compacta SVDQuant no funciona con `Load Diffusion Model` de ComfyUI estándar: exige `OrbitX2V >= 0.5.1` con `auto_rebind=True`.
- Requiere `comfy-kitchen >= 0.2.42` y, para la corrección de carga de pesos en Windows y el prefetch SVDQuant de ComfyUI 0.48/0.49, `OrbitX2V >= 0.5.5` con reinicio completo de ComfyUI.
- La licencia MiniMax-H3 Community License Agreement impone restricciones que deben revisarse antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Es un módulo de refinamiento, no un generador autónomo: necesita los modelos companion (`qwen3vl_32b_minimax_h3_nvfp4_awq`, VAE de vídeo y audio, upscaler latente 3D conv y VAE rápido de 24 capas) para funcionar.
- La preservación de texto depende del *schedule* seleccionado; con `creative` puede degradarse la legibilidad de rótulos.
- No se han publicado datos sobre sesgos, idiomas de prompt soportados ni evaluación cualitativa fuera de los clips de demostración.
- El repositorio tiene 0 likes y 1043 descargas en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Regen2K
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Open-H3-Regenerate-2K: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelos companion (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
