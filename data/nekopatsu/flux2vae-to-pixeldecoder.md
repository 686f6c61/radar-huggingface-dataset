# NekoPatsu/Flux2VAE-to-PixelDecoder

## Resumen

Flux2VAE-to-PixelDecoder es un conjunto de decodificadores de píxel ligeros publicados por NekoPatsu que sustituyen al VAE oficial `flux2-vae.safetensors` (336 MiB) en el proceso de decodificación de latentes a imagen. El repositorio agrupa seis variantes: decodificadores 1× base y 1× sharp, superresolución directa 2× y sus equivalentes en versión de fidelidad completa (FullPiD). Están pensados para modelos que comparten el espacio latente de FLUX.2 de 128 canales (32 canales empaquetados en bloques 2×2), como FLUX.2 Klein 4B/9B, MOSS-Image (Base, SFT y Turbo) y Mugen.

La propuesta técnica es reducir el consumo de VRAM en la decodificación final de `txt2img` hasta un 80 %, con pesos de entre 48 y 96 MiB que decodifican en FP16 estricto sin artefactos de mosaico (tiling). La variante `flux2_litepid_2x` decodifica directamente de latente 1024² a imagen 2048² en una sola pasada en 365 ms con 579 MB de VRAM pico, evitando un pase externo de ESRGAN; la variante `flux2_fullpid` opera como decodificador casi sin pérdida (64,3–66,0 dB frente a referencia FP32).

El interés inmediato para desarrolladores es práctico: permite ejecutar pipelines de FLUX.2 y MOSS-Image en GPU de consumo de 12 GB (validado en RTX 4070) con integración directa en ComfyUI y Forge Neo, manteniendo calidad medible con métricas PSNR sobre un conjunto de auditoría de 108 imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de píxel RMS96-R3 (variantes LitePiD) y FullPiD con `channels_last`; superresolución directa multi-profesor (direct 2×) |
| Parámetros totales | No disponible (pesos de 48,36 a 95,79 MiB por variante) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de lenguaje) |
| Tipos de cuantización | No disponible; el autor valida y recomienda FP16 estricto |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

Variantes incluidas en el repositorio:

| Archivo | Variante | Tamaño |
|---|---|---:|
| `flux2_litepid.safetensors` | 1× RMS96-R3 base | 48,36 MiB |
| `flux2_litepid_sharp.safetensors` | 1× RMS96-R3 + `sharp_refine=2` | 49,00 MiB |
| `flux2_litepid_2x.safetensors` | Direct 2× multi-profesor universal | 49,21 MiB |
| `flux2_fullpid.safetensors` | 1× sin pérdida (dec-only) | 94,66 MiB |
| `flux2_fullpid_sharp.safetensors` | 1× FullPiD + `sharp_refine=2` | 95,79 MiB |
| `flux2_fullpid_2x.safetensors` | Direct 2× FullPiD | 95,65 MiB |

## Arquitectura y entrenamiento

Los decodificadores LitePiD emplean un bloque de normalización RMS96-R3 que reemplaza el GroupNorm32 del decodificador oficial (NCHW) y operan en disposición `channels_last` para FullPiD. La variante `sharp_refine=2` aplica un refinador entrenado frente a un profesor FP32 `1x-SuperScale_RPLKSR_S` congelado y con el decodificador base congelado, de modo que el autor reporta cero desplazamiento de color o tono. Las variantes Direct 2× usan destilación con múltiples profesores enrutados por dominio por muestra: el 70 % de las muestras se toman de 1K→2K y el 30 % de 2K→4K; las imágenes fotorrealistas, cosplay, tejidos y fotografía se enrutan a `4xNomosWebPhoto_RealPLKSR` (70 %) y `4xPurePhoto-RealPLSKR` (30 %) con SSAA 2×, mientras que las de anime y 2D se enrutan a `2x-AnimeSharpV4_RCAN`.

