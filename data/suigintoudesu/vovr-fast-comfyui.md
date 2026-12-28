# suigintoudesu/VOVR-Fast-ComfyUI

## Resumen

VOVR-Fast-ComfyUI es un paquete de empaquetado comunitario que adapta el modelo VOVR (VCLab-PolyU/VOVR), un sistema de restauracion y superresolucion de video y de imagen en un solo paso (*one-step*) de caracter exclusivamente visual, al formato nativo de ComfyUI. Lo publica el usuario suigintoudesu y su modelo base es VCLab-PolyU/VOVR; el paquete redistribuye checkpoints del DiT cuantizados en bf16, int8 convrot, mxfp8 y nvfp4 siguiendo la especificacion oficial `comfy_quant` de Comfy-Org, VAEs convertidos a safetensors y flujos de trabajo drag-and-drop con nodos estandar.

El objetivo es eliminar la dependencia de cargadores personalizados: los checkpoints se cargan con `UNETLoader`, `VAELoader`, `CLIPVisionLoader`, `VOVRConditioning`, un `KSampler` Euler de un solo paso (steps=1, cfg=1.0, euler, simple) y `VOVRDecode`, todos ellos nodos de ComfyUI core. La variante `int8_convrot` reduce el DiT de 2.63 GiB (bf16) a 1.34 GiB, lo que permite ejecutar restauracion de video en una GPU de 8 GB (RTX 5070 Laptop) con un pico de VRAM de 1.56 GiB.

Es relevante ahora porque demuestra que la cuantizacion con la especificacion `comfy_quant` mantiene calidad casi identica a la referencia FP32 (49.10 dB de PSNR medio en 30 casos frente a la referencia exacta) mientras reduce drásticamente el requisito de memoria y el tiempo por paso (0.110-0.146 s frente a los 12.686 s del FP32 en la misma GPU de 8 GB). El paquete no define un numero de parametros explícito y no publica una longitud de contexto ni idiomas, porque el modelo es de vision y no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con codificador de vision DINOv2 ViT-B/14 y VAEs (TAE-bi, LRDec, FC-VAE) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, sin entrada textual) |
| Tipos de cuantizacion | bf16, int8_convrot (int8 tensorwise + ConvRot, gs=256), mxfp8 (bloque 32), nvfp4 (Blackwell FP4) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (diT, VAEs y DINOv2) |

## Arquitectura y entrenamiento

VOVR es un modelo de difusion de una sola etapa orientado a restauracion de video e imagen. El componente principal es un DiT (diffusion transformer) con claves derivadas de Wan2.1; en el paquete se ofrecen versiones LoRA-folded con claves `img_emb.*` y sin `text_embedding`, lo que confirma el caracter exclusivamente visual del modelo. El codificador de imagen es DINOv2 ViT-B/14 (Archivo Apache-2.0 de `facebook/dinov2-base`), y la parte latente/decodificada usa tres codecs distintos: `TAE-bi` como codificador rapido, `LRDec` como decodificador condicionado por baja resolucion y `FC-VAE` como VAE completo de detalle Wan. Los checkpoints son variantes del DiT base acumuladas con LoRA y reformateadas para tres cargadores distintos (ComfyUI core, `smthemex/ComfyUI-VOVR` y `slmonker/ComfyUI-VOVR`).

No se publica informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion disponible. La innovacion tecnica documentada se centra en la cuantizacion: la conversion `int8_convrot` aplica cuantizacion tensorwise con ConvRot (gs=256) y la `mxfp8` usa bloques de 32 elementos, mientras que la `nvfp4` explota la FP4 de Blackwell. En el paquete se comprueba que estas variantes se pueden mantener con calidad alta (el `int8_convrot` obtiene 49.10 dB de PSNR medio frente a la referencia exacta en 30 casos).

## Capacidades

