# NekoPatsu/sd-forge-neo-BetterOnlineQuant

## Resumen

sd-forge-neo-BetterOnlineQuant es una extensión para SD WebUI Forge - Neo, desarrollada por el usuario NekoPatsu, que implementa cuantización en tiempo real ("on-the-fly") de checkpoints de modelos de difusión (DiT y UNet) directamente durante la carga en GPU, sin editar el núcleo de Forge. Cubre formatos BF16, FP16, FP32, FP8, checkpoints mixtos `.comfy_quant`, GGUF y BnB, aplicando una regla de "techo" que solo cuantiza las capas cuyo ancho de bits de origen supera el objetivo seleccionado.

La pieza más destacada es `df11-triton`, una cuantización sin pérdida en 11 bits con reconstrucción bit-exacta de BF16 (PSNR infinito), implementada íntegramente en Triton, sin dependencia de `cupy` ni NVCC, que reduce el uso de VRAM en torno a un 31,4 % respecto a BF16 y acelera la GEMM un 11,9 % sobre BF16 en bruto. Incluye además una casilla de protección de capas clave (suelo mínimo de 8 bits) y modos de LoRA seguros en precisión, con soporte declarado desde GTX 16-series hasta RTX 50 Blackwell, y vía bitsandbytes incluso para GTX 900/10-series y AMD ROCm.

Es relevante ahora porque permite ejecutar checkpoints modernos de Stable Diffusion, Flux, Anima, MOSS-Image y Krea-2 en GPUs de consumo con VRAM limitada, manteniendo fidelidad numérica y compatibilidad con LoRA y GGUF en un único flujo de trabajo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extensión de cuantización para SD WebUI Forge - Neo (aplica sobre DiT y UNet de modelos de difusión: Stable Diffusion, Flux, Anima, MOSS-Image, Krea-2); no es un modelo con pesos propios |
| Parametros totales | no disponible (depende del checkpoint de difusión sobre el que se aplique) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | df11-triton (DF11, 11-bit lossless), mxfp8 (block-32 microscaling FP8), fp8-scaled (FP8 E4M3 per-tensor), float8-e4m3fn, float8-e5m2, int8-convrot (W8A8), w6a8-convrot, w5a8-convrot, w4a8-convrot, w4a16-triton, w8a16-triton, int4-convrot (auto-ruteado a nvfp4), nvfp4, bnb-nf4, bnb-fp4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica como modelo; consume checkpoints BF16, FP16, FP32, FP8, `.comfy_quant` mixtos, GGUF y BnB |

## Arquitectura y entrenamiento

No es un modelo entrenado sino una extensión de software: intercepta la carga de cada capa del DiT/UNet en GPU y aplica cuantización en streaming, en orden descendente de ancho de bits, bajo la regla de techo (`source_bits > target_bits`). Las capas que ya están en un ancho igual o inferior al objetivo se dejan intactas, y los Text Encoders y VAE quedan estrictamente aislados y nunca se tocan. En checkpoints mixtos, `df11-triton` comprime únicamente las capas BF16 (más de 11 bits) mientras preserva sin pérdida las capas FP16 y deja intactas las FP8/INT8/W6/W4/NVFP4/GGUF.

La innovación técnica central es `df11-triton`: compresión de pesos BF16 en 11 bits efectivos (≈10,98 bits/parámetro) con reconstrucción bit-exacta de BF16 (PSNR infinito), descompresión en GPU mediante LUT en L1 coalescida a 147 GB/s y GEMM un 11,9 % más rápida que BF16 en bruto. El ratio de compresión reportado es de ≈7,4 GB/s en una RTX 4070, lo que equivale a ≈3,2 s para un modelo de 12B. Funciona sin `cupy` ni NVCC y sin `tl.dot` MMA en modo GTX 16, evitando los crashes de "illegal instruction" en GTX 1650/1660. La protección de capas clave (`better_quant_protect_key_layers`) fija un suelo de 8 bits en capas sensibles (img_in, txt_in, x_embedder, time_in, guidance_in, adaLN/modulation, llm_adapter, refiner, final_layer, proj_out, y variantes específicas de Krea-2, PiD, MOSS-Image y Anima). No se reportan datos de entrenamiento ni fases de RLHF/DPO porque no aplica.

## Capacidades

