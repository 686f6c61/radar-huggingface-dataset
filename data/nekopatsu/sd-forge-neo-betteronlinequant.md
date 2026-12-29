# NekoPatsu/sd-forge-neo-BetterOnlineQuant

## Resumen

sd-forge-neo-BetterOnlineQuant es una extensión de cuantización en tiempo real para SD WebUI Forge - Neo, desarrollada por el usuario NekoPatsu. No es un modelo generativo en sí, sino un conjunto de modos de cuantización al vuelo (on-the-fly) que comprimen checkpoints de difusión (Stable Diffusion, Flux, Anima, Moss Image, Krea 2) durante la carga en GPU, sin modificar el núcleo de Forge.

La extensión cubre todas las generaciones de GPU NVIDIA desde la GTX 16 hasta la RTX 50 Blackwell, ofreciendo formatos como DF11 sin pérdida (11 bits, PSNR infinito), MXFP8 con bloques de 32, FP8 escalado por tensor, INT8 con ConvRot-256, W6A8/W5A8/W4A8, NVFP4, W4A16/W8A16 con Triton y bitsandbytes NF4/FP4.

Su relevancia radica en la regla de techo ("solo cuantizar hacia abajo"): inspecciona el ancho de bits de origen de cada capa y solo comprime las capas estrictamente por encima del objetivo seleccionado, dejando intactas las capas ya cuantizadas, los text encoders y los VAE. Incluye además una casilla de protección de capas clave (floor ≥ W8A8/W8A16) y modos de LoRA seguros en precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extensión de cuantización para SD WebUI Forge - Neo (no es un modelo base) |
| Parametros totales | No aplica; comprime checkpoints de terceros (p. ej. 12B citado como ejemplo de tiempo de carga) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | df11-triton (11-bit BF16 sin pérdida), mxfp8 (bloque-32), fp8-scaled (por tensor E4M3), float8-e4m3fn, float8-e5m2, int8-convrot (ConvRot-256), w6a8/w5a8/w4a8/w3a8-convrot, w4a4, nvfp4, w4a16-triton, w8a16-triton, int4-convrot, bnb-nf4, bnb-fp4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | No aplica (herramienta); consume checkpoints BF16/FP16/FP8, `.comfy_quant`, GGUF y pesos cuantizados por BnB |

## Arquitectura y entrenamiento

La extensión realiza cuantización en tiempo real capa por capa durante la carga del checkpoint en GPU, aplicando la regla de techo: solo cuantiza capas cuyo ancho de bits supera el objetivo (`source_bits > target_bits`), en orden descendente de ancho de bits, aislar text encoders y VAE. Los formatos disponibles abarcan desde MXFP8 con escalado por bloques de 32 y FP8 E4M3 escalado por tensor (vía comfy-kitchen), hasta INT8/WxA8 con ConvRot-256, NVFP4 en Blackwell, y kernels Triton para W8A16/W4A16 sin TensorCores.

Destaca el modo `df11-triton`: compresión BF16 a 11 bits con cero cupy y cero NVCC, logrando reconstrucción bit-exacta (PSNR = ∞) a ≈10,98 bits por parámetro (-31,4 % de VRAM). Según el autor, comprime a ≈7,4 GB/s en RTX 4070 (≈3,2 s para un modelo de 12B) y descomprime con LUT en L1 a 147 GB/s (+11,9 % frente a GEMM BF16 bruto). Incluye también instalación automática mediante flags `--triton` y `--bnb` en `COMMANDLINE_ARGS` con `--no-deps`, sin sobrescribir PyTorch fijado.

## Capacidades

- Cuantización on-the-fly de checkpoints de difusión (Stable Diffusion, Flux, Anima, Moss Image, Krea 2) durante la carga en GPU.
- Compresión DF11 sin pérdida (11 bits BF16, PSNR = ∞) con Triton.
- Cuantización selectiva por techo: deja intactas las capas ya por debajo del objetivo.
- Protección de capas clave (floor ≥ W8A8/W8A16) para `img_in`, `txt_in`, `x_embedder`, `time_in`, `guidance_in`, `adaLN`/`modulation`, `llm_adapter`, `refiner`, `final_layer`, `proj_out`, entre otras.
- Modos de LoRA seguros en precisión (Precision-Safe LoRA Modes).
- Compatibilidad con GGUF y checkpoints mixtos (`.comfy_quant`).
- Soporte de bitsandbytes NF4/FP4 en GPU NVIDIA antiguas y AMD ROCm.
- API accesible vía `better_quant_protect_key_layers`.
- Interfaz en inglés y chino simplificado (README dual).

## Casos de uso