- Restauracion de video en un solo paso (sampling con steps=1 y cfg=1.0).
- Restauracion de imagen y superresolucion 2x y 4x con mosaico (tile 512, solape 128).
- Decodificacion condicionada por baja resolucion (LRDec) para acelerar el pipeline.
- Paseo (passthrough) de audio y FPS en el flujo de restauracion de video.
- Integracion con ComfyUI core sin cargadores personalizados (`UNETLoader`, `VAELoader`, `CLIPVisionLoader`, `VOVRConditioning`, `VOVRDecode`).
- Compatibilidad con `comfy_quant` (`bf16`, `int8_convrot`, `mxfp8`, `nvfp4`) y con los nodos de terceros `smthemex/ComfyUI-VOVR` y `slmonker/ComfyUI-VOVR`.
- Carga automatica de LoRA afinada en los checkpoints LoRA-folded.
- No se documenta tool calling, function calling, razonamiento multi-paso ni capacidades de audio generativo.

## Casos de uso

- Restauracion de video antiguo o archivo en archivos familiares: con los flujos `vovr_fast_video_restoration.json` y el paseo de FPS y audio integrado, el usuario puede arrastrar un clip a ComfyUI y obtener una version restaurada a 2x en pocos segundos por paso, manteniendo el audio sincronizado.
- Superresolucion 2x/4x de imagenes en un flujo de trabajo de impresion o publicacion: usar `vovr_fast_image_restoration.json` con `TAE-bi` y `LRDec` para procesar una imagen 512² y obtener 2x o 4x con mosaicos de 512 y solape 128, sin perder detalle de texto fino.
- Automatizacion de pipelines de produccion de contenido: como el `int8_convrot` cabe en 1.56 GiB de VRAM y hace un paso en 0.110-0.146 s, se puede incrustar como nodo de ComfyUI en una cola de trabajos para restaurar fotogramas de video o imagenes de catalogo a gran escala.
- Prototipado de investigacion en restauracion de imagenes: la comparativa entre `bf16`, `int8_convrot`, `mxfp8` y `nvfp4` publicada por el autor permite hacer estudios de cuantizacion con 30 casos y medir PSNR/SSIM frente a la referencia FP32 de 5.42 GiB.
- Restauracion en portatiles o estaciones con GPU de consumo (8 GB): el paquete `comfyui_core` valida un pico de VRAM de 2.80 GiB en bf16 y 1.56 GiB en int8_convrot, de modo que se puede ejecutar en una RTX 5070 Laptop u otras GPU de 8 GB.
- Integracion en aplicaciones de edicion fotografica y de video con ComfyUI como backend: como el formato es safetensors y la carga se hace con nodos core, se puede embeber el grafo generado en un servicio que acepte imagenes/cotizaciones y devuelva el resultado restaurado.
- Evaluacion de cuantizacion de DiT en Blackwell: los checkpoints `nvfp4` permiten probar la FP4 nativa de Blackwell (0.77 GiB de archivo, 0.99 GiB de pico) como alternativa a mxfp8 para despliegue en GPU de nueva generacion.

## Benchmarks y rendimiento

El autor publica una comparativa de 30 casos en una RTX 5070 Laptop de 8 GB (12 imagenes a 2x y 4x: retrato, anime, paisaje y texto fino; 6 clips de 17 fotogramas a 2x; semilla 0, `LRDec`, mosaico 512, solape 128). Las metricas comparan el RGB descomprimido contra el DiT oficial FP32 de 5.42 GiB en autocast BF16.

### Checkpoints `comfyui_core` (Comfy-Org `comfy_quant`)

| Ruta | Formato | Tamano | VRAM pico | `Grace_Hopper` 2x vs BF16 | `kodim01` 4x con mosaico vs BF16 | `akiyo` 17f 2x vs BF16 |
|---|---|---:|---:|---:|---:|---:|
| `comfyui_core/vovr_dit_g02_2k_bf16.safetensors` | BF16 canonico | 2.63 GiB | 2.80 GiB | referencia exacta | referencia exacta | referencia exacta |
| `comfyui_core/vovr_dit_g02_2k_int8_convrot.safetensors` | int8_tensorwise + ConvRot (gs=256) | 1.34 GiB | 1.56 GiB | 50.5 dB | 51.8 dB | 57.4 dB |
| `comfyui_core/vovr_dit_g02_2k_mxfp8.safetensors` | mxfp8 (bloque 32) | 1.37 GiB | 1.61 GiB | 42.5 dB | 44.5 dB | 50.5 dB |
| `comfyui_core/vovr_dit_g02_2k_nvfp4.safetensors` | nvfp4 (FP4 Blackwell) | 0.77 GiB | 0.99 GiB | 33.6 dB | 34.4 dB | 41.1 dB |

