# NekoPatsu/QwenVAE-to-PixelDecoder

## Resumen

Qwen2D PiD (v5.0) es una familia de decodificadores de píxel neuronales 2D desarrollada por el usuario NekoPatsu, diseñada para sustituir al VAE 3D estándar de Wan2.1 / Qwen-Image en pipelines de generación de imagen. El modelo decodifica latentes de 16 canales directamente a píxeles sin necesitar el VAE pesado de 242 MB, reduciendo el uso de VRAM en decodificación de unos 2,85 GB a entre 270 MB y 751 MB según la variante.

La suite incluye siete variantes con tamaños de entre 24,83 MiB y 61,49 MiB, disponibles en escalas 1× y 2× (decodificación directa a 2K). Es compatible con Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image y Wan2.1, siempre que compartan el espacio latente de 16 canales. Se distribuye con plugins para SD WebUI Forge-Neo y ComfyUI, y está pensada para entornos donde el coste de decodificación del VAE supone un cuello de botella en VRAM o latencia.

Su relevancia actual radica en que elimina la dependencia del VAE 3D en flujos de trabajo de difusión, permitiendo decodificación 2× nativa a 2K en GPUs de consumo (mediciones sobre RTX 4070) y acelerando el `txt2img` extremo a extremo en Forge-Neo de 17,2 s a 13,3-14,6 s.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de píxel neuronal 2D puro (`arch: qwen2d_pid`), con streaming por franjas horizontales con halo exacto y refiner de píxel en las variantes 2× |
| Parámetros totales | No disponible (tamaños de fichero entre 24,83 MiB y 61,49 MiB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de decodificación de imagen, no de texto) |
| Tipos de cuantización | FP16 nativo en PyTorch; fallback automático a BF16/FP32 en salidas no finitas o con `--vae-in-fp32`; pesos en safetensors |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería declarada: tensorrt) |

## Arquitectura y entrenamiento

Qwen2D PiD es un decodificador 2D puro que opera sobre el espacio latente de 16 canales compartido por Wan2.1, Qwen-Image, Anima y Krea-2, sin requerir acceso a características del DiT (zero DiT feature tap). La decodificación usa streaming por franjas horizontales `1/2 → 1/1` con halo exacto y caché L2 (`0,000000` de error de costura), junto con `F.rms_norm` en CUDA. Las variantes 2× incorporan un refiner de píxel de 32 canales con arquitectura `v5_hybrid2k` (escalas múltiples 1/4 + 1/2 + 1/1) o `Lite-v4-Mini` (`v4_bwopt`, `half=96×3, full=64×2`).

El entrenamiento se basa en destilación de profesores FP32 de superresolución: `1x-SuperScale_RPLKSR_S` para las variantes sharp, `2x-AnimeSharpV4_RCAN` para la rama anime 2×, y combinaciones `4xNomosWebPhoto + 4xPurePhoto RealPLKSR` (70/30 con SSAA) para la rama fotorrealista 2×. Las variantes Lite usan destilación por canales exactos a cuatro escalas con datos `+500N` estrictamente no vistos. En la rama real2x la mezcla de datos es 80% real/3D y 20% 2D/tejidos, con proporción 3:2 entre 1K y 2K. No se menciona RLHF ni DPO, al no ser un modelo generativo de texto.

## Capacidades

- Decodificación de latentes de 16 canales a imagen RGB en un único paso, sin VAE 3D.
- Decodificación directa a resolución 2K (1664×2432 o 2048×2048) en las variantes 2×, sin upscaler externo.
- Refinado 1× de nitidez en las variantes `sharp` (parámetro `sharp_refine=2`).
- Compatibilidad con cualquier sampler, número de pasos, CFG o LoRA, siempre que el espacio latente sea el de 16 canales de Wan2.1 / Qwen-Image.
- Integración nativa con SD WebUI Forge-Neo (selector en `VAE / Text Encoder`, bypass de WanVAE) y nodos personalizados de ComfyUI (flujo `KSampler → Qwen2D PiD / Anima Pixel Decode → SaveImage`).
- Funcionamiento en FP16 nativo con fallback automático a BF16/FP32 en GPUs GTX 16xx o ante salidas no finitas.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento simbólico.

