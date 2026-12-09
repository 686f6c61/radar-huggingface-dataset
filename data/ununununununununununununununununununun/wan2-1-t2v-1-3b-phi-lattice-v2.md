# ununununununununununununununununununun/wan2.1-t2v-1.3b-phi-lattice-v2

## Resumen

wan2.1-t2v-1.3b-phi-lattice-v2 es una compilación cuantizada a 4 bits del transformer de difusión de vídeo 3D (`WanTransformer3DModel`, 1.418.996.800 parámetros en 825 tensores) del modelo Wan-AI/Wan2.1-T2V-1.3B-Diffusers. Lo publica el usuario de Hugging Face `ununununununununununununununununununun` bajo licencia Apache 2.0, y su objetivo es reducir drásticamente el coste de memoria del modelo base sin degradar en exceso la calidad del vídeo generado.

El modelo resuelve un problema práctico: el transformer original en FP32 ocupa unos 5.416 MiB de VRAM, lo que limita su despliegue en GPUs de consumo. Esta versión empaqueta los pesos en un archivo de 757,1 MiB (793,9 MB) y permite tres modos de carga que reducen la VRAM del transformer a 761,65 MiB, un ahorro de 3,56x frente a BF16 y 7,15x frente a FP32.

La innovación central es el esquema de cuantización denominado "phi-lattice v2", que combina cuantización a 4 bits con una estructura de sparsity exacta (11,97% de pesos a cero) y kernels Triton fusionados de LUT-GEMM. Es relevante ahora porque permite ejecutar generación de vídeo texto-a-vídeo de 832x480 y 65 frames en hardware mucho más modesto que el requerido por el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion 3D para video (WanTransformer3DModel) |
| Parametros totales | 1.418.996.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits empaquetado (phi-lattice v2), BF16 fallback |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fallback), .pt empaquetado 4-bit |

## Arquitectura y entrenamiento

El modelo es una compilación cuantizada del transformer de difusión 3D de Wan2.1-T2V-1.3B, no un modelo entrenado desde cero. La arquitectura subyacente es un diffusion transformer para generación de vídeo, con 825 tensores y 1.418.996.800 parámetros. La cuantización phi-lattice v2 aplica 4 bits con una distribución de pesos que fuerza un 11,97% de ceros exactos (166.624.550 de 1.391.984.640 pesos lineales cuantizados), lo que combina compresión con sparsity estructurada.

El repositorio incluye kernels Triton fusionados de LUT-GEMM y dequantización (`phi_lut_gemm.py`), un cargador independiente (`phi_loader.py`) con tres modos de carga y pruebas de auditoría en CPU que verifican la integridad del archivo (redondeo de 53,79 dB, SQNR de 19,65 dB frente a los shards FP32 originales). No se dispone de información sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO, ya que esta ficha cubre únicamente la compilación cuantizada.

## Capacidades

- Generación de vídeo texto-a-vídeo a 832x480 píxeles y 65 frames (4,06 s a 16 fps) con 25 pasos de inferencia y `guidance_scale=5.0`.
- Tres modos de carga: `triton_4bit` (761,65 MiB de VRAM con LUT-GEMM fusionado en registros de GPU), `low_vram_4bit` (dequantización por capa sobre la marcha en PyTorch) y `unrolled_bf16` (desempaqueta a nn.Linear BF16 estándar para velocidad completa de cuBLAS).
- Compatibilidad con el pipeline `WanPipeline` de la librería diffusers.
- Integración con `AutoencoderKLWan` para el decodificado de vídeo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, ya que es un modelo generativo de vídeo.

## Casos de uso

- Generación de vídeo en GPUs de consumo: el modo `low_vram_4bit` reduce el transformer a 761,65 MiB de VRAM, lo que permite ejecutar el pipeline completo en tarjetas con 8-12 GB de VRAM junto con el VAE y los componentes auxiliares.
- Prototipado rápido de vídeo publicitario: con 65 frames a 16 fps se generan clips de 4 segundos útiles para maquetas y pruebas de concepto antes de renderizar con el modelo completo en BF16.
- Investigación en cuantización de modelos generativos: el repositorio incluye benchmarks cuantitativos (PSNR, SSIM, MAE, consistencia temporal) y scripts de auditoría que sirven para comparar esquemas de cuantización alternativos.
- Despliegue en servidores con VRAM limitada: el modo `triton_4bit` evita materializar pesos en BF16 y mantiene la inferencia en registros de GPU, adecuado para entornos con múltiples instancias por GPU.
- Generación de contenido para redes sociales: clips cortos de 4 segundos en resolución 832x480 aptos para formatos de vídeo breve.
- Evaluación de calidad de cuantización: el archivo `benchmark_results.json` y los vídeos comparativos lado a lado permiten medir la degradación frente a BF16 y uniforme 4-bit en escenas concretas (calle de neón en Tokio, leopardo de las nieves, tortuga marina).

## Benchmarks y rendimiento