### Benchmark completo de 30 casos frente a FP32 oficial

| Ruta | Plugin destino | Estandar de cuantizacion | Tamano | VRAM pico (512²) | Paso 512² | PSNR medio 30 casos | Peor PSNR | SSIM medio |
|---|---|---|---:|---:|---:|---:|---:|---:|
| (referencia FP32 oficial) | `slmonker/ComfyUI-VOVR` | FP32 | 5.42 GiB | 5.80 GiB | 12.686 s* | referencia | referencia | 1.000000 |
| `comfyui_native/vovr_dit_g02_2k_int8_convrot.safetensors` | `smthemex/ComfyUI-VOVR` | `int8_tensorwise` + ConvRot (gs=256) | 1.35 GiB | 1.78 GiB | 0.110-0.146 s | 49.10 dB | 37.46 dB | 0.998593 |
| `comfyui_native/vovr_dit_g02_2k_bf16.safetensors` | `smthemex/ComfyUI-VOVR` | BF16 nativo (LoRA folded) | 2.65 GiB | 3.02 GiB | 0.157-0.165 s | 53.54 dB | 42.78 dB | 0.999301 |
| `slmonker_dropin/bf16/vovr_dit_g02_2k_ema.safetensors` | `slmonker/ComfyUI-VOVR` | BF16 nativo (LoRA unfolded) | 2.75 GiB | 3.10 GiB | 0.174 s | exacto (30/30) | exacto | 1.000000 |
| `slmonker_dropin/fp8_e4m3fn/vovr_dit_g02_2k_ema.safetensors` | `slmonker/ComfyUI-VOVR` | FP8 E4M3FN + LoRA BF16 | 1.45 GiB | 1.86 GiB | 0.200 s | 45.45 dB | 32.27 dB | 0.997293 |

*\*La model card trunca la nota al pie; se indica que en una GPU WDDM de 8 GB el checkpoint FP32 de 5.80 GiB agota la memoria, lo que explica la diferencia tampoco medida en condiciones equivalentes.*

### VAEs auxiliares

| Ruta | Rol | Tamano | Notas |
|---|---|---:|---|
| `vae/tae_bi_ema.safetensors` | Codificador rapido (`TAE-bi`) | 79.2 MiB | Recomendado para `VOVRConditioning` |
| `vae/lrdec_4k_ema.safetensors` | Decodificador condicionado por LR (`LRDec`) | 105.3 MiB | Decodificacion mas rapida; requiere `resized_images` -> `reference` en `VOVRDecode` |
| `vae/fcvae_ema.safetensors` | VAE Wan con Future-Cache | 483.4 MiB | Codificador/decodificador opcional de detalle completo (`reference` opcional) |

## Requisitos de hardware

- VRAM pico medida en una RTX 5070 Laptop de 8 GB: 0.99 GiB (nvfp4), 1.56-1.61 GiB (int8_convrot/mxfp8), 2.80-3.10 GiB (bf16 folded/unfolded) y 5.80 GiB para la referencia FP32.
- La ejecucion con `comfyui_core` int8_convrot cabe en cualquier GPU de 6-8 GB (RTX 3060, RTX 4060, RTX 5070 Laptop); la variante bf16 requiere GPUs de 4 GB o mas y la de FP32 de mas de 6 GB.
- El `nvfp4` requiere GPU Blackwell para aprovechar la FP4 nativa; en otras GPU se degrada o no es compatible.
- Opciones de despliegue: ComfyUI core con nodos estandar (`UNETLoader`, `VAELoader`, `CLIPVisionLoader`, `VOVRConditioning`, `KSampler` Euler de un paso, `VOVRDecode`), o los nodos `smthemex/ComfyUI-VOVR` y `slmonker/ComfyUI-VOVR`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: paso de 512² en 0.110-0.146 s con int8_convrot, 0.157-0.165 s con bf16 folded, 0.174 s con slmonker bf16 unfolded y 0.200 s con FP8 E4M3FN; la referencia FP32 tardo 12.686 s en la misma maquina de 8 GB WDDM.
- Flujos de trabajo: mosaico 512, solape 128; el flujo de video usa `TAE-bi` + `FC-VAE` o `LRDec`.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | VRAM pico | PSNR medio (mismo test) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| VOVR-Fast-ComfyUI int8_convrot | `int8_tensorwise` + ConvRot | 1.34-1.35 GiB | 1.56-1.78 GiB | 49.10 dB | MIT | Hugging Face (este repo) |
| VOVR-Fast-ComfyUI bf16 | BF16 (LoRA folded) | 2.63-2.65 GiB | 2.80-3.02 GiB | 53.54 dB | MIT | Hugging Face (este repo) |
| VOVR-Fast-ComfyUI nvfp4 | nvfp4 (Blackwell) | 0.77 GiB | 0.99 GiB | No disponible (solo 3 casos: 33.6-57.4 dB) | MIT | Hugging Face (este repo) |
| VOVR oficial VCLab-PolyU/VOVR | FP32 | 5.42 GiB | 5.80 GiB | Referencia exacta | MIT | Hugging Face (`VCLab-PolyU/VOVR`) |