- Cuantización en tiempo real de checkpoints de difusión durante la carga en GPU, capa por capa, sin modificar el núcleo de Forge.
- Regla de techo ("down-quantize only"): solo cuantiza capas con ancho de bits superior al objetivo seleccionado.
- DF11 sin pérdida en Triton: reconstrucción bit-exacta de BF16 con reducción de VRAM de ≈31,4 %.
- Protección de capas clave con suelo mínimo de 8 bits (W8A8 o W8A16 según GPU) mediante casilla en la barra superior y variable de API `better_quant_protect_key_layers`.
- Modos de LoRA seguros en precisión (precisión-safe LoRA modes), con soporte de bypass-LoRA.
- Auto-configuración mediante flags `--triton` y `--bnb` en `COMMANDLINE_ARGS`, que instalan `triton-windows`/`triton` y `bitsandbytes` con `--no-deps` sin sobrescribir PyTorch fijado.
- Compatibilidad declarada con GTX 16-series, RTX 20/30/40, RTX 50 Blackwell, GTX 900/10-series (vía bitsandbytes, CUDA ≤ 12.6) y AMD ROCm (bitsandbytes 0.50+).
- Interoperación con GGUF mediante `Automatic` y con la extensión hermana `sd-forge-neo-BetterGGUF`.
- Soporte de checkpoints de Stable Diffusion, Flux, Anima, MOSS-Image y Krea-2.

## Casos de uso

- Ejecución de Flux o Stable Diffusion en RTX 4070 con VRAM ajustada: seleccionando `df11-triton` se comprime el checkpoint BF16 un ≈31,4 % sin pérdida numérica (PSNR infinito), permitiendo cargar modelos de 12B en aproximadamente 3,2 s de compresión en una RTX 4070.
- Despliegue en RTX 20/30 sin TensorCores FP8: `int8-convrot` o `w4a8-convrot` ofrecen TensorCore INT8/INT4 nativos, más rápidos y nítidos que FP8 estándar en estas generaciones según el autor.
- Generación de imágenes en GTX 1650/1660: `w8a16-triton` (≈45 dB) o `w4a16-triton` (≈22 dB) evitan los crashes de MMA de Triton y no requieren bitsandbytes.
- Integración de LoRA sobre modelos cuantizados: los modos de LoRA seguros en precisión y bypass-LoRA permiten aplicar adaptadores sin degradar la calidad del checkpoint comprimido.
- Flujos mixtos GGUF y BF16: con `Automatic` o `df11-triton` sobre checkpoints `.comfy_quant` mixtos, solo se recomprimen las capas BF16, dejando intactas las FP8/INT8/W4/GGUF.
- Protección de calidad en capas críticas: activando `Protect Key Layers` se mantiene un suelo de W8 en `img_in`, `txt_in`, `adaLN`, `final_layer` y similares, evitando artefactos en modelos como Krea-2 o MOSS-Image.
- Investigación comparativa de cuantizaciones: permite medir PSNR y throughput entre DF11, MXFP8, FP8-scaled, INT8 ConvRot, NVFP4 y BnB sobre el mismo checkpoint sin editar Forge.
- Evaluación en AMD ROCm: con `bitsandbytes 0.50+` y `bnb-nf4`/`bnb-fp4` se puede ejecutar cuantización 4-bit en GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos aportados por el autor son métricas internas de compresión y velocidad:

| Metrica | Valor |
|---|---|
| Ratio de compresion DF11 | ≈10,98 bits/parametro (-31,4 % VRAM frente a BF16) |
| Reconstruccion BF16 con DF11 | Bit-exacta (PSNR = infinito) |
| Velocidad de compresion DF11 en RTX 4070 | ≈7,4 GB/s (≈3,2 s para 12B) |
| Velocidad de descompresion DF11 (LUT L1 coalescida) | 147 GB/s |
| Aceleracion GEMM DF11 vs BF16 bruto | +11,9 % |
| Calidad mxfp8 (block-32) | ≈31,5 dB |
| Calidad w8a16-triton (GTX 16) | ≈45 dB |
| Calidad w4a16-triton (GTX 16) | ≈22 dB |

## Requisitos de hardware