El autor documenta una auditoría en FP16 estricto sobre 108 imágenes retenidas (84 imágenes generales bloqueadas de anime, foto, tejidos, rejilla, texto y MOSS real; 16 latentes reales no vistos de MOSS `z_dit`; y 8 fotos de cosplay/retrato de alta resolución fuera de muestra), con 0/108 valores NaN o Inf y un error de costura determinista inferior a 2,3e-6. No se especifican en la información disponible el número de tokens ni la composición detallada del dataset de entrenamiento.

## Capacidades

- Decodificación de latentes del espacio FLUX.2 (128 canales, 32 canales empaquetados 2×2) a imagen RGB.
- Sustitución directa del VAE oficial en `txt2img` sin cambios en el pipeline.
- Decodificación 1× con dos niveles de fidelidad: LitePiD (rápido, bajo consumo) y FullPiD (sin pérdida en FP16).
- Refinado de nitidez 1× mediante `sharp_refine=2` con preservación de color y tono.
- Superresolución directa 2× de latente 1024² a imagen 2048² en una sola pasada, sin pase ESRGAN externo.
- Enrutado automático por dominio entre profesores de anime/2D y fotorrealistas con un único juego de pesos.
- Compatibilidad con MOSS-Image (Base, SFT, Turbo) y modelos con espacio latente 32ch, incluido Mugen.
- Ejecución en FP16 estricto sin mosaicos ni costuras de tiling.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agente; no es un modelo multimodal conversacional.

## Casos de uso

- Generación de imágenes en GPU de consumo: sustituir el VAE oficial por `flux2_litepid_sharp` reduce la VRAM pico de decodificación de 2.286 MB a 452 MB (un 80,2 %), lo que permite completar pipelines FLUX.2 y MOSS-Image en tarjetas de 12 GB como la RTX 4070 validada por el autor.
- Superresolución integrada en un flujo de `txt2img`: `flux2_litepid_2x` decodifica latente 1024² directamente a 2048² en 365 ms con 579 MB pico, eliminando el pase ESRGAN externo y su latencia añadida.
- Producción en ComfyUI: los archivos safetensors se cargan como nodo de decodificación, con tags explícitos de comfyui y forge-neo en el repositorio, reduciendo el riesgo de OOM en lotes de varias imágenes.
- Flujos fotorrealistas y de retrato: la ruta de enrutado a profesores fotográficos (`4xNomosWebPhoto_RealPLKSR` y `4xPurePhoto-RealPLSKR`) mejora +4,74 dB en cosplay/retratos y +5,34 dB en fotos reales frente a bicúbica 2× con `flux2_litepid_2x`.
- Ilustración y anime: el peso universal enruta automáticamente a `2x-AnimeSharpV4_RCAN` y logra +6,62 dB (LitePiD) o +7,24 dB (FullPiD) frente a bicúbica 2× en el dominio anime.
- Preservación de fidelidad en pipelines de investigación: `flux2_fullpid` mantiene 64,3–66,0 dB frente a ground truth FP32 (matemáticamente sin pérdida en FP16), útil cuando se compara un checkpoint contra el VAE oficial.
- Despliegue en entornos con memoria limitada y sin tiling: la ausencia de costuras (`seam_err < 2,3e-6`) permite decodificar imágenes grandes con LitePiD 1× en 158,4 ms a 1024² usando 451 MB, lo que facilita la inferencia por lotes en memoria compartida.

## Benchmarks y rendimiento

Auditoría FP16 estricta en RTX 4070 12 GB, comparando frente al VAE oficial `flux2-vae.safetensors`:

