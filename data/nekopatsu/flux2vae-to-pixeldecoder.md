# NekoPatsu/Flux2VAE-to-PixelDecoder

## Resumen

Flux2VAE-to-PixelDecoder es un conjunto de decodificadores de píxeles ligeros creados por NekoPatsu para modelos que comparten el espacio latente del VAE de FLUX.2 (128 canales, equivalente a 32 canales con empaquetado 2x2). Sustituye al VAE oficial `flux2-vae.safetensors` (336 MiB) durante la fase de decodificación en `txt2img`, reduciendo la VRAM pico hasta un 80,8 % y eliminando los problemas de OOM en resoluciones 2048x2048.

El repositorio incluye dos pesos en formato safetensors FP16: `flux2_fullpid.safetensors` (94,66 MiB, decodificador sin pérdida derivado del decoder nativo de Flux2, sin encoder) y `flux2_litepid.safetensors` (48,36 MiB, decodificador destilado con arquitectura `RMS96-R3` de streaming por franjas sin costuras). Ambos son compatibles con FLUX.2 (Klein 4B / 9B), MOSS-Image (Base / SFT / Turbo) y Mugen, y se distribuyen junto con extensiones listas para usar en Stable Diffusion WebUI Forge - Neo y ComfyUI.

El interés de este lanzamiento radica en hacer viable la inferencia a 4 MP en GPUs de consumo (RTX 4070 de 12 GB) con calidad verificada mediante PSNR frente al VAE oficial en FP32: 66,04 dB para el decodificador sin pérdida y 32,93 dB para el destilado, sin artefactos de tileado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional (encoder+decoder GroupNorm32 para el VAE oficial; `RMS96-R3` destilado con streaming por franjas para `flux2_litepid`; decoder-only para `flux2_fullpid`) |
| Parámetros totales | no disponible (el encoder descartado del VAE oficial era de 34,4M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de decodificación de latentes a píxeles) |
| Tipos de cuantización | FP16 (los pesos publicados); soporte FP16 primero con fallback a BF16/FP32 y offload a CPU en ComfyUI |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | MIT para `flux2_litepid.safetensors` y las extensiones; `flux2_fullpid.safetensors` sujeta a la licencia upstream del VAE de FLUX.2 |
| Formato de pesos | safetensors (PyTorch); paquetes .zip para extensiones de Forge-Neo y ComfyUI |

## Arquitectura y entrenamiento

El modelo base sobre el que se construye esta pieza es el VAE de FLUX.2, un autoencoder de 128 canales en su espacio latente (32 canales empaquetados 2x2) con GroupNorm32 en encoder y decoder y pesos en FP32/BF16, con un tamaño de 336 MiB. `flux2_fullpid.safetensors` es un reempaquetado en FP16 del decoder nativo únicamente, eliminando el encoder de 34,4M que no se usa en `txt2img`; según la model card es matemáticamente lossless en FP16 (66,04 dB frente a la referencia FP32).

`flux2_litepid.safetensors` es un decodificador destilado de 48,36 MiB con arquitectura `RMS96-R3`. Introduce una innovación clave: sustituye la normalización global `GroupNorm32` por `RMSNorm2d` por píxel, lo que permite streaming exacto por franjas (halo exacto, presupuesto de 24M por franja) con cero artefactos de tileado incluso a 4 MP (2048x2048). La model card indica una alineación on-policy con latentes reales del DiT `z_dit` de MOSS-Image (+0,41 dB en la validación general, +0,63 dB en Turbo de 8 pasos). No se detalla la composición del dataset de destilación ni el número de tokens o imágenes de entrenamiento.

## Capacidades

- Decodificación de latentes del espacio VAE de FLUX.2 (128 canales / 32 canales 2x2) a imágenes a píxel.
- Sustitución directa del VAE oficial en `txt2img` en FLUX.2 (Klein 4B / 9B), MOSS-Image (Base / SFT / Turbo) y Mugen (32ch).
- Streaming por franjas sin costuras con `flux2_litepid` (RMSNorm2d por píxel), lo que evita artefactos de tileado en resoluciones altas.
- Ejecución en FP16 estricto con offload a CPU y fallback automático a BF16/FP32.
- Integración nativa vía extensión de Stable Diffusion WebUI Forge - Neo (selección directa en el desplegable VAE / Text Encoder).
- Integración en ComfyUI mediante nodos personalizados puros en PyTorch (`Load Flux2 Pixel Decoder` → `Flux2 Pixel Decoder Decode`), sin dependencias adicionales.
- Coexistencia con `flux2-vae.safetensors` cuando se usa junto a él: `txt2img` decodifica con `Flux2PiD` y `img2img`, Hires Fix y Reference encoding siguen usando el VAE oficial.
- Convive con `sd-forge-anima-pixel-decoder` y otros loaders.

