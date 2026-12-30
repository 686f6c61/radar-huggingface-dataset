# NekoPatsu/sd-forge-neo-BetterQuant

## Resumen

sd-forge-neo-BetterQuant es una extensión para SD WebUI Forge - Neo desarrollada por NekoPatsu que implementa cuantización en tiempo real de checkpoints de difusión (Stable Diffusion, FLUX, Anima, MOSS-Image, Krea-2) durante la carga del modelo en GPU. No es un modelo de lenguaje sino un conjunto de kernels y modos de cuantización (DF11, MXFP8, FP8 escalado, INT8, W6A8, W5A8, W4A8, W3A8, W4A4, NVFP4, W4A16, W8A16, BnB NF4/FP4) orientado a reducir el consumo de VRAM sin sacrificar calidad de reconstrucción.

Su innovación principal es el modo `df11-triton`, una compresión lossless a 11 bits por parámetro implementada íntegramente en Triton (sin `cupy` ni NVCC) que reduce un 31,4 % la VRAM respecto a BF16 manteniendo reconstrucción bit-exacta (PSNR infinito) y descompresión coalescida a 147 GB/s mediante LUT en L1. Además incorpora una regla de "techo" que solo cuantiza capas cuyo ancho de bits original supera el objetivo, protección de capas clave (mínimo W8) y modos de LoRA seguros en precisión.