| Variante | Tamaño | Latencia 1024² | VRAM pico | 2048² | Calidad FP16 |
|---|---:|---:|---:|---:|---:|
| VAE oficial (GroupNorm32) | 336,0 MiB | 285,5 ms | 2.286 MB | 7.600 ms / 8.838 MB | Referencia (BF16 ≈58,2 dB) |
| `flux2_litepid` 1× | 48,36 MiB | 158,4 ms (1,80×) | 451 MB (−80,3 %) | 832,5 ms / 1.642 MB | 33,27 dB (84 img) / 32,39 dB (MOSS real) |
| `flux2_litepid_sharp` 1× | 49,00 MiB | 188,7 ms (1,51×) | 452 MB (−80,2 %) | 997,5 ms / 1.643 MB | +4,20 dB vs 1×-SuperScale |
| `flux2_litepid_2x` direct 2× | 49,21 MiB | 365,2 ms (2048²) | 579 MB (−74,7 %) | Una pasada | +5,14 dB vs bicúbica 2× |
| `flux2_fullpid` 1× | 94,66 MiB | 264,7 ms (1,08×) | 1.393 MB (−39,1 %) | 1.339 ms / 5.272 MB | 64,3–66,0 dB vs FP32 GT |
| `flux2_fullpid_sharp` 1× | 95,79 MiB | 338,5 ms | 1.394 MB (−39,0 %) | 1.605 ms / 5.273 MB | +2,95 dB vs 1×-SuperScale |
| `flux2_fullpid_2x` direct 2× | 95,65 MiB | 471,1 ms (2048²) | 1.430 MB (−37,4 %) | Una pasada | +3,66 dB vs bicúbica 2× |

Superresolución directa 2× frente a bicúbica 2× (PSNR por dominio):

| Dominio (N) | `flux2_litepid_2x` | `flux2_fullpid_2x` |
|---|---:|---:|
| Anime (20) | 37,45 → 44,08 dB (+6,62) | 37,25 → 44,49 dB (+7,24) |
| MOSS `z_dit` no visto (16) | 33,52 → 39,03 dB (+5,50) | 34,06 → 37,28 dB (+3,22) |
| Fotos reales (20) | 33,49 → 38,83 dB (+5,34) | 33,29 → 36,51 dB (+3,22) |
| Cosplay / retratos (8) | 35,17 → 39,91 dB (+4,74) | 35,15 → 38,23 dB (+3,08) |
| Rejilla / encaje (20) | 29,26 → 33,89 dB (+4,63) | 29,24 → 31,95 dB (+2,70) |
| Telas / tejido (16) | 28,03 → 32,58 dB (+4,55) | 27,75 → 30,17 dB (+2,42) |
| MOSS real (4) | 31,67 → 35,88 dB (+4,21) | 32,54 → 34,66 dB (+2,12) |
| Tipografía / texto (4) | 29,62 → 31,60 dB (+1,98) | 29,83 → 32,01 dB (+2,18) |
| Global (108) | 32,55 → 37,69 dB (+5,14) | 32,55 → 36,21 dB (+3,66) |

Refinador 1× sharp frente a profesor `1x-SuperScale_RPLKSR_S` congelado:

| Dominio (N) | `litepid` → `litepid_sharp` | `fullpid` → `fullpid_sharp` |
|---|---:|---:|
| Cosplay / retratos (8) | 47,75 → 53,43 dB (+5,68) | 45,81 → 49,21 dB (+3,40) |
| MOSS `z_dit` no visto (16) | 46,99 → 52,28 dB (+5,29) | 43,99 → 47,60 dB (+3,60) |
| Fotos reales (20) | 46,75 → 52,95 dB (+6,20) | 44,28 → 48,72 dB (+4,43) |
| Rejilla / encaje (20) | 40,53 → 44,32 dB (+3,78) | 38,84 → 41,75 dB (+2,91) |
| Telas / tejido (16) | 39,76 → 43,49 dB (+3,73) | 37,82 → 40,84 dB (+3,02) |
| Anime (20) | 47,14 → 49,05 dB (+1,91) | 45,81 → 46,95 dB (+1,14) |
| Global (108) | 44,37 → 48,57 dB (+4,20) | 42,37 → 45,32 dB (+2,95) |

No se han publicado resultados de benchmarks estándar de generación de imagen (FID, CLIP score, etc.) en la información disponible; las métricas anteriores son PSNR interno de la auditoría del autor.

## Requisitos de hardware