## Casos de uso

- Generación de imagen a 1024x1024 en GPUs de 12 GB: con `flux2_litepid` la VRAM pico es de 458,4 MB frente a los 2.382 MB del VAE oficial, lo que libera VRAM para el DiT y el text encoder en modelos como FLUX.2 Klein.
- Generación a 2048x2048 en una RTX 4070 12 GB: `flux2_litepid` mantiene el pico en 1.652,6 MB (809,5 ms), mientras el VAE oficial requiere aproximadamente 9,5 GB y sufre riesgo de OOM.
- Flujos `txt2img` en Forge-Neo con VAE seleccionado en solitario: se evita cargar el VAE oficial de 336 MiB (0 MB de VRAM del VAE oficial) y se usa `Flux2PiD` para decodificar.
- Flujos mixtos `txt2img` + `img2img` + Hires Fix en Forge-Neo: seleccionar `Flux2PiD` junto al VAE oficial permite que `txt2img` utilice el decodificador ligero y el resto de etapas el VAE completo, con un único selector.
- Pipeline de ComfyUI para MOSS-Image: sustituir el nodo `VAE Decode` por los nodos `Flux2 Pixel Decoder` para reducir VRAM sin depender de paquetes externos y con offload a CPU automático cuando el sistema lo necesite.
- Evaluación reproducible de calidad de decodificación: comparar 1:1 contra las referencias FP32 oficiales publicadas en la model card (auditoría de MOSS `z_dit` y de 6 dominios generales) antes de desplegar el decodificador en un pipeline propio.
- Mezcla de modelos con latente compartido: usar el mismo decodificador con Mugen (32 canales) o con latentes de FLUX.2 sin reentrenar nada, gracias a que el espacio latente está estandarizado.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 4070 12 GB con PyTorch FP16:

| Modelo | Arquitectura | Tamaño | Latencia 1024x1024 | VRAM pico 1024x1024 | VRAM pico 2048x2048 | Calidad (FP16 estricto vs GT FP32) |
|---|---|---:|---:|---:|---:|---|
| `flux2-vae.safetensors` (oficial) | GroupNorm32 Enc+Dec (FP32/BF16) | 336,0 MiB | ~245 ms | 2.382 MB | ~9,5 GB (riesgo de OOM) | Referencia (BF16: ~58,2 dB) |
| `flux2_fullpid.safetensors` | Decoder-only FP16 sin pérdida (sin encoder) | 94,66 MiB | 268,8 ms | 1.401,5 MB (-41,2 %) | — | 66,04 dB (lossless FP16) |
| `flux2_litepid.safetensors` | `RMS96-R3` 2D puro, streaming sin costuras | 48,36 MiB | 143-154 ms (832x1216: 128-146 ms) | 458,4 MB (-80,8 %) | 1.652,6 MB (809,5 ms) | 32,93 dB (84 imágenes generales) / 31,80 dB (16 imágenes reales MOSS `z_dit`, `seam_err = 0.000000`) |

PSNR por dominio de `flux2_litepid` en FP16 estricto:

| Dominio | PSNR |
|---|---:|
| Anime | 38,28 dB |
| Texto | 34,54 dB |
| MOSS real | 34,32 dB |
| Foto | 32,42 dB |
| Red de pesca (fishnet) | 30,24 dB |
| Tejidos (fabrics) | 29,48 dB |
| Global (84 imágenes de validación bloqueada) | 32,93 dB |
| MOSS DiT `z_dit` no visto (16 imágenes, SFT-32 + Base-Turbo-8) | 31,80 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un componente de decodificación de imagen, no de un modelo de lenguaje.

## Requisitos de hardware