No se dispone de comparativa frente a otras familias de modelos de restauracion de video (por ejemplo ESPCN, Real-ESRGAN o variantes Wan) en la informacion proporcionada.

## Limitaciones y advertencias

- No hay datos sobre sesgos, idioma ni rendimiento fuera de los 30 casos del autor; la evaluacion se limita a una RTX 5070 Laptop de 8 GB con semilla 0.
- Las cifras de PSNR/SSIM corresponden a comparaciones contra el propio DiT FP32 oficial, no contra video de referencia real, por lo que describen fidelidad de cuantizacion y no calidad absoluta de restauracion.
- El `int8_convrot` tiene un peor caso de 37.46 dB, muy por debajo de la media (49.10 dB) y del peor caso del bf16 (42.78 dB): puede producir artefactos en casos concretos, por ejemplo en escenas muy detalladas.
- El `nvfp4` con 33.6-41.1 dB en los tres casos de la comparativa es la variante mas agresiva: su uso en produccion deberia validarse caso por caso.
- La nota al pie de la tabla de FP32 esta truncada; el dato de 12.686 s podria no ser comparable directamente con los demas por la limitacion de memoria de 8 GB WDDM.
- El modelo depende de un codificador de vision externo (DINOv2 ViT-B/14 de `facebook/dinov2-base`) que hay que descargar y colocar manualmente en `ComfyUI/models/clip_vision/dinov2_vitb14.safetensors`.
- `LRDec` requiere una entrada `resized_images` -> `reference` en `VOVRDecode`; omitirla rompe el flujo.
- La cuantizacion nvfp4 depende de soporte Blackwell; puede no funcionar en GPU anteriores.
- La licencia MIT del paquete cubre los archivos distribuidos, pero el uso de DINOv2 queda sujeto a su propia licencia Apache-2.0.
- No hay garantia de soporte de ComfyUI core: el paquete remite a un PR abierto (Comfy-Org/ComfyUI#18678), por lo que las rutas `slmonker_dropin/` y `comfyui_core/` pueden requerir actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suigintoudesu/VOVR-Fast-ComfyUI
- Modelo base: https://huggingface.co/VCLab-PolyU/VOVR
- Modelo DINOv2 ViT-B/14: https://huggingface.co/facebook/dinov2-base
- PR de ComfyUI core: https://github.com/Comfy-Org/ComfyUI/pull/18678
- Nodo personalizado FireIce096/ComfyUI-VOVR-Fast: https://github.com/FireIce096/ComfyUI-VOVR-Fast
- Nodo smthemex/ComfyUI-VOVR: https://github.com/smthemex/ComfyUI-VOVR
- Nodo slmonker/ComfyUI-VOVR: https://github.com/slmonker/ComfyUI-VOVR
- Especificacion de cuantizacion ComfyUI: https://github.com/Comfy-Org/ComfyUI/blob/master/QUANTIZATION.md
- Flujo de restauracion de imagen: https://huggingface.co/suigintoudesu/VOVR-Fast-ComfyUI/blob/main/workflows/vovr_fast_image_restoration.json
- Flujo de restauracion de video: https://huggingface.co/suigintoudesu/VOVR-Fast-ComfyUI/blob/main/workflows/vovr_fast_video_restoration.json
