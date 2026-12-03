# StudioYebisu-ship-it/Ming-Image-0.2-Design-FineQuant-ComfyUI

## Resumen

Ming-Image-0.2-Design-FineQuant-ComfyUI es un paquete de cuantizaciones del modelo de generacion de imagenes `inclusionAI/Ming-Image-0.2-Design`, publicado por el usuario `StudioYebisu-ship-it`. No se trata de un modelo entrenado desde cero, sino de una coleccion de nueve variantes cuantizadas de los dos componentes principales del modelo original (el text encoder y el modelo de difusion) mas el VAE en BF16, empaquetadas para funcionar en ComfyUI estandar sin nodos personalizados ni parches del nucleo.

El modelo base es un sistema multimodal de texto a imagen con arquitectura MoE: un text encoder de 16B parametros totales con 2.8B activos (`Ling-Mini-2.0`, combinado con un `Qwen2.5-ViT` y un conector `Qwen2-1.5B`) y un modelo de difusion `Next-DiT` de 6B parametros con 30 bloques transformer. El autor aplica una estrategia de cuantizacion mixta guiada por sensibilidad por capas y por experto, calibrada sobre trayectorias de Flow-Matching de 12 pasos.

La relevancia practica esta en que reduce el text encoder de 33.56 GiB en BF16 a un rango de 9.43-18.80 GiB y el modelo de difusion de 11.46 GiB a 4.14-8.17 GiB, lo que permite ejecutar el sistema completo en GPUs de consumo de 12, 16 y 24 GB mediante el offloading secuencial que ComfyUI ya realiza entre `CLIPLoader` y `UNETLoader`. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text encoder MoE (`Ling-Mini-2.0` 16B-A2.8B + `Qwen2.5-ViT` + conector `Qwen2-1.5B` + cabezas `DirectVLM` MLP) y modelo de difusion `Next-DiT` de 6B con 30 bloques transformer, `context_refiner` y `noise_refiner`; VAE BF16 |
| Parametros totales | Text encoder: 16B (2.8B activos). Modelo de difusion: 6B. VAE: no disponible en parametros (0.2364 GiB en BF16) |
| Parametros activos | 2.8B en el text encoder (MoE); el modelo de difusion no es MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `w4a8_mix`, `w5a8_mix`, `w6a8`, `int8`, `int8_bf16mix`, `int8_bf16hq`, `nvfp4_fp8mix`, `fp8_e4m3fn`, `mxfp8_bf16mix` (layouts nativos `AsymW4A8Int8Layout`, `TensorWiseINT8Layout` con `convrot=True`, `TensorCoreFP8E4M3Layout`, `TensorCoreMXFP8Layout`, `TensorCoreNVFP4Layout` con `pre_quant_scale` AWQ) |
| Idiomas soportados | no disponible (la model card no especifica cobertura linguistica del text encoder) |
| Licencia | MIT |
| Formato de pesos | `.safetensors` con metadatos `comfy_quant` y configuracion `{"transformer": {"image_model": "ming_image"}}` para ComfyUI nativo |

## Arquitectura y entrenamiento

El modelo base combina un text encoder multimodal MoE de 16B parametros totales con 2.8B activos (`Ling-Mini-2.0`, con capa densa L0 y atencion) junto con un `Qwen2.5-ViT` y un conector de 28 capas `Qwen2-1.5B` mas cabezas MLP `DirectVLM`. El generador de imagenes es un `Next-DiT` de 6B parametros con 30 bloques transformer, complementado por modulos `context_refiner` y `noise_refiner`. El VAE se distribuye en BF16 sin cuantizar.

Esta ficha describe exclusivamente el trabajo de cuantizacion, no el entrenamiento del modelo original. El autor aplica una cuantizacion mixta de precision guiada por sensibilidad por capa y por experto, calibrada directamente sobre trayectorias de Flow-Matching Euler de 12 pasos con `ModelSamplingFlux(1.15, 0.5)`. La innovacion tecnica declarada es el esquema "All-Fine Quantization": en lugar de redondear todas las capas por igual, se identifican capas y expertos sensibles y se protegen en mayor precision (BF16, FP8 o INT8 segun variante), mientras el resto se comprime a W4/W5/W6/INT8/NVFP4/MXFP8. Los ficheros usan layouts nativos de `comfy_quant` y no requieren nodos personalizados ni modificaciones del codigo de ComfyUI.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts descriptivos, incluyendo escenas de interfaz de usuario, carteles, infografias y fotografia de interiores.
- Procesamiento multimodal de entrada mediante el text encoder con torre visual `Qwen2.5-ViT`.
- Razonamiento visual y composicion guiada por texto a traves de las cabezas `DirectVLM` del text encoder.
- Generacion calibrada para 12 pasos de muestreo Euler Simple con `cfg=1.0`.
- Compatibilidad nativa con los nodos estandar de ComfyUI (`CLIPLoader`, `UNETLoader`) y con el sistema de offloading secuencial de la interfaz.
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de imagenes en GPUs de 12 GB: la variante `w4a8_mix` en text encoder y difusion ocupa 13.57 GiB combinados (sin VAE), por lo que ComfyUI puede cargar secuencialmente cada componente y ejecutar el pipeline completo en tarjetas consumer de gama media.
- Prototipado rapido de maquetas de interfaz: el modelo se ha evaluado explicitamente con escenas de landing page SaaS, lo que lo hace adecuado para generar bocetos de UI y explorar variantes visuales antes de pasar a diseno final.
- Produccion de carteles y material grafico: las pruebas incluidas cubren carteles de exposicion japoneses y posters retro, por lo que encaja en flujos de diseno grafico que requieran composicion tipografica y estilizacion.
- Infografias tecnicas: el modelo se ha validado con escenas de infografia sobre Flow Matching, lo que sugiere utilidad para material divulgativo tecnico con estructura visual clara.
- Despliegue en estaciones de trabajo de 24 GB con maxima fidelidad: la variante `int8_bf16mix` alcanza PSNR 21.95 dB y SSIM 0.9115, la mejor relacion calidad/tamano de la suite, adecuada para pipelines de generacion donde la fidelidad al BF16 importa.
- Ejecucion en hardware Blackwell con FP4 nativo: `nvfp4_fp8mix` aprovecha los tensor cores NVFP4 y protege en FP8 los refiners y las ocho capas mas sensibles, con 15.26 GiB combinados, para entornos con GPU de nueva generacion.
- Servicio de generacion de imagenes de bajo coste: la variante `fp8_e4m3fn` con 23.67 GiB combinados y 13.40 s/imagen ofrece un equilibrio predecible para APIs internas de generacion por lotes.

## Benchmarks y rendimiento

Los datos disponibles son metricas de reconstruccion y tiempos de inferencia declarados por el autor, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no aplican a un modelo de difusion). Se presentan tal cual:

| Variante | PSNR | SSIM | Tamano combinado (TE + DiT) | Notas |
|---|---|---|---|---|
| `w4a8_mix` | no disponible (declara +0.81 dB frente a Comfy-Org w4a8+int8) | no disponible | 13.57 GiB | Recomendada para 12 GB |
| `nvfp4_fp8mix` | no disponible | no disponible | 15.26 GiB | Requiere tensor cores NVFP4 (Blackwell) |
| `w5a8_mix` | 18.33 dB | 0.8397 | 17.71 GiB | Mezcla W4-INT8 por experto |
| `w6a8` | 18.76 dB | 0.8590 | 20.14 GiB | ConvRot-256 uniforme |
| `fp8_e4m3fn` | no disponible | no disponible | 23.67 GiB | 13.40 s/imagen declarados |
| `int8` | 20.64 dB | 0.8941 | 23.74 GiB | INT8 ConvRot uniforme |
| `int8_bf16mix` | 21.95 dB | 0.9115 | 21.27 GiB | Mejor relacion calidad/tamano |
| `mxfp8_bf16mix` | 19.51 dB | no disponible | 25.93 GiB | Proteccion BF16 en `layers.15..24` |
| `int8_bf16hq` | no disponible | no disponible | 26.97 GiB | Aproximadamente la mitad en BF16 |