| Metodo | SQNR de pesos 4-bit | Sparsity exacta | PSNR de video | SSIM de video | MAE de pixel | Consistencia temporal |
|---|---:|---:|---:|---:|---:|---:|
| Baseline (BF16) | Referencia | 0,00% (0) | Referencia | 1,0000 | 0,00 | 1,0000 |
| Uniforme estandar (4-bit) | 19,19 dB | 0,00% (0) | 13,30 dB | 0,6827 | 31,09 | 0,0682 |
| phi-lattice v2 (este repo) | 19,65 dB | 11,97% (166.624.550) | 13,73 dB | 0,7285 | 29,35 | 0,0953 |

| Escena (65 frames a 16 fps) | Uniforme PSNR / SSIM / MAE | phi-lattice v2 PSNR / SSIM / MAE | Consistencia temporal (Uniforme vs v2) |
|---|---|---|---|
| 1. Tokyo Neon Street Walk | 12,20 dB / 0,4873 / 30,35 | 13,26 dB / 0,5649 / 26,51 | 0,0607 vs 0,0616 |
| 2. Himalayan Snow Leopard | 14,51 dB / 0,7047 / 32,66 | 14,63 dB / 0,7610 / 31,46 | 0,0855 vs 0,1828 (2,14x) |
| 3. Coral Reef Sea Turtle | 13,19 dB / 0,8561 / 30,26 | 13,29 dB / 0,8598 / 30,08 | 0,0585 vs 0,0414 |

## Requisitos de hardware

- VRAM del transformer: 761,65 MiB en modos `triton_4bit` y `low_vram_4bit`; 2.708,02 MiB en modo `unrolled_bf16`; 5.416 MiB en el modelo original FP32.
- Tamaño de descarga: 757,1 MiB para el archivo 4-bit empaquetado; 2,84 GB si se descarga el safetensors BF16 de fallback.
- GPU recomendadas: el log de verificación incluido (`selftest_blackwell_300layers.log`) corresponde a una GPU Blackwell con 300/300 capas verificadas; no se especifican otros modelos concretos.
- Cabe en GPU de consumo: sí, el transformer en 4 bits ocupa menos de 1 GB, aunque hay que sumar el VAE y el resto del pipeline para el total.
- Opciones de despliegue: `phi_loader.py` con los modos `triton_4bit`, `low_vram_4bit` y `unrolled_bf16`, integrado con `WanPipeline` de diffusers; los kernels Triton requieren GPU compatible con Triton.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wan2.1-t2v-1.3b-phi-lattice-v2 | 1.418.996.800 | No disponible | 4-bit phi-lattice v2 + BF16 | Apache 2.0 | Hugging Face |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers (base) | 1.418.996.800 | No disponible | FP32 / BF16 | Apache 2.0 | Hugging Face |
| Uniforme 4-bit (referencia del benchmark) | 1.418.996.800 | No disponible | 4-bit uniforme | No aplica | Referencia interna del repo |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: PSNR de vídeo de 13,73 dB frente a la referencia BF16, SSIM de 0,7285 y MAE de 29,35 píxeles.
- La consistencia temporal es baja en términos absolutos (0,0953 de media), lo que puede producir parpadeo o incoherencia entre frames en escenas complejas.
- En la escena Coral Reef Sea Turtle la consistencia temporal de phi-lattice v2 (0,0414) es peor que la de la cuantización uniforme (0,0585), por lo que el esquema no mejora en todos los casos.
- El modelo es una compilación de cuantización, no un modelo afinado: hereda los sesgos y limitaciones del Wan2.1-T2V-1.3B original, sobre los que no se aporta información.
- Riesgo de alucinación visual y de artefactos en el vídeo generado, agravado por la pérdida de precisión de los pesos a 4 bits.
- Solo se documentan escenas de prueba en inglés en los ejemplos; no hay información sobre soporte multilingüe de prompts.
- El repositorio tiene 32 descargas y 0 likes, y el autor es un usuario anónimo, por lo que la validación comunitaria es mínima.
- Los kernels Triton requieren hardware y versiones de software compatibles; el modo `unrolled_bf16` consume 2.708 MiB de VRAM y pierde la ventaja de memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Wan2.1 antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ununununununununununununununununununun/wan2.1-t2v-1.3b-phi-lattice-v2
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Vídeo comparativo Tokyo Neon Street Walk: https://huggingface.co/ununununununununununununununununununun/wan2.1-t2v-1.3b-phi-lattice-v2/resolve/main/assets/comparison_tokyo_neon_walk.mp4
- Vídeo comparativo Himalayan Snow Leopard: https://huggingface.co/ununununununununununununununununununun/wan2.1-t2v-1.3b-phi-lattice-v2/resolve/main/assets/comparison_snow_leopard.mp4
- Vídeo comparativo Coral Reef Sea Turtle: https://huggingface.co/ununununununununununununununununununun/wan2.1-t2v-1.3b-phi-lattice-v2/resolve/main/assets/comparison_corals_sea_turtle.mp4
