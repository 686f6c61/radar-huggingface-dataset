# zulense/Compute-Efficient_High-Resolution_Post-Training_of_a_4-Channel_Video_VAE

## Resumen

z1-v2-LeanVAE es un checkpoint de post-entrenamiento en alta resolución de LeanVAE, un autoencoder variacional (VAE) de vídeo compacto de 39,8 millones de parámetros y 4 canales latentes. Lo desarrolla Manish Kumar (zulense) y se publica bajo licencia Apache 2.0. El modelo parte del checkpoint base `LeanVAE-dim4` y se adapta a resolución 512 × 512 sobre clips de 17 fotogramas usando el dataset OpenVid-1M, con un presupuesto de entrenamiento de aproximadamente 48 horas de GPU A100.

El problema que resuelve es la compresión eficiente de vídeo a un espacio latente de baja dimensionalidad (4 canales) manteniendo fidelidad de píxel, similitud estructural, nitidez perceptual y coherencia temporal. Es relevante para pipelines de generación de vídeo con modelos de difusión (DiT), donde el VAE determina la calidad de la reconstrucción y el coste computacional del espacio latente. Frente al checkpoint base, mejora simultáneamente PSNR, SSIM, LPIPS y parpadeo temporal sin sacrificar velocidad de inferencia.