## Casos de uso

- Sustitución del VAE en inferencia de Qwen-Image o Anima: el decodificador consume los latentes de 16 canales directamente y evita cargar el VAE 3D de 242 MB, reduciendo el pico de VRAM en decodificación de 2,85 GB a 270-751 MB.
- Generación txt2img a 2K en una sola pasada: con `qwen2d_fullpid_anime2x` o `qwen2d_fullpid_real2x` se obtiene una imagen de 1664×2432 o 2048×2048 directamente desde el sampler, sin upscaler posterior, lo que simplifica el pipeline y evita artefactos de reescalado.
- Flujos de trabajo en ComfyUI para ilustración anime: usando el nodo `Anima Pixel Decode (Beta)` tras `KSampler` en modelos Anima, Anima Turbo o Krea-2, con la variante `anime2x` para 2K o `litepid_sharp` para 1× con nitidez reforzada.
- Inferencia en GPUs de gama media: con `qwen2d_litepid` (24,83 MiB, 67-71 ms a 1K y 270 MB de pico) se puede decodificar en tarjetas con 6-8 GB de VRAM junto con el DiT, algo inviable con el VAE 3D estándar.
- Prototipado y evaluación rápida de LoRAs y samplers: la compatibilidad con cualquier sampler y LoRA sin “feature tap” permite cambiar ajustes del DiT sin tocar el decodificador, acelerando la iteración experimental.
- Servicios de generación de imagen por lotes: la decodificación 2× en 104-110 ms (Lite) o 243-255 ms (Full) con bajo uso de VRAM permite aumentar el rendimiento por GPU en granjas de inferencia donde la decodificación era el cuello de botella.
- Integración en pipelines de CI/CD de arte: usando la extensión de Forge-Neo con el decodificador seleccionado en la UI, se puede automatizar la generación de assets a 2K de forma reproducible por semilla.

## Benchmarks y rendimiento

| Variante | Escala | Tamaño | Tiempo 832×1216 / 1024 | Pico VRAM | PSNR / calidad reportada |
|---|---|---|---|---|---|
| `qwen2d_fullpid` | 1× | 48,29 MiB | 119,6 / 125,5 ms | 291 MB | 70-78 dB FP16 vs FP32; 52,89 dB PNG 8 bits vs WanVAE |
| `qwen2d_fullpid_sharp` | 1× | 48,92 MiB | 150,6 / 157,6 ms | 295 MB | 46,551 dB (+0,61 dB vs v3.0) |
| `qwen2d_fullpid_anime2x` | 2× | 61,49 MiB | 242,5 / 254,7 ms | 728 MB | 42,915 dB (+0,684 dB vs v3.0, 23% más rápido) |
| `qwen2d_fullpid_real2x` | 2× | 61,49 MiB | 242,7 / 255,0 ms | 728 MB | 41,352 dB (+1,091 dB vs v3.0) |
| `qwen2d_litepid` | 1× | 24,83 MiB | 67,4 / 71,1 ms | 270 MB | Anime 40,80 dB / Skin Pores 51,15 dB; costura 0,000000 |
| `qwen2d_litepid_sharp` | 1× | 25,47 MiB | 96,5 / 101,0 ms | 270 MB | No disponible (destilado de Full Base → RPLKSR_S) |
| `qwen2d_litepid_2x` | 2× | 25,77 MiB | 104,2 / 109,5 ms | 623 MB | +4,89 dB sobre bicúbica |