Es relevante ahora porque cubre de forma unificada desde GTX 16-series hasta RTX 50 Blackwell con una sola extensión y sin modificar el núcleo de Forge, sustituyendo a `sd-forge-neo-BetterLoRAforQuantized` y complementando a `sd-forge-neo-BetterGGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (extensión de cuantización para checkpoints de difusión tipo DiT/UNet) |
| Parametros totales | No disponible (depende del checkpoint cargado) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | df11-triton (11-bit lossless), mxfp8 (block-32), fp8-scaled (E4M3 per-tensor), float8-e4m3fn/e5m2, int8-convrot (W8A8), w6a8-convrot, w5a8-convrot, w4a8-convrot, w3a8-convrot, w4a4, int4-convrot, nvfp4, w4a16-triton, w8a16-triton, bnb-nf4, bnb-fp4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16, FP16, FP8, `.comfy_quant` mixto, GGUF (entrada); salida en formatos cuantizados en tiempo de carga |

## Arquitectura y entrenamiento

No es un modelo entrenado, sino una extensión de software de cuantización sobre la pila de SD WebUI Forge - Neo. Opera sobre checkpoints DiT y UNet (FLUX, Anima, MOSS-Image, Krea-2, Stable Diffusion) cargándolos capa por capa y aplicando kernels Triton o rutas de `bitsandbytes` según la GPU. El modo `df11-triton` comprime BF16 a 11 bits por parámetro durante la carga a unos 7,4 GB/s en RTX 4070 (aproximadamente 3,2 s para un modelo de 12B) y descomprime mediante LUT coalescida en L1 a 147 GB/s, lo que supone un +11,9 % frente a una GEMM BF16 cruda.

La regla de techo (`source_bits > target_bits`) inspecciona el ancho de bits fuente de cada capa (BF16/FP16/FP32, FP8 bruto, `.comfy_quant` mixto, GGUF, BnB) y solo cuantiza las capas por encima del objetivo, dejando intactas las capas ya comprimidas y aislando estrictamente text encoders y VAE. La casilla `Protect Key Layers` (API `better_quant_protect_key_layers`) fuerza un suelo de 8 bits en capas sensibles (`img_in`, `txt_in`, `x_embedder`, `time_in`, `guidance_in`, `adaLN`/modulation, `llm_adapter`, `refiner`, `final_layer`, `proj_out`, `first/last/tmlp/tproj/txtmlp/txtfusion` en Krea-2, `pit_head/content_proj` en PiD, `proj.o` y `proj.ffn_down` en MOSS-Image, `self_attn.output_proj` y `cross_attn.output_proj` en Anima). Los flags `--triton` y `--bnb` en `COMMANDLINE_ARGS` instalan dependencias con `--no-deps` sin sobrescribir la versión de PyTorch fijada.

## Capacidades

- Cuantización en tiempo de carga de checkpoints BF16, FP16, FP8, `.comfy_quant` mixto y GGUF sin salida previa en disco.
- Compresión lossless `df11-triton` con reconstrucción bit-exacta de BF16 y FP16 preservado sin pérdida.
- Regla de techo ("down-quantize only") que respeta capas ya comprimidas.
- Protección opcional de capas clave con suelo de 8 bits (`int8-convrot` en RTX 20+, `w8a16-triton` en GTX 16xx o modo Triton, fallback a 16 bits).
- Soporte nativo de TensorCore MXFP8 y FP8 escalado en RTX 50 Blackwell.
- Ruta de cuantización INT8/INT4 ConvRot optimizada para RTX 20/30 (sin TensorCore FP8).
- Ruta TensorCore-free para GTX 16-series (`w8a16-triton` con calidad aproximada de 45 dB, `w4a16-triton` de 22 dB).
- Compatibilidad con `bitsandbytes` NF4/FP4 para GTX 900/10-series y AMD ROCm (con `bitsandbytes 0.50+`).
- Modos de LoRA seguros en precisión (`bypass-lora`), integrables con modelos cuantizados.
- Convivencia con checkpoints GGUF dejando el modo en `Automatic` o eligiendo un bit-width inferior para recortar solo las capas de mayor precisión.

## Casos de uso

- Inferencia de FLUX o Stable Diffusion en GPUs de gama media (RTX 3060/4060): el modo `df11-triton` reduce un 31,4 % la VRAM respecto a BF16 sin pérdida de calidad, permitiendo cargar modelos que de otro modo excederían la memoria disponible.
- Despliegue en RTX 50 Blackwell con TensorCore nativo: los modos `mxfp8`, `fp8-scaled` y `nvfp4` aprovechan la aceleración de bloque-32 y FP4 del hardware para obtener mayor throughput con calidad controlada (≈31,5 dB en MXFP8).
- Ejecución en RTX 20/30 sin TensorCore FP8: los modos INT8/WxA8 ConvRot rinden mejor y con mayor nitidez que el FP8 bruto de Forge al mapear a los TensorCore INT8/INT4 nativos de estas generaciones.
- Conservación de calidad en modelos grandes: la protección de capas clave evita degradar capas sensibles (`img_in`, `time_in`, `proj_out`, adaptadores LLM) manteniéndolas a 8 bits o más mientras se comprimen agresivamente capas redundantes.
- Ajuste fino posterior con LoRA sobre modelos cuantizados: los modos de LoRA seguros en precisión (`bypass-lora`) permiten entrenar e inferir LoRA sobre checkpoints cuantizados sin forzar descompresión completa.
- Compatibilidad con GGUF ya existentes: manteniendo `Automatic` se deja el checkpoint GGUF nativo, o seleccionando un bit-width inferior se recortan únicamente las capas por encima, aprovechando la sinergia con `sd-forge-neo-BetterGGUF`.
- Escenarios con VRAM muy limitada o GPU antigua (GTX 16xx, GTX 900/10-series, ROCm): `w8a16-triton`, `bnb-nf4` y `bnb-fp4` habilitan la ejecución sin TensorCore y sin requerir `cupy` ni NVCC.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| df11-triton compresion | ≈10,98 bits/param (-31,4 % VRAM), PSNR infinito (bit-exacto BF16) |
| df11-triton velocidad de carga | ≈7,4 GB/s en RTX 4070 (≈3,2 s para 12B) |
| df11-triton descompresion | 147 GB/s LUT L1 coalescida (+11,9 % vs GEMM BF16 cruda) |
| mxfp8 calidad | ≈31,5 dB (FP8 escalado bloque-32) |
| w8a16-triton calidad | ≈45 dB |
| w4a16-triton calidad | ≈22 dB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni FID/CLIP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por parametro segun modo: ≈1,37 B/param en `df11-triton`, ≈1,03 B/param en `mxfp8`, ≈1,00 B/param en `fp8-scaled` y FP8 bruto; el resto varia segun WxA8 y WxA16.
- GPU recomendadas: RTX 50 (Blackwell) para `nvfp4`, `mxfp8`, `fp8-scaled` e `int8-convrot`; RTX 40 para `fp8-scaled` con TensorCore FP8; RTX 20/30 para `int8-convrot`, `w6a8`/`w5a8`/`w4a8-convrot`; GTX 16-series para `w8a16-triton` y `w4a16-triton`; GTX 900/10-series y AMD ROCm para `bnb-nf4`/`bnb-fp4`.
- Cabe en GPU consumer: si, en toda la gama NVIDIA desde GTX 16-series a RTX 50, con rutas especificas para GTX 900/10-series y ROCm mediante bitsandbytes.
- Opciones de despliegue: integrado en SD WebUI Forge - Neo como extension; flags `--triton` y `--bnb` en `COMMANDLINE_ARGS`; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplica a modelos de difusion.
- Latencia y throughput: carga de 12B en ≈3,2 s en RTX 4070 con `df11-triton`; descompresion a 147 GB/s; no se publican metricas de latencia por paso de difusion.

## Comparativa con modelos similares

| Aspecto | sd-forge-neo-BetterQuant | sd-forge-neo-BetterLoRAforQuantized | sd-forge-neo-BetterGGUF |
|---|---|---|---|
| Categoria | Extension de cuantizacion en tiempo real para Forge - Neo | Extension predecesora de LoRA para cuantizados | Extension GGUF para Forge - Neo |
| Modos destacados | df11-triton lossless, mxfp8, fp8-scaled, WxA8, NVFP4, BnB | LoRA seguro en precision | Carga de checkpoints GGUF |
| Compresion | Hasta -31,4 % en BF16 sin perdida | No disponible | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 (segun referencia en la card) | Apache 2.0 (segun referencia en la card) |
| Relacion | Sustituye a BetterLoRAforQuantized y complementa a BetterGGUF | Sustituida por BetterQuant | Complementaria; convivive con Automatic |

## Limitaciones y advertencias

- No se dispone de datos de idiomas soportados ni de sesgos, ya que la extension no genera texto sino que cuantiza pesos de modelos de difusion.
- La calidad de reconstruccion es exacta en `df11-triton` (PSNR infinito), pero desciende en otros modos (≈31,5 dB en `mxfp8`, ≈45 dB en `w8a16-triton`, ≈22 dB en `w4a16-triton`); los modos de menor ancho de bits (w3a8, w4a4, `int4-convrot`) pueden degradar la calidad de imagen generada.
- El rendimiento y la disponibilidad de modos dependen fuertemente de la generacion de GPU; en RTX 20/30 los modos FP8 no usan TensorCore y pueden ser mas lentos que INT8 ConvRot.
- Los modos BnB dependen de la compilacion de PyTorch/CUDA y de `bitsandbytes 0.50+` para ROCm; compatibilidad puede variar.
- Los flags `--triton` y `--bnb` instalan dependencias con `--no-deps` para no sobrescribir PyTorch fijado, pero el usuario debe revisar su entorno antes de activarlos.
- La licencia Apache 2.0 permite uso comercial; no obstante, los checkpoints de difusion cargados pueden tener licencias propias que deben respetarse por separado.
- El proyecto tiene 0 descargas y 1 like en el momento de redactar, lo que implica un ecosistema de pruebas y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterQuant
- Predecesor sd-forge-neo-BetterLoRAforQuantized: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Complemento sd-forge-neo-BetterGGUF: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterGGUF
