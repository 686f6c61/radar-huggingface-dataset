# suigintoudesu/VOVR-Fast-ComfyUI

## Resumen
VOVR-Fast-ComfyUI es un repositorio de pesos cuantizados del modelo VOVR-Fast, una variante de restauración y superresolución de vídeo e imagen de un solo paso, desarrollada originalmente por VCLab-PolyU y empaquetada por suigintoudesu para su uso directo en ComfyUI. El modelo base emplea un transformer de difusión (DiT) de arquitectura Wan2.1-T2V-1.3B con adaptadores LoRA, orientado a tareas de video-to-video como eliminación de ruido, artefactos de compresión o mejora de resolución modesta.

El repo destaca porque oferta los pesos ya cuantizados y listos para cargar sin plugins propietarios ni loaders personalizados, en formatos nativos de ComfyUI: `int8_convrot` (recomendado), BF16 (con LoRA plegado y sin plegar) y FP8 E4M3FN. La variante `int8_convrot` de 1,35 GiB permite ejecutar la inferencia sobre GPUs consumer de 8 GB y reporta una mejora de velocidad de 63x a 115x frente al checkpoint FP32 original de 5,42 GiB en escenarios con WDDM. Es relevante ahora porque reduce drásticamente los requisitos de VRAM en restauración de vídeo basada en difusión, un tipo de carga históricamente muy exigente en memoria.