Condiciones declaradas de evaluacion: 1024x1024, 12 pasos Euler Simple, `cfg=1.0`. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 13.57 GiB (variante `w4a8_mix`) y 26.97 GiB (variante `int8_bf16hq`) para text encoder y difusion combinados, mas 0.2364 GiB del VAE en BF16. La variante `int8_bf16hq` ocupa aproximadamente 27.2 GiB con TE, DiT y VAE.
- GPU de 12 GB: viable con `w4a8_mix` en ambos componentes gracias al offloading secuencial de ComfyUI entre `CLIPLoader` y `UNETLoader`.
- GPU de 16 GB: `w5a8_mix` (17.71 GiB combinados) y `w6a8` (20.14 GiB) con offloading; `nvfp4_fp8mix` en GPUs Blackwell.
- GPU de 24 GB: `int8_bf16mix` (21.27 GiB) es la opcion recomendada; `int8` y `fp8_e4m3fn` tambien caben con margen limitado.
- GPU de 32 GB o superior: `int8_bf16hq` permite mantener los componentes residentes en memoria.
- Despliegue: exclusivamente ComfyUI nativo con `comfy_quant`; no se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia declarada: 13.40 s/imagen para `fp8_e4m3fn` en 1024x1024, 12 pasos, `cfg=1.0`. No se especifica la GPU empleada en la medicion ni el throughput para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design (BF16, base) | 16B TE + 6B DiT | no disponible | MIT | Hugging Face (`inclusionAI`) | Referencia de calidad completa; 45.26 GiB TE+DiT |
| Esta suite (FineQuant ComfyUI) | Mismos parametros, cuantizados | no disponible | MIT | Hugging Face (`StudioYebisu-ship-it`) | 9 variantes, 13.57-26.97 GiB TE+DiT |
| Comfy-Org w4a8 + int8 | Mismos parametros, cuantizados | no disponible | no disponible | Referencia citada por el autor | El autor declara +0.81 dB PSNR de `w4a8_mix` frente a esta opcion |

No se dispone de datos sobre otros modelos texto-a-imagen comparables (por ejemplo, variantes cuantizadas de Flux o SD3.5) en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la referencia de Comfy-Org citada.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos del modelo base ni del proceso de cuantizacion; no puede evaluarse su comportamiento en prompts sensibles.
- La cuantizacion introduce degradacion medible: incluso la mejor variante (`int8_bf16mix`) se queda en PSNR 21.95 dB y SSIM 0.9115 frente al BF16, con perdida perceptible en detalles finos y texto.
- Las variantes de menor tamano (`w4a8_mix`, `nvfp4_fp8mix`) no publican PSNR ni SSIM absolutos, solo una mejora relativa frente a una referencia externa, lo que dificulta comparar su calidad real.
- `nvfp4_fp8mix` y `mxfp8_bf16mix` dependen de tensor cores NVFP4 y MXFP8; en GPUs sin ese soporte el rendimiento o la compatibilidad pueden verse comprometidos.
- El repositorio ocupa 202.5 GB, lo que implica una descarga considerable incluso seleccionando una sola variante.
- El modelo es de noviembre de 2026 y cuenta con 0 descargas y 2 likes en el momento de redactar esta ficha; no hay validacion independiente de las metricas declaradas por el autor.
- La licencia MIT se hereda del modelo base, pero conviene verificar las condiciones de `inclusionAI/Ming-Image-0.2-Design` para uso comercial, ya que la model card de esta suite no las detalla.
- No se especifican idiomas soportados por el text encoder, por lo que el rendimiento con prompts en castellano no esta garantizado.
- El pipeline asume 12 pasos Euler Simple con `cfg=1.0` y `ModelSamplingFlux(1.15, 0.5)`; desviarse de esa configuracion puede degradar la calidad calibrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-FineQuant-ComfyUI
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web proporcionada.
