# NekoPatsu/Flux2VAE-to-PixelDecoder

## Resumen

Flux2VAE-to-PixelDecoder es una coleccion de decodificadores de pixel ligeros (fichas safetensors de entre 48 y 96 MiB) desarrollados por NekoPatsu para el espacio latente del VAE de FLUX.2, de 128 canales con empaquetado 2x2 de 32 canales. Sustituyen al VAE oficial `flux2-vae.safetensors` (336 MiB) durante la decodificacion en `txt2img` en modelos que comparten ese espacio latente, como FLUX.2 (Klein 4B y 9B), MOSS-Image (Base, SFT y Turbo) y Mugen.

El proyecto se orienta a la eficiencia en inferencia: segun las cifras publicadas por el autor en una RTX 4070 de 12 GB y en FP16 estricto, la variante base de 48,36 MiB reduce la VRAM pico un 80,3 % (de 2.286 MB a 451 MB) y decodifica 1024x1024 en 158,4 ms frente a 285,5 ms del VAE oficial. Hay dos familias: LitePiD (1x RMS96-R3, 48-49 MiB) y FullPiD (decodificador nativo sin perdida, 94-96 MiB), cada una con variantes base, `sharp`, y cabezales directos 2x (`smooth2x`, `anime2x`, `real2x`) que producen 2048x2048 en una sola pasada en 365-471 ms.

Su relevancia actual es de nicho pero практиica: elimina la necesidad de una segunda pasada ESRGAN en pipelines ComfyUI y Forge-Neo, permite ejecutar FLUX.2 y MOSS-Image en GPUs consumer de 12 GB sin tiling ni artefactos de costura. El repositorio se publico el 24 de diciembre de 2026, tiene licencia MIT y, en el momento de la consulta, contaba con 3 likes y 0 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional de pixeles (RMS96-R3 en LitePiD; decodificador nativo en FullPiD) para latentes del VAE de FLUX.2 (128 canales, 2x2-packed 32ch) |
| Parametros totales | No disponible (tamanos de fichero: 48,36-49,21 MiB en LitePiD; 94,66-95,79 MiB en FullPiD) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/decodificacion, no de lenguaje) |
| Tipos de cuantizacion | No disponible; el autor reporta inferencia verificada en FP16 estricto (PyTorch) |
| Idiomas soportados | No disponible (sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo en PyTorch, tamano total del repositorio 1,0 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura completa del modelo de vision, pero si la estructura de las variantes: LitePiD usa una pila `RMS96-R3` de una pasada para decodificar el latente FLUX.2 a imagen, y FullPiD es un decodificador nativo "dec-only" con `channels_last` definido por el autor como matematicamente sin perdida en FP16 (64,3-66,0 dB frente a referencia FP32). Las variantes `sharp` anaden un `sharp_refine=2` sobre la base.

Los cabezales directos 2x se entrenan con un unico profesor especializado y un bloqueo de color `blur33` (objetivo `clamp(tgt_raw - avg_pool33_reflect(tgt_raw - bicubic2x(rgb1_full)), -1, 1)`) con un calendario de `3.000 + 500N x 2` (70 % 1K a 2K / 30 % 2K a 4K, con al menos 65 % de retratos). Cada variante usa un profesor distinto: `remacri_extrasmoother` para `smooth2x` (proporcion 3D:2D 8:2), `2x-AnimeSharpV4_RCAN` para `anime2x` (2D:3D 9:1, con `curated-danbooru-2026` de 466 artistas y `niji`) y `4xNomos2_hq_drct-l` con `s4x=0.20` de pre-SSAA y `blur33` para `real2x` (3D:2D 8:2). No se detalla la composicion completa de los datasets de entrenamiento ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables, por otra parte, a un decodificador).

## Capacidades

- Decodificacion de latentes del VAE de FLUX.2 (128 canales, 2x2-packed 32ch) a imagenes RGB, como sustituto directo del VAE oficial.
- Superresolucion directa 2x en una sola pasada (1/2 a 1/1 a 2/1) de 1024x1024 a 2048x2048 con los cabezales `smooth2x`, `anime2x` y `real2x`.
- Variante `sharp` con refinado adicional (`sharp_refine=2`) orientada a retratos y detalle fino.
- Variante FullPiD de decodificacion nativa sin perdida en FP16 (64,3-66,0 dB frente a la referencia FP32).
- Compatibilidad con los latentes de FLUX.2 (Klein 4B / 9B), MOSS-Image (Base / SFT / Turbo) y Mugen (`32ch` de soporte automatico).
- Integracion declarada con pipelines ComfyUI y Forge-Neo.
- Sin capacidades de texto, vision general, tool calling, agentes ni multilingues; es un componente de decodificacion de imagen, no un modelo multimodal completo.

## Casos de uso