El repositorio contiene únicamente los pesos del DiT. El codificador (`tae_bi_ema`), decodificador (`lrdec_4k_ema` / `fcvae_ema`) y el backbone DINOv2 (`dinov2_vitb14`) deben obtenerse del repositorio upstream o del plugin de ComfyUI-VOVR correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), base Wan2.1-T2V-1.3B con LoRA; cuantización comfy_quant |
| Parametros totales | no disponible (base Wan2.1-T2V-1.3B; ~1,3B según nomenclatura de la base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 tensorwise + ConvRot (groupsize 256), BF16, FP8 E4M3FN |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (comfyui_native y slmonker_dropin) |

## Arquitectura y entrenamiento
El modelo emplea un transformer de difusión (DiT) con arquitectura derivada de Wan2.1-T2V-1.3B. El flujo de inferencia es de un solo paso y puramente visual: recibe la imagen o secuencia de vídeo de baja calidad junto con características extraídas por DINOv2 y reconstruye la versión restaurada. Los pesos distribuidores en este repo incorporan la cuantización `int8_convrot` aplicada a las 300 capas lineales de los bloques transformer (`self_attn`, `cross_attn`, MLP), con cuantización por canal INT8 y rotación Hadamard agrupada en bloques de tamaño 256, alineada con las dimensiones `dim=1536` y `ffn=8960` del modelo base.

En el formato `comfyui_native`, las claves LoRA están plegadas dentro de los tensores base (833 claves más metadatos `comfy_quant`), siguiendo la especificación oficial comfy_quant de Comfy-Org. En `slmonker_dropin` se conservan las claves LoRA sin plegar (1429 claves) para compatibilidad directa con el plugin `slmonker/ComfyUI-VOVR`. No se proporcionan detalles sobre el dataset de entrenamiento original, número de tokens ni si hubo fases de RLHF o DPO.

## Capacidades
- Superresolución de imagen y vídeo a factores 2x y 4x según los experimentos reportados.
- Restauración de vídeo e imagen: eliminación de ruido, artefactos de compresión y degradaciones de baja calidad.
- Procesamiento de secuencias de vídeo (clips de 17 fotogramas evaluados en el benchmark).
- Pipeline video-to-video de un solo paso (one-step), sin iteraciones de muestreo difusivo.
- Inferencia por mosaicos (tiling) con control de tamaño de tile y solapamiento (por ejemplo, tile 512 px, overlap 128 px).
- Compatible con ComfyUI como flujo de nodos; no expone tool calling, agentes ni capacidades multilingües al no ser un modelo de lenguaje.

## Casos de uso
- Restauración de vídeo doméstico de baja calidad: aplicar el DiT en modo one-step con tiling 512/128 para limpiar artefactos de compresión y ruido en clips cortos, ejecutando en GPUs consumer de 8 GB con la variante `int8_convrot`.
- Superresolución 2x de material de archivo: escalar vídeos de baja resolución manteniendo detalle fino como texto y patrones repetidos, aprovechando la ventana de contexto temporal del modelo sobre clips de ~17 fotogramas.
- Restauración de imágenes fijas para impresión o publicación: aplicar 2x o 4x sobre retratos, paisajes o ilustraciones, usando el formato BF16 cuando la VRAM lo permita para maximizar la fidelidad (PSNR medio de 53,54 dB en el benchmark frente a 49,10 dB en int8).
- Integración en flujos ComfyUI para creadores: cargar el checkpoint en `ComfyUI/models/diffusion_models/` y encadenarlo con nodos de carga de DINOv2, encoder y decoder del plugin elegido, sin escribir código de cuantización.
- Pipelines de postproducción de vídeo: automatizar la restauración de clips antes de reescalado o edición, aprovechando tiempos de paso de ~0,11–0,15 s por tile 512² en int8 sobre RTX 5070 Laptop 8 GB.
- Reproducción exacta de resultados oficiales: utilizar `slmonker_dropin/bf16` que reproduce la salida del DiT FP32 oficial en los 30 casos del benchmark, útil para validar pipelines o comparar variantes de cuantización.
- Despliegue en entornos con poca VRAM: la variante int8 reduce el pico a 1,78 GiB, permitiendo procesar vídeo restaurado en tarjetas de 8 GB o menos sin recurrir a memoria compartida por PCIe.

## Benchmarks y rendimiento
El autor publica una tabla de benchmark sobre 30 casos (12 imágenes a 2x y 4x y 6 clips de 17 fotogramas a 2x), medido en RTX 5070 Laptop de 8 GB, semilla 0, LRDec, tile 512 y overlap 128. Las métricas de calidad comparan RGB decodificado sin comprimir frente al DiT FP32 oficial de 5,42 GiB en autocast BF16.

| Ruta | Plugin destino | Cuantización | Tamaño | Pico VRAM (tile 512²) | Tiempo paso (tile 512²) | PSNR medio (30 casos) | PSNR peor caso | SSIM medio |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Referencia FP32 oficial | slmonker | FP32 | 5,42 GiB | 5,80 GiB | 12,686 s (*) | ∞ | ∞ | 1,000000 |
| `comfyui_native/vovr_dit_g02_2k_int8_convrot.safetensors` | smthemex | int8 + ConvRot | 1,35 GiB | 1,78 GiB | 0,110–0,146 s | 49,10 dB | 37,46 dB | 0,998593 |
| `comfyui_native/vovr_dit_g02_2k_bf16.safetensors` | smthemex | BF16 (LoRA plegado) | 2,65 GiB | 3,02 GiB | 0,157–0,165 s | 53,54 dB | 42,78 dB | 0,999301 |
| `slmonker_dropin/bf16/vovr_dit_g02_2k_ema.safetensors` | slmonker | BF16 (LoRA sin plegar) | 2,75 GiB | 3,10 GiB | 0,174 s | exacto (30/30) | exacto | 1,000000 |
| `slmonker_dropin/fp8_e4m3fn/vovr_dit_g02_2k_ema.safetensors` | slmonker | FP8 E4M3FN + LoRA BF16 | 1,45 GiB | 1,86 GiB | 0,200 s | 45,45 dB | 32,27 dB | 0,997293 |

(*) En GPU WDDM de 8 GB el FP32 de 5,80 GiB desborda a RAM compartida por PCIe; de ahí la diferencia de tiempos frente a las variantes cuantizadas.

No se han publicado resultados de benchmarks adicionales (como métricas tipo MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM en inferencia (tile 512², medido por el autor): 1,78 GiB con int8_convrot, 1,86 GiB con FP8, 3,02–3,10 GiB con BF16.
- GPU recomendadas: RTX 5070 Laptop 8 GB (referencia de medida); funciona en RTX 20/30/40/50 con ComfyUI moderno y `comfy-kitchen` (PyTorch `cu130` o superior). GPUs de datacenter (A100, H100) no reportadas.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB con las variantes cuantizadas; el FP32 original requiere más de 5,80 GiB y en 8 GB cae a memoria compartida.
- Opciones de despliegue: ComfyUI con plugin `smthemex/ComfyUI-VOVR` (para `comfyui_native/int8_convrot` y `bf16`) o `slmonker/ComfyUI-VOVR` sin modificar (para `slmonker_dropin/bf16` y `fp8_e4m3fn`). No se mencionan vLLM, llama.cpp ni TGI por ser un modelo de difusión.
- Latencia y throughput: 0,110–0,146 s por paso en tile 512² con int8_convrot en RTX 5070 Laptop 8 GB; 0,157–0,174 s con BF16; 0,200 s con FP8. Aceleración reportada de 63x a 115x respecto al FP32 en GPUs de 8 GB con WDDM.

## Comparativa con modelos similares

| Modelo / formato | Tipo | Tamaño | VRAM pico | PSNR medio | Licencia |
|---|---|---:|---:|---:|---|
| VOVR-Fast FP32 oficial | DiT FP32 | 5,42 GiB | 5,80 GiB | ∞ (referencia) | MIT (según base) |
| VOVR-Fast `int8_convrot` (este repo) | DiT INT8 | 1,35 GiB | 1,78 GiB | 49,10 dB | MIT |
| VOVR-Fast BF16 plegado | DiT BF16 | 2,65 GiB | 3,02 GiB | 53,54 dB | MIT |
| VOVR-Fast FP8 E4M3FN drop-in | DiT FP8 | 1,45 GiB | 1,86 GiB | 45,45 dB | MIT |

No se dispone en la información proporcionada de comparativas con modelos externos como SeedVR2 o similares en cuanto a métricas. El autor referencia la especificación comfy_quant usada también por Comfy-Org/SeedVR2, pero no publica una tabla comparativa directa.

## Limitaciones y advertencias
- Solo contiene pesos del DiT; es necesario descargar por separado encoder, decoder y DINOv2 (`dinov2_vitb14`) del repo upstream o del plugin correspondiente, o la inferencia fallará.
- No mezclar archivos entre `comfyui_native/` y `slmonker_dropin/`: tienen esquemas de claves diferentes (833 con LoRA plegado frente a 1429 sin plegar) y están pensados para plugins distintos.
- Riesgo de artefactos en escenas complejas: aunque el benchmark reporta PSNR alto, el peor caso baja a 37,46 dB en int8 y a 32,27 dB en FP8, lo que indica degradación notable en casos difíciles.
- La variante FP8 E4M3FN tiene menor fidelidad que int8 (1,45 GiB frente a 1,35 GiB, y 45,45 dB frente a 49,10 dB); el autor recomienda int8 como formato por defecto en 8 bits.
- Evaluación limitada: 30 casos en una única GPU consumer (RTX 5070 Laptop); no hay datos en GPUs de datacenter ni en resoluciones superiores a 4x.
- No se documentan sesgos de contenido más allá de los inherentes al modelo de visión subyacente; tampoco se detallan limitaciones idiomáticas al ser un modelo visual.
- Dependencia de `comfy-kitchen` (PyTorch `cu130`+): sin esa dependencia la cuantización `int8_convrot` puede no cargar correctamente.
- Licencia MIT declarada en el repo; conviene verificar la licencia del modelo base `VCLab-PolyU/VOVR` antes de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/suigintoudesu/VOVR-Fast-ComfyUI
- Modelo base: https://huggingface.co/VCLab-PolyU/VOVR
- Plugin smthemex/ComfyUI-VOVR: https://github.com/smthemex/ComfyUI-VOVR
- Plugin slmonker/ComfyUI-VOVR: https://github.com/slmonker/ComfyUI-VOVR
- Especificación comfy_quant de Comfy-Org: https://github.com/Comfy-Org/ComfyUI/blob/master/QUANTIZATION.md
- Referencia arXiv del repo: https://arxiv.org/abs/2612.37737
- Métricas por caso: benchmarks/benchmark_30cases.csv (incluido en el repositorio)