La arquitectura LeanVAE combina parcheado espacio-temporal basado en wavelets con un cuello de botella latente ISTA (Iterative Shrinkage-Thresholding Algorithm). El modelo mantiene una velocidad de inferencia de 48,1 ms por clip de 17 fotogramas a 512 × 512 (unos 353 fps) y un pico de VRAM de 1,13 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeanVAE (VAE de vídeo con parcheado wavelet e ISTA) |
| Parametros totales | 39,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (VAE de vídeo); clips de 17 fotogramas, T ≡ 1 (mod 4) |
| Tipos de cuantizacion | no disponible (pesos en bf16 para inferencia) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.ckpt`, Lightning o state_dict) |

## Arquitectura y entrenamiento

LeanVAE emplea un `Patcher` (`self.dwt`) y un `UnPatcher` (`self.idwt`) que realizan descomposición wavelet discreta y reconstrucción inversa. Los backbones `Encoder_Arch` y `Decoder_Arch` procesan sub-bandas de baja frecuencia (`l_dim=128`) y alta frecuencia (`h_dim=384`) mediante `sep_num_layer=2` capas de separación y `fusion_num_layer=4` capas de fusión. El cuello de botella latente ISTA proyecta características de `embedding_dim=512` a `latent_dim=4` (`ista_iter_num=2`, `ista_layer_num=2`), junto con una capa lineal `std_layer` para la posterior `DiagonalGaussianDistribution`. La relación de compresión es 4 × 8 × 8 (T × H × W), mapeando `(B, 3, T, H, W)` a `(B, 4, (T-1)/4 + 1, H/8, W/8)`; para clips de 512 × 512 × 17 produce latentes de `(B, 4, 5, 64, 64)`.

El post-entrenamiento se realizó sobre OpenVid-1M a 512 × 512 × 17, durante 2 épocas (27.300 pasos), con 8 GPU A100-SXM4 en precisión `bf16-mixed` y un presupuesto de unas 48 horas de GPU. La normalización de entrada es `[-0.5, 0.5]` (rango `m05`). Las estadísticas latentes de la época 2 son μ global = 0,0780 y σ global = 1,2862, con un factor de escala recomendado para DiT de 1/σ = 0,7775. Las medias por canal son [0,4344, -0,0128, -0,0674, -0,0423] y las desviaciones [1,2511, 1,3165, 1,2395, 1,2696]. La model card no detalla el uso de RLHF/DPO, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Reconstrucción y compresión de vídeo a espacio latente de 4 canales con relación 4 × 8 × 8.
- Codificación y decodificación de clips de 17 fotogramas a 512 × 512.
- Inferencia determinista mediante la ruta `z_mean` para alineación exacta de 17 fotogramas (o 1 + 4k).
- Soporte de inferencia por chunks (`chunksize_enc=5`, `chunksize_dec=5`) para streaming.
- Modo de inferencia por tiles desactivado por defecto (`use_tile_inference=False`).
- No soporta tool calling, agentes ni capacidades multilingües (es un componente de visión, no un modelo de lenguaje).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Compresión latente en pipelines de generación de vídeo con DiT: el VAE transforma vídeo 512 × 512 × 17 en latentes de `(B, 4, 5, 64, 64)`, reduciendo drásticamente el coste computacional del modelo de difusión aguas abajo.
- Reconstrucción de vídeo en producción: con 48,1 ms por clip y 1,13 GB de VRAM en bf16, permite decodificar lotes grandes en una sola GPU para servir vídeo generado.
- Evaluación de modelos de difusión de vídeo: el factor de escala 1/σ = 0,7775 y las estadísticas por canal permiten normalizar correctamente los latentes al entrenar o evaluar DiT.
- Investigación en compresión de vídeo: la combinación de wavelet e ISTA ofrece una base reproducible para estudiar compromisos entre fidelidad espacial y coherencia temporal.
- Prototipado en hardware limitado: al ocupar 1,13 GB de VRAM en bf16, cabe en GPU de consumo para pruebas de codificación y decodificación.
- Streaming de vídeo por chunks: los parámetros `chunksize_enc` y `chunksize_dec` permiten procesar secuencias largas en fragmentos sin cargar el clip completo en memoria.
- Post-entrenamiento de bajo presupuesto: el propio proceso (48 horas A100) sirve de referencia para adaptar VAEs compactos a resoluciones superiores con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Base (LeanVAE-dim4) | z1-v2-LeanVAE | Variacion |
|---|---|---|---|
| PSNR | 25,35 dB | 26,14 dB | +0,79 dB |
| SSIM | 0,7503 | 0,7690 | +0,0187 |
| LPIPS (VGG-16) | 0,1753 | 0,1549 | -11,6 % |
| Parpadeo temporal (tL1) | 0,0221 | 0,0186 | -15,8 % |
| Velocidad de inferencia | no disponible | 48,1 ms por clip de 17 fotogramas (~353 fps) | no disponible |
| Pico de VRAM (bf16) | no disponible | 1,13 GB | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,13 GB de pico en bf16 para clips de 512 × 512 × 17.
- GPU recomendadas: A100-SXM4 para entrenamiento (8 unidades, `bf16-mixed`); para inferencia basta una GPU con al menos 2 GB de VRAM.
- Cabe en GPU de consumo: sí, cualquier GPU moderna con 2 GB o más (por ejemplo, RTX 3060 o superiores).
- Opciones de despliegue: PyTorch nativo con el código `models.autoencoder.LeanVAE`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 48,1 ms por clip de 17 fotogramas a 512 × 512, equivalente a unos 353 fps en la configuración medida.
- Presupuesto de entrenamiento: 2 épocas (27.300 pasos) sobre OpenVid-1M, unas 48 horas de GPU A100.

## Comparativa con modelos similares

| Modelo | Parametros | Canales latentes | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z1-v2-LeanVAE | 39,8 M | 4 | 512 × 512 × 17 | Apache 2.0 | Hugging Face |
| LeanVAE-dim4 (base) | 39,8 M | 4 | no disponible | no disponible | checkpoint previo del mismo autor |
| Otros VAEs de vídeo (p. ej. de difusión) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar con otros VAEs de vídeo de referencia (por ejemplo, los usados en pipelines de difusión abiertos), ya que no se aportan sus especificaciones ni resultados en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- `ae.inference(x)` con `use_tile_inference=False` sobre un clip de 17 fotogramas descarta un paso latente temporal (4 fotogramas, devolviendo 13); para alineación exacta hay que usar la ruta determinista `z_mean`.
- La longitud temporal debe cumplir T ≡ 1 (mod 4); otros tamaños requieren adaptación.
- La normalización de entrada debe ser `[-0.5, 0.5]`; un rango distinto degrada la reconstrucción.
- El checkpoint incluye claves de `perceptual_model.` y `gan_loss.` que deben filtrarse al cargar el state_dict, y renombrado de `.dconv_layer.` a `.deconv_layer.` en el cuello de botella latente.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de la reconstrucción de vídeo.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (OpenVid-1M).
- El modelo se publicó en diciembre de 2026 y no registra descargas ni likes, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zulense/Compute-Efficient_High-Resolution_Post-Training_of_a_4-Channel_Video_VAE
- Repositorio del autor: https://huggingface.co/zulense/z1-v2-LeanVAE
- Web del autor: https://zulense.com
- Contacto: manish@lab.zulense.com
- Dataset: OpenVid-1M (referenciado en la model card, sin enlace directo disponible)