Tiempos extremo a extremo en Forge-Neo (`anima_baseV10`, 20 pasos, 832×1216): 13,3-14,6 s para las siete variantes frente a 17,2 s del WanVAE estándar a 1×. Todas las mediciones son en RTX 4070 con PyTorch FP16 y con 0 NaN.

## Requisitos de hardware

- Pico de VRAM en decodificación: 270-295 MB en variantes 1× a 832×1216/1024; 623-643 MB en Lite 2K; 728-751 MB en Full 2K.
- GPU recomendadas: RTX 4070 es la referencia de mediciones del autor; RTX 4090, A100 o H100 no están medidas pero el margen de VRAM y tiempo las hace sobradamente suficientes.
- Compatible con GPUs de consumo: cabe en tarjetas con 6 GB o más junto con el DiT (las variantes Lite están pensadas para ese escenario). En GTX 16xx sin soporte FP16 rápido existe fallback automático a BF16/FP32.
- Despliegue: SD WebUI Forge-Neo mediante `sd-forge-qwen-pixel-decoder.zip`; ComfyUI mediante `ComfyUI-Anima-NoVAE-PixelDecoder-Beta.zip`; también usable como módulo PyTorch independiente con `F.rms_norm` en CUDA.
- Latencia y throughput: decodificación 1K en 67-157 ms según variante; 2K en 104-255 ms. El cuello de botella real del pipeline es el muestreo del DiT, no la decodificación.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | VRAM decodificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2D PiD (v5.0) | Decodificador de píxel 2D, 7 variantes | 24,83-61,49 MiB | 270-751 MB | Apache 2.0 | Safetensors + plugins Forge-Neo/ComfyUI |
| Wan2.1 VAE (referencia) | VAE 3D | 242 MB | 2,85 GB | Según Wan | Nativo en ComfyUI/Forge |
| Qwen-Image VAE | VAE 3D | No disponible | No disponible | Según Qwen-Image | Nativo en los mismos ecosistemas |
| `1x-SuperScale_RPLKSR_S` (profesor) | Upscaler 2D separado | No disponible | No disponible | No disponible | Requiere paso adicional tras la decodificación |

No se dispone de datos comparativos de benchmarks frente a otros decodificadores 2D publicados, ya que la familia Qwen2D PiD es una propuesta específica del autor para el espacio latente de 16 canales de Wan2.1/Qwen-Image.

## Limitaciones y advertencias

- Solo es válido para modelos con espacio latente de 16 canales compatible con Wan2.1/Qwen-Image; no funciona con latentes de otros espacios (p. ej. VAEs de 4 canales de SDXL clásicos).
- Requiere actualizar el plugin (zip proporcionado) para cargar las variantes v5 `2×` (`v5_hybrid2k` y `Lite-v4-Mini`); los plugins antiguos no las soportan.
- La suite está orientada a imagen fija 2D; el decodificador no maneja vídeo ni atención temporal a pesar de que Wan2.1 sea un modelo de vídeo.
- El modelo no proporciona garantías de fidelidad semántica más allá de la reconstrucción de latentes; errores en latentes del DiT se amplifican al 2×, por lo que las variantes 2K requieren un muestreo correcto.
- Las capacidades de idioma, alucinación textual o sesgos de contenido no aplican directamente, pero los sesgos visuales heredados de los modelos base (Anima para anime, Qwen-Image para realista) sí pueden manifestarse.
- Uso comercial permitido por licencia Apache 2.0, siempre que se cumpla con las licencias de los modelos base (Anima y Qwen-Image) cuyo acuerdo de uso se hereda al consumir su espacio latente.
- Mediciones sobre RTX 4070; en GPUs con peor soporte FP16 puede activarse el fallback a BF16/FP32 y aumentar tiempos de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Plugins incluidos en el repositorio: `sd-forge-qwen-pixel-decoder.zip`, `ComfyUI-Anima-NoVAE-PixelDecoder-Beta.zip`
- README en chino: `./README_zh.md` dentro del repositorio