- Generacion de imagenes con FLUX.2 en GPUs de 12 GB: sustituir el VAE oficial por `flux2_litepid.safetensors` libera mas de 1,8 GB de VRAM pico durante la decodificacion, lo que permite mantener modelos Klein 4B o MOSS-Image en FP16 sin recurrir a tiling.
- Flujos de ComfyUI y Forge-Neo: los pesos son intercambiables en el nodo de decodificacion y eliminan la segunda pasada ESRGAN, reduciendo el tiempo total y la complejidad del grafo.
- Superresolucion de retratos 1024 a 2048 sin artefactos de piel: `smooth2x` (LitePiD) esta disenado para suprimir textura tipo "piel de serpiente" y mantener la calibracion de color; FullPiD `smooth2x` reporta 41,47 dB frente a bicubica y 44,57 dB en retratos 3D.
- Escalado de ilustracion anime y estilizada: `anime2x` (FullPiD) obtiene 41,02 dB de media y 49,79 dB en el dominio anime, con ColorMAE de 0,047/255, adecuado para lotes de fan-art y 2,5D.
- Renderizado de arquitectura y detalle realista: `real2x` (FullPiD) alcanza 38,29 dB y 47,77 dB en retratos 2K nativos, orientado a pelo, ojos, follaje y fachadas.
- Produccion de lotes en servidores con poca VRAM: la reduccion del 74,7 % de VRAM en decodificacion a 2048 (579 MB frente a 8.838 MB del VAE oficial) facilita servir peticiones concurrentes en GPUs de gama media.
- Validacion de pipelines de MOSS-Image: el autor reporta `seam_err = 0` y 0 NaN en 108 imagenes de prueba, lo que permite integrarlo como paso de salida en despliegues de MOSS-Image Turbo.
- Archivado de alta fidelidad: FullPiD como decodificador sin perdida (64,3-66,0 dB) para obtener imagenes de referencia cuando no se quiere re-decodificar con el VAE oficial.

## Benchmarks y rendimiento

Datos publicados por el autor, RTX 4070 12 GB, PyTorch FP16 estricto. No hay resultados de MMLU, HumanEval ni GSM8K (no aplicables). Las cifras de "Quality" se expresan como PSNR frente a la referencia indicada por el autor; no se publican los metros en la informacion disponible.

| Fichero | Tamano | Latencia 1024² | VRAM pico | 2048² nativo | Calidad (FP16) |
|---|---:|---:|---:|---:|---|
| `flux2-vae.safetensors` oficial (referencia) | 336,0 MiB | 285,5 ms | 2.286 MB (+170 MB encoder) | 7.600 ms / 8.838 MB | Referencia (BF16: aprox. 58,2 dB) |
| `flux2_litepid.safetensors` | 48,36 MiB | 158,4 ms (1,80x) | 451 MB (-80,3 %) | 832,5 ms / 1.642 MB | 33,27 dB (84 imagenes) / 32,39 dB (MOSS `z_dit`, seam_err = 0) |
| `flux2_litepid_sharp.safetensors` | 49,00 MiB | 188,7 ms (1,51x) | 452 MB (-80,2 %) | 997,5 ms / 1.643 MB | +4,20 dB vs 1x-SuperScale (+5,68 dB retratos, +5,29 dB MOSS, 0/108 NaN) |
| `flux2_litepid_smooth2x.safetensors` | 49,21 MiB | 365,2 ms (2048²) | 579 MB (-74,7 %) | pasada unica | 32,10 dB (+1,80 dB vs Lite Bicubic, seam_err = 0,0022) |
| `flux2_litepid_anime2x.safetensors` | 49,21 MiB | 365,2 ms (2048²) | 579 MB (-74,7 %) | pasada unica | 31,76 dB (+1,07 dB vs Lite Bicubic, seam_err = 0,0020) |
| `flux2_litepid_real2x.safetensors` | 49,21 MiB | 365,2 ms (2048²) | 579 MB (-74,7 %) | pasada unica | 30,83 dB (+1,40 dB vs Lite Bicubic, seam_err = 0,0000) |
| `flux2_fullpid.safetensors` | 94,66 MiB | 264,7 ms (1,08x) | 1.393 MB (-39,1 %) | 1.339 ms / 5.272 MB | 64,3-66,0 dB vs FP32 GT |
| `flux2_fullpid_sharp.safetensors` | 95,79 MiB | 338,5 ms | 1.394 MB (-39,0 %) | 1.605 ms / 5.273 MB | +2,95 dB vs 1x-SuperScale (+3,60 dB MOSS, +3,40 dB retratos, 0/108 NaN) |
| `flux2_fullpid_smooth2x.safetensors` | 95,65 MiB | 471,1 ms (2048²) | 1.430 MB (-37,4 %) | pasada unica | 41,47 dB (+6,95 dB vs Bicubic, ColorMAE 0,308/255, retrato 3D 44,57 dB) |
| `flux2_fullpid_anime2x.safetensors` | 95,65 MiB | 471,1 ms (2048²) | 1.430 MB (-37,4 %) | pasada unica | 41,02 dB (+4,35 dB vs Bicubic, ColorMAE 0,047/255, anime 49,79 dB) |
| `flux2_fullpid_real2x.safetensors` | 95,65 MiB | 471,1 ms (2048²) | 1.430 MB (-37,4 %) | pasada unica | 38,29 dB (+4,11 dB vs Bicubic, ColorMAE 0,058/255, retrato 2K 47,77 dB) |