- VRAM estimada por checkpoint (depende del modelo de difusión): `df11-triton` ≈1,37 B/parámetro; `mxfp8` ≈1,03 B/parámetro; `fp8-scaled` ≈1,00 B/parámetro; el resto de formatos WxA8/WxA16/BnB no reportan cifra exacta en la información disponible.
- GPU recomendadas por generación:
  - RTX 50 Blackwell (SM ≥ 10.0): `df11-triton`, `mxfp8`, `fp8-scaled`, `int8-convrot`, `w5a8-convrot`, `w4a8-convrot`, `nvfp4`.
  - RTX 20/30/40 (SM 7.5–8.9): `df11-triton`, `fp8-scaled` (RTX 40), `int8-convrot`, `w6a8`/`w5a8`/`w4a8-convrot`, `int4-convrot`.
  - GTX 16 (SM 7.5, sin TensorCores): `w8a16-triton`, `w4a16-triton`, `bnb-nf4`.
  - GTX 900/10-series y AMD ROCm: `bnb-nf4`, `bnb-fp4` (según build de PyTorch/CUDA; SM 5.2–6.1 con CUDA ≤ 12.6).
- Cabe en GPU de consumo: sí, con los modos indicados para cada generación, incluidas GTX 1650/1660.
- Opciones de despliegue: SD WebUI Forge - Neo como interfaz principal; integración con GGUF mediante `sd-forge-neo-BetterGGUF`; instalación opcional de `triton` y `bitsandbytes` mediante `--triton` y `--bnb` en `COMMANDLINE_ARGS`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: solo se reporta el rendimiento de compresión y descompresión de DF11 (≈7,4 GB/s y 147 GB/s); la latencia de generación de imágenes depende del checkpoint y no está disponible.

## Comparativa con modelos similares

| Extension / modelo | Tipo | Licencia | Hardware objetivo | Cuantizacion lossless | Disponibilidad |
|---|---|---|---|---|---|
| sd-forge-neo-BetterOnlineQuant | Extension de cuantizacion on-the-fly para Forge - Neo | Apache-2.0 | GTX 16 a RTX 50, GTX 900/10 y AMD ROCm via BnB | Si (DF11, PSNR infinito) | Hugging Face (NekoPatsu) |
| sd-forge-neo-BetterLoRAforQuantized | Extension predecesora de la misma serie | no disponible | no disponible | no disponible | Sustituida por la ficha actual segun el autor |
| sd-forge-neo-BetterGGUF | Extension hermana para checkpoints GGUF | no disponible | no disponible | no disponible | Hugging Face (NekoPatsu); complementaria |
| Quantizacion FP8 estandar de Forge (`float8-e4m3fn`/`e5m2`) | Modo nativo sin escalado | no disponible | RTX 40/50 (TensorCore FP8) | No | Integrada en Forge |

No se dispone de comparativas externas con otras extensiones de cuantización de la comunidad en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo con pesos propios; el rendimiento depende íntegramente del checkpoint de difusión sobre el que se aplique.
- Las cifras de calidad (≈31,5 dB para mxfp8, ≈45 dB para w8a16-triton, ≈22 dB para w4a16-triton) son aproximadas y aportadas por el autor; no hay benchmarks públicos verificados ni MMLU/MMMU/etc. aplicables.
- Riesgo de alucinación no aplica directamente al ser una herramienta de cuantización, pero los modos de baja precisión pueden introducir artefactos visuales no cuantificados fuera de los PSNR indicados.
- La cuantización on-the-fly comprime en cada carga (≈3,2 s para 12B en RTX 4070); no se indica un mecanismo de caché persistente en la información disponible.
- Los modos `bnb-nf4` y `bnb-fp4` dependen de la build de PyTorch/CUDA y de la versión de `bitsandbytes` (0.50+ para ROCm); en GTX 900/10-series exige CUDA ≤ 12.6.
- La regla de techo no reexpande capas por debajo del objetivo; un checkpoint GGUF o mixto seleccionado con un modo más bajo solo se recomprimirá hacia abajo.
- Los Text Encoders y VAE nunca se cuantizan, lo que limita la reducción total de VRAM respecto a lo que sugiere el ratio por parámetro del DiT/UNet.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan patentes ni garantías explícitas más allá de la licencia estándar.
- No se especifican idiomas ni contexto porque no aplica a un modelo de generación de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterOnlineQuant
- Extensión predecesora: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Extensión hermana GGUF: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
- README en chino: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterOnlineQuant/blob/main/README_zh.md