- Ejecutar checkpoints Flux o Stable Diffusion de gran tamaño en GPUs con VRAM limitada: aplicar `df11-triton` reduce ≈31,4 % la VRAM sin pérdida de calidad (PSNR infinito), permitiendo cargar modelos que de otro modo no entrarían.
- Despliegue en RTX 50 Blackwell con precisión nativa: usar `mxfp8`, `fp8-scaled` o `nvfp4` para aprovechar TensorCores FP8/FP4 y acelerar la inferencia manteniendo calidad.
- Despliegue en RTX 20/30 sin TensorCores FP8: usar `int8-convrot` o `w4a8-convrot`, que según el autor son más rápidos y precisos que FP8 estándar en esas generaciones.
- Equipos con GTX 16 (sin TensorCores): usar `w8a16-triton` o `w4a16-triton`, kernels Triton sin `tl.dot` que evitan errores de instrucción ilegal en GTX 1650/1660.
- Hardware NVIDIA antiguo (GTX 900/10) o AMD ROCm: usar `bnb-nf4`/`bnb-fp4` con bitsandbytes 0.50+.
- Preservar calidad en capas sensibles: activar `Protect Key Layers` para fijar un mínimo de 8 bits en capas críticas del DiT/UNet mientras el resto se cuantiza agresivamente.
- Uso combinado de LoRA sobre modelos cuantizados: los modos de LoRA seguros en precisión permiten aplicar LoRA sin degradar la cuantización.
- Flujos con checkpoints GGUF ya cuantizados: usar `Automatic` para no tocar el checkpoint o un bit-width inferior para limitar solo las capas de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento declarados por el autor en la model card (no son benchmarks comparativos estándar):

| Metrica | Valor |
|---|---|
| Compresion DF11 (bits/param) | ≈10,98 (-31,4 % VRAM) |
| Reconstruccion DF11 | PSNR = ∞ (bit-exact BF16) |
| Velocidad de compresion DF11 en RTX 4070 | ≈7,4 GB/s (≈3,2 s para 12B) |
| Descompresion DF11 | 147 GB/s vía LUT en L1 (+11,9 % vs GEMM BF16 bruto) |
| Calidad mxfp8 | ≈31,5 dB |
| VRAM mxfp8 | ≈1,03 B/param |
| VRAM fp8-scaled | ≈1,00 B/param |
| VRAM int8-convrot | ≈1,02 B/param (calidad ≈34-46 dB) |
| Calidad w8a16-triton | ≈45 dB |
| Calidad w4a16-triton | ≈22 dB |

## Requisitos de hardware

- VRAM estimada: depende del formato elegido; DF11 ≈1,37 B/param, mxfp8 ≈1,03 B/param, fp8-scaled ≈1,00 B/param, int8-convrot ≈1,02 B/param.
- GPU soportadas: NVIDIA RTX 50 (Blackwell, SM ≥ 10.0), RTX 20/30/40 (SM 7.5-8.9), GTX 16 (SM 7.5 sin TensorCores), GTX 900/10-series (SM 5.2-6.1 con CUDA ≤ 12.6), y AMD ROCm vía bitsandbytes 0.50+.
- Cabe en GPU consumer: sí, en toda la gama NVIDIA desde GTX 16 hasta RTX 50, con modos adaptados a cada generación.
- Opciones de despliegue: integración directa en SD WebUI Forge - Neo; requiere opcionalmente `triton-windows`/`triton` (flag `--triton`) y `bitsandbytes` (flag `--bnb`).
- Latencia y throughput: solo se reportan cifras de compresión/descompresión (véase la tabla de rendimiento); no hay latencia de generación publicada.

## Comparativa con modelos similares

| Herramienta | Tipo | Cobertura de hardware | Licencia | Notas |
|---|---|---|---|---|
| sd-forge-neo-BetterOnlineQuant | Cuantización on-the-fly + capas clave + LoRA seguro | GTX 16 a RTX 50, GTX 900/10, AMD ROCm | Apache-2.0 | Sustituye a BetterLoRAforQuantized y se combina con BetterGGUF |
| sd-forge-neo-BetterLoRAforQuantized | Extensión LoRA para cuantizados | No disponible | No disponible | Antecesora; la presente extensión la supersedes |
| sd-forge-neo-BetterGGUF | Extensión para checkpoints GGUF | No disponible | No disponible | Se combina con la herramienta vía modo `Automatic` |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un generador autónomo; su calidad y comportamiento dependen del checkpoint subyacente.
- Las cifras de rendimiento y calidad (PSNR, dB, GB/s) provienen únicamente de la model card del autor y no han sido verificadas independientemente.
- El modo `--triton`/`--bnb` instala dependencias con `--no-deps`; en entornos con versiones fijadas de PyTorch conviene revisar la instalación.
- En hardware antiguo (GTX 900/10, AMD ROCm) la disponibilidad de BnB depende de la compilación de PyTorch/CUDA instalada.
- Ausencia de benchmarks públicos comparativos frente a otras soluciones de cuantización.
- Los modelos de texto e imagen (text encoders, VAE) no se cuantizan por diseño; si se requiere comprimirlos, hay que recurrir a otras herramientas.
- Licencia Apache-2.0: uso comercial permitido, sin restricciones destacadas, pero los checkpoints subyacentes imponen sus propias licencias.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterOnlineQuant
- Extensión predecesora: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Extensión complementaria GGUF: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
- README en chino simplificado: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterOnlineQuant/blob/main/README_zh.md