- VRAM estimada en inferencia (datos del autor en RTX 4070 12 GB, FP16): `flux2_litepid` 451 MB a 1024² y 1.642 MB a 2048²; `flux2_litepid_sharp` 452 MB y 1.643 MB; `flux2_litepid_2x` 579 MB decodificando 2048²; `flux2_fullpid` 1.393 MB y 5.272 MB; `flux2_fullpid_2x` 1.430 MB.
- GPU recomendadas: RTX 4070 12 GB es la referencia validada por el autor. La reducción de hasta un 80 % de VRAM pico hace viables configuraciones de 12 GB; el VAE oficial declara riesgo de OOM a 2048² con 8.838 MB.
- Cabe en GPU de consumo: sí, con las variantes LitePiD (todas por debajo de 1 MB de pesos y 579 MB de VRAM pico como máximo en el peor caso medido). Las variantes FullPiD necesitan más VRAM (hasta 5.272 MB en 2048²) pero siguen siendo aptas para tarjetas de 12 GB.
- Despliegue: integración directa en ComfyUI y Forge Neo; el repositorio usa PyTorch y safetensors. No se mencionan vLLM, llama.cpp ni TGI (no aplica a decodificadores de imagen).
- Latencia y throughput medidos: 158,4 ms (litepid 1×) a 365,2 ms (litepid 2× 2048²); FullPiD de 264,7 ms a 471,1 ms. No se da throughput agregado para lotes mayores.

## Comparativa con modelos similares

| Modelo | Tamaño | Función | VRAM pico (2048²) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `flux2-vae.safetensors` (oficial) | 336,0 MiB | Decodificador VAE FLUX.2 | 8.838 MB | No disponible en la información | Oficial FLUX.2 |
| `flux2_litepid_2x` | 49,21 MiB | Direct 2× a 2048² | 579 MB | MIT | Este repo |
| `flux2_fullpid` | 94,66 MiB | 1× sin pérdida FP16 | 5.272 MB | MIT | Este repo |
| ESRGAN / RealPLKSR (profesores) | No disponible | Superresolución 4× separada | No disponible | No disponible | No forma parte del repo; se citan como profesores en la destilación |

No se dispone de datos de modelos comparables de la misma categoría (decodificadores de píxel específicos para latentes FLUX.2) fuera de los incluidos en este mismo repositorio.

## Limitaciones y advertencias

- Es un decodificador de latentes, no un modelo generativo completo: requiere FLUX.2 Klein o un modelo compatible con espacio latente FLUX.2 para generar la imagen.
- La calidad absoluta de `flux2_litepid` (33,27 dB en la auditoría global) es inferior a la de `flux2_fullpid` (64,3–66,0 dB frente a FP32 GT); el autor presenta LitePiD como intercambio entre calidad y VRAM, no como sustituto equivalente en fidelidad.
- El enrutado por dominio en las variantes Direct 2× usa heurísticas de clasificación; no se documentan fallos ni comportamiento fuera de los dominios auditados (anime, fotografía, tejidos, rejilla, tipografía, MOSS real).
- La ventana de auditoría es de 108 imágenes; no hay resultados con prompts arbitrarios más allá de los dominios citados.
- No se proporcionan parámetros de configuración (`sharp_refine`, rutas de carga) en la información disponible del README; deben consultarse en el repositorio.
- Licencia MIT, por tanto permisiva para uso comercial, con atribución de copyright e inclusión del texto de licencia.
- El título de la auditoría mention "0/108 NaN/Inf"; valores tan altos de PSNR en FullPiD son respecto a una referencia FP32 del propio decodificador, no una métrica de calidad perceptual.
- No se han publicado datos de sesgos, seguridad ni filtros de contenido; el comportamiento en producción depende del pipeline FLUX.2/MOSS-Image que lo invoque.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/NekoPatsu/Flux2VAE-to-PixelDecoder)
- [README en chino](./README_zh.md) (referenciado en el repositorio)
- No se han encontrado en la búsqueda otros enlaces (papers, blogs, demos o repos) adicionales.