El autor reporta ademas un conjunto de auditoria de 48 imagenes en 7 dominios (las cifras detalladas de esa tabla estan truncadas en la model card disponible).

## Requisitos de hardware

- VRAM de inferencia segun la tabla del autor: 451-452 MB pico en decodificacion 1024² con LitePiD, 579 MB en los cabezales directos 2x LitePiD, 1.393-1.430 MB con FullPiD y 2.286 MB con el VAE oficial.
- En decodificacion 2048²: 1.642-1.643 MB (LitePiD base y sharp), 5.272-5.273 MB (FullPiD base y sharp) y 8.838 MB (VAE oficial, con riesgo de OOM).
- GPUs recomendadas: RTX 4070 de 12 GB es la plataforma de referencia del autor; cualquier GPU con 2 GB o mas de VRAM libre puede ejecutar LitePiD, y 1,5 GB para los 2x directos. No se publican requisitos para A100, H100 ni RTX 4090, pero por los requerimientos de VRAM caben con margen amplio.
- Cabe en GPUs consumer (RTX 30xx/40xx de 8 GB o mas) siempre que el modelo generador principal deje libres 0,6-1,5 GB.
- Opciones de despliegue: el autor menciona ComfyUI y Forge-Neo; los ficheros son safetensors en PyTorch, por lo que su uso habitual es como modulo de decodificacion en esos pipelines. No hay conversion a GGUF, llama.cpp, vLLM ni TGI documentada.
- Latencia y throughput estimados: 158,4-188,7 ms para 1024² (LitePiD) y 264,7-338,5 ms (FullPiD); 365,2 ms (LitePiD) y 471,1 ms (FullPiD) para 2048², medidos en una RTX 4070.

## Comparativa con modelos similares

| Modelo | Tamano | Funcion | VRAM pico (1024²) | Calidad (PSNR) | Latencia 2048² | Licencia |
|---|---:|---|---:|---:|---:|---|
| `flux2-vae.safetensors` oficial | 336,0 MiB | Decodificacion de referencia | 2.286 MB | Aprox. 58,2 dB (BF16) | 7.600 ms | No disponible |
| `flux2_litepid.safetensors` | 48,36 MiB | Decodificacion ligera | 451 MB | 33,27 dB | 832,5 ms | MIT |
| `flux2_litepid_smooth2x.safetensors` | 49,21 MiB | Decodificacion + 2x | 579 MB (2048²) | 32,10 dB | 365,2 ms | MIT |
| `flux2_fullpid.safetensors` | 94,66 MiB | Decodificacion sin perdida | 1.393 MB | 64,3-66,0 dB | 1.339 ms | MIT |
| `flux2_fullpid_smooth2x.safetensors` | 95,65 MiB | Decodificacion + 2x FullPiD | 1.430 MB (2048²) | 41,47 dB | 471,1 ms | MIT |

Alternativas externas a este repositorio: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos ni sesgos de dominio; los modelos solo generan imagen, por lo que no aplican sesgos linguisticos.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero los cabezales 2x pueden introducir detalles inventados (pelo, textura, lineas) al superresolver; el autor reporta 0/108 NaN en las variantes `sharp`, sin garantia general.
- La calidad PSNR de las variantes LitePiD (30-33 dB) es sustancialmente inferior a la del VAE oficial (aprox. 58 dB); el objetivo es el ahorro de VRAM y latencia, no la fidelidad maxima. Para reconstruccion sin perdida hay que usar FullPiD.
- Los cabezales 2x solo producen un factor exacto de 2x y requieren el latente de una pasada previa a 1024; no son un escalador generico para otras resoluciones o modelos.
- Compatibilidad limitada a latentes del espacio FLUX.2 (128 canales 2x2-packed 32ch); no funciona con otros VAE sin conversion.
- Licencia MIT: uso comercial permitido, sin restricciones adicionales documentadas en la model card disponible.
- Repositorio muy reciente (creado el 24 de diciembre de 2026) y con 0 descargas publicas en el momento de la consulta, lo que implica falta de validacion independiente.
- No hay despliegue documentado fuera de ComfyUI y Forge-Neo (sin GGUF, vLLM ni TGI); no se publica informacion sobre FP8, INT8 ni otras cuantizaciones.
- Existen parametros del entrenamiento (`s4x=0.20`, calendario `3.000 + 500N x 2`, proporcion 3D:2D) sin explicacion completa en la informacion disponible; quien vaya a reproducir el entrenamiento necesitara el codigo, que no se enlaza en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Flux2VAE-to-PixelDecoder
- README en chino: https://huggingface.co/NekoPatsu/Flux2VAE-to-PixelDecoder/blob/main/README_zh.md
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo ni demos.