- `flux2_litepid`: 458,4 MB de VRAM pico a 1024x1024; 1.652,6 MB a 2048x2048 (medido en RTX 4070 12 GB, PyTorch FP16).
- `flux2_fullpid`: 1.401,5 MB de VRAM pico a 1024x1024 (-41,2 % respecto al VAE oficial).
- VAE oficial de FLUX.2: 2.382 MB a 1024x1024 y ~9,5 GB a 2048x2048, con riesgo de OOM en GPUs de 12 GB.
- Cualquier GPU consumer con al menos ~2 GB de VRAM libre para el decodificador destilado es suficiente para 1024x1024 (probado en RTX 4070 de 12 GB; no se han publicado pruebas en GPUs de 8 GB).
- Latencia: 143-154 ms a 1024x1024 y 128-146 ms a 832x1216 con `flux2_litepid`; 268,8 ms a 1024x1024 con `flux2_fullpid`; ~245 ms con el VAE oficial.
- Despliegue: extensión para Stable Diffusion WebUI Forge - Neo (`sd-forge-flux2-pixel-decoder.zip`), nodos personalizados para ComfyUI (`comfyui-flux2-pixel-decoder.zip`), y carga directa en PyTorch con `safetensors`.
- Funciones de robustez en ComfyUI: FP16 primero con fallback a BF16/FP32 y offload a CPU automático.
- No se han publicado medidas de throughput por segundo ni datos para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un decodificador de VAE).

## Comparativa con modelos similares

| Componente | Tamaño | Licencia | Integración | Uso previsto | Notas |
|---|---:|---|---|---|---|
| `flux2-vae.safetensors` (oficial) | 336,0 MiB | Licencia upstream FLUX.2 | Nativa en FLUX.2 y compatibles | Decodificación de referencia (FP32/BF16) | Encoder + decoder completos; OOM a 2048x2048 en 12 GB |
| `flux2_fullpid.safetensors` | 94,66 MiB | Upstream FLUX.2 (reempaquetado) | Forge-Neo / ComfyUI / PyTorch | Decodificación sin pérdida en FP16 | Decoder-only, 66,04 dB |
| `flux2_litepid.safetensors` | 48,36 MiB | MIT | Forge-Neo / ComfyUI / PyTorch | Decodificación destilada de bajo coste | 32,93 dB, -80,8 % VRAM, streaming sin costuras |

No se dispone de información sobre otros decodificadores alternativos de latente FLUX.2 con los que comparar (datos no disponibles en la información proporcionada).

## Limitaciones y advertencias

- `flux2_litepid` es un decodificador destilado: con 32,93 dB degrada la calidad respecto al VAE oficial (~58,2 dB en BF16) y respecto a `flux2_fullpid` (66,04 dB). Los dominios con texturas finas como redes de pesca (30,24 dB) y tejidos (29,48 dB) presentan las mayores pérdidas.
- `flux2_fullpid` es un reempaquetado del decoder upstream y no queda cubierto por la licencia MIT; hereda las condiciones de la licencia del VAE de FLUX.2.
- Es un decodificador sin encoder: no sirve para `img2img`, Hires Fix ni Reference encoding; en Forge-Neo conviene seleccionarlo junto al VAE oficial si se usan esas etapas.
- Solo está validado en el espacio latente de FLUX.2 / MOSS-Image / Mugen; no funciona con latentes de otros modelos (por ejemplo, SDXL o flux1) ni con otros empaquetados.
- Los pesos publicados están en FP16; se admite fallback a BF16/FP32, pero el rendimiento y la calidad en precisión reducida más allá de FP16 no se documenta.
- No se ha publicado información sobre licencia en modelos derivados, sesgos, riesgos de contenido ni intervalo de resoluciones fuera de las probadas (1024x1024, 832x1216 y 2048x2048).
- Los datos de rendimiento se han medido en una única RTX 4070 12 GB; no hay información sobre rendimiento en AMD, Apple Silicon ni GPUs de datacenter.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe validación comunitaria independiente.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/NekoPatsu/Flux2VAE-to-PixelDecoder
- README en chino: ./README_zh.md (referenciado desde la model card)
- Auditoría visual 1:1 de MOSS real (`z_dit`, SFT-32 y Turbo-8): ./assets/flux2_litepid_zdit_audit.jpg
- Auditoría visual general de 6 dominios: ./assets/flux2_litepid_final_audit.jpg
