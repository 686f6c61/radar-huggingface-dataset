# PixivFE/ArtCNN

## Resumen

ArtCNN es una familia de modelos de superresolución (upscaling) basados en redes convolucionales, desarrollados por PixivFE y publicados bajo licencia MIT. A diferencia de los modelos generativos de imagen, ArtCNN no es un transformer ni un modelo de difusión: son CNN ligeras especializadas en reconstruir ilustraciones anime y digitales "limpias" (sin ruido, sin compresión JPEG) a escalas 2× y 4× nativas. El objetivo es ofrecer un upscaling de alta fidelidad con un coste computacional mínimo, apto para ejecutarse directamente en el navegador mediante WebGPU sin dependencias externas.

La relevancia técnica del proyecto reside en su filosofía de eficiencia extrema: el modelo más pequeño tiene solo 3.460 parámetros (6,7 KB en FP16) y el más grande de la gama de producción, 277.020 parámetros (540,5 KB). Todos los modelos publicados se sitúan estrictamente en la frontera de Pareto entre coste computacional, tamaño de pesos y métricas de calidad (PSNR, SSIM, LPIPS, DISTS). Esto lo convierte en una alternativa práctica para pipelines de restauración de imágenes en cliente, donde el ancho de banda y la latencia importan más que la capacidad generativa.

El repositorio incluye checkpoints en formato NumPy `.npz` (pesos plegados), bundles para navegador en JSON + binarios FP32/FP16, y checkpoints "teacher" de mayor tamaño usados para destilación. La inferencia está pensada para WebGPU con `shader-f16` o `f32`, con un fallback de CPU basado en `Float32Array`. No es un modelo de lenguaje: no procesa texto ni tiene capacidades de razonamiento, tool calling o generación de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (redes convolucionales densas y residuales con PixelShuffle) |
| Parámetros totales | Variable por checkpoint: 3.460 (C3F8 2×), 50.732 (C4F32 2×), 277.020 (R6F48 2×), 6.088 (C3F8 4×), 61.136 (C4F32 4×); teachers: 637.004 (R8F64 2×) y 657.776 (R8F64 4×) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantización | FP32 y FP16 (QAT en FP16); no se documentan GGUF ni INT8 |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.npz` (NumPy, checkpoints canónicos), `.bin` (FP32) y `.f16.bin` (FP16) para navegador, más manifiestos JSON de capas |

## Arquitectura y entrenamiento

La familia se divide en dos series. La **C-series** (`C3F8`, `C4F32`) usa una arquitectura densa: entrada RGB de 3 canales → `conv0` → N convoluciones 3×3 con PReLU por canal → fusión `mix_global + conv0` → capa de features (F → 3·scale²) → `PixelShuffle(scale)` más un skip RGB (Catmull-Rom para C3F8, bilineal para C4F32). La **R-series** (`R6F48` y los teachers `R8F64`) intercala bloques residuales (`conv3×3 → PReLU → conv3×3 + residual`) entre `conv0` y `mix_global`, con skip RGB bilineal. Los checkpoints publicados están "plegados": los bloques `FoldableECB` se colapsan en convoluciones 3×3 estándar, lo que reduce el coste en inferencia sin cambiar la función aprendida.

El entrenamiento se realizó en dos etapas con *weight souping* sobre 5.643 ilustraciones anime PNG sin pérdida y verificadas como nítidas, extraídas de `deepghs/danbooru2024-sfw`. Se aplicaron downscales multi-kernel limpios (AREA, BICUBIC, BILINEAR, LANCZOS-3), destilación desde los teachers `R8F64`, QAT en FP16 y una función de pérdida compuesta por Charbonnier L1, bordes Sobel, FFT 2D, SSIM y DISTS. La evaluación se hace sobre holdouts disjuntos por artista (121 imágenes v2 con 120 clústeres; 210 imágenes v3 con 210 clústeres, 70 por bucket de estilo).

## Capacidades

- Superresolución de imágenes 2× y 4× nativas para ilustraciones anime y digitales limpias.
- Upscaling en navegador mediante WebGPU con `shader-f16` o `f32`, sin dependencias externas.
- Fallback de inferencia en CPU con `Float32Array`.
- Procesamiento por tiles (por ejemplo `tileSize=256`) para imágenes grandes.
- Bundles preexportados con hashes SHA-256 en `catalog.json` para carga verificable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo: no crea contenido nuevo, solo reconstruye a partir de una entrada degradada.

## Casos de uso

- **Restauración de ilustraciones en el navegador**: un visor de arte o galería puede integrar el runtime WebGPU y escalar imágenes 2× o 4× en el cliente, sin enviar datos a un servidor y con bundles de entre 6,7 KB y 540,5 KB.
- **Miniaturas y previews de alta calidad**: generar versiones ampliadas de thumbnails de ilustraciones anime para pantallas de alta densidad (Retina, 4K) usando `C3F8 Clean` (8,5 ms por imagen 1024² en RDNA-2), manteniendo el coste por debajo de 10 ms.
- **Pipelines de publicación de arte digital**: como paso previo a la impresión o al reescalado para wallpapers, aplicar `R6F48 Clean` 2× (37,198 dB PSNR en v2) para recuperar detalle en imágenes que han pasado por downscales bicúbicos o Lanczos.
- **Archivos y preservación de colecciones**: escalar lotes de PNG sin pérdida de ilustraciones antiguas o de baja resolución con `C4F32 Clean 4x` (28,931 dB PSNR en v2), que supera al chained 2×→2× en calidad y usa menos MACs por píxel (60.768 frente a 252.000).
- **Aplicaciones web offline-first**: al no requerir backend ni GPU dedicada, el modelo puede empaquetarse en una PWA o extensión de navegador para upscaling local de imágenes en entornos con conectividad limitada.
- **Preprocesado para otros modelos de visión**: usar el upscaling 2× como etapa previa para modelos de detección, segmentación o estilización que se beneficien de una mayor resolución de entrada en ilustraciones.
- **Herramientas de edición ligera**: integrar en editores de imagen basados en canvas un botón de "mejorar resolución" con latencias de 8,5 a 22,7 ms por imagen 1024² según el checkpoint.

## Benchmarks y rendimiento

Evaluados sobre los holdouts lossless de `PixivFE/artcnn-clean-stills` (v2: 121 imágenes; v3: 210 imágenes), promediando downscales `area`, `bicubic` y `lanczos4`. Latencia GPU medida en imagen 1024×1024 con `tileSize=256` y `shader-f16` sobre AMD RDNA-2 en Chromium.

**Upscaling 2× limpio:**

| Modelo | Params | Bundle FP16 | MACs/px | 1024² GPU (f16) | v2 PSNR | v2 SSIM | v2 LPIPS | v2 DISTS | v3 PSNR | v3 DISTS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bilinear | — | — | — | — | 31,273 dB | 0,94392 | 0,10578 | 0,10984 | 31,491 dB | 0,10830 |
| Bicubic | — | — | — | — | 32,520 dB | 0,95292 | 0,08984 | 0,08813 | 32,746 dB | 0,08628 |
| Lanczos4 | — | — | — | — | 32,522 dB | 0,94911 | 0,09712 | 0,08527 | 32,754 dB | 0,08329 |
| C3F8 Clean | 3.460 | 6,7 KB | 3.384 | 8,5 ms | 35,085 dB | 0,96445 | 0,03034 | 0,03764 | 35,169 dB | 0,03670 |
| C4F32 Clean | 50.732 | 98,8 KB | 50.400 | 9,3 ms | 36,332 dB | 0,96915 | 0,02369 | 0,02884 | 36,276 dB | 0,02851 |
| R6F48 Clean | 277.020 | 540,5 KB | 276.048 | 22,7 ms | 37,198 dB | 0,97162 | 0,01872 | 0,02215 | 37,059 dB | 0,02208 |

**Upscaling 4× nativo:**

| Modelo | Params | Bundle FP16 | MACs/px | 1024² GPU (f16) | v2 PSNR | v2 SSIM | v2 LPIPS | v2 DISTS | v3 PSNR | v3 DISTS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bilinear | — | — | — | — | 26,422 dB | 0,86720 | 0,29690 | 0,22325 | 26,609 dB | 0,22129 |
| Bicubic | — | — | — | — | 26,544 dB | 0,86754 | 0,30265 | 0,21894 | 26,734 dB | 0,21674 |
| Lanczos4 | — | — | — | — | 26,414 dB | 0,85644 | 0,30905 | 0,22235 | 26,604 dB | 0,22006 |
| C3F8 Clean 4x | 6.088 | 11,8 KB | 5.976 | 15,7 ms | 27,778 dB | 0,89075 | 0,14850 | 0,15395 | 27,898 dB | 0,15152 |
| C4F32 Clean 4x | 61.136 | 119,2 KB | 60.768 | 17,3 ms | 28,931 dB | 0,90705 | 0,10627 | 0,10342 | 28,969 dB | 0,10354 |

En 4× también se reportan las variantes chained 2×→2×: C3F8 (27,600 dB v2), C4F32 (28,252 dB v2) y R6F48 (28,508 dB v2), con costes de 16.920, 252.000 y 1.380.240 MACs/px respectivamente.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el sentido tradicional; los pesos son de 6,7 KB a 540,5 KB en FP16, por lo que caben en cualquier GPU con WebGPU.
- **GPU recomendadas**: cualquier GPU integrada o dedicada con soporte WebGPU y `shader-f16`; las latencias reportadas son sobre AMD RDNA-2 en Chromium. GPU de escritorio (RTX 4090, A100, H100) no son necesarias y no se han publicado mediciones específicas para ellas.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo moderna e incluso en GPUs integradas; también hay fallback a CPU.
- **Opciones de despliegue**: runtime propio de PixivFE para WebGPU/CPU (`gitlab.com/pixivfe/ArtCNN`), con bundles JSON + `.bin` / `.f16.bin`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: 8,5 ms (C3F8 2×), 9,3 ms (C4F32 2×), 22,7 ms (R6F48 2×), 15,7 ms (C3F8 4×) y 17,3 ms (C4F32 4×) por imagen 1024×1024 en RDNA-2 con `tileSize=256` y `shader-f16`.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Escala | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ArtCNN C3F8 Clean | CNN densa | 3.460 | 2× | No aplica | MIT | Hugging Face + GitLab |
| ArtCNN R6F48 Clean | CNN residual | 277.020 | 2× | No aplica | MIT | Hugging Face + GitLab |
| ArtCNN C4F32 Clean 4x | CNN densa | 61.136 | 4× | No aplica | MIT | Hugging Face + GitLab |
| Real-ESRGAN / ESRGAN | GAN | No disponible en la información | 4× (típico) | No aplica | No disponible en la información | No disponible en la información |
| Waifu2x | CNN | No disponible en la información | 2× / 4× | No aplica | No disponible en la información | No disponible en la información |

No se han publicado en la información disponible comparativas directas contra Real-ESRGAN, Waifu2x u otros modelos de superresolución de anime; las referencias de la model card son únicamente interpolaciones clásicas (bilinear, bicubic, Lanczos4). Cualquier comparación con modelos generativos debe tener en cuenta que ArtCNN no alucina detalle: reconstruye, no inventa.

## Limitaciones y advertencias

- **Sesgo de dominio**: entrenado exclusivamente con ilustraciones anime y digitales limpias de Danbooru; el rendimiento en fotografías, arte con textura, imágenes ruidosas o con compresión JPEG no está evaluado y probablemente sea inferior.
- **No es generativo**: no recupera detalle que no exista en la entrada; en imágenes muy degradadas puede producir resultados conservadores frente a modelos GAN o de difusión.
- **Riesgo de artefactos**: al ser CNN con pérdidas centradas en fidelidad (PSNR, SSIM, DISTS), puede producir suavizado en zonas de alta frecuencia; no se documentan evaluaciones subjetivas (MOS) ni comparaciones perceptuales con GAN.
- **Licencia MIT**: permisiva para uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (`deepghs/danbooru2024-sfw` y `PixivFE/artcnn-clean-stills`) por si imponen restricciones adicionales sobre las imágenes de origen.
- **Dependencia de WebGPU**: el runtime óptimo requiere WebGPU con `shader-f16`; en navegadores sin soporte se recurre al fallback CPU, con latencias no publicadas.
- **Sin soporte de texto ni idiomas**: no es un modelo de lenguaje; las etiquetas de idioma de la model card no aplican.
- **Madurez**: repositorio con 0 descargas y 0 likes en el momento de la ficha; proyecto reciente (creado en diciembre de 2026) y sin validación independiente por la comunidad.
- **Formato de pesos específico**: los checkpoints `.npz` y bundles del runtime propio no son directamente compatibles con herramientas estándar de inferencia de imagen (Diffusers, ComfyUI, etc.) sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PixivFE/ArtCNN
- Código fuente, runtime WebGPU y pipeline de entrenamiento: https://gitlab.com/pixivfe/ArtCNN
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/PixivFE/artcnn-clean-stills
- Dataset base de ilustraciones: https://huggingface.co/datasets/deepghs/danbooru2024-sfw
- Licencia MIT: https://huggingface.co/PixivFE/ArtCNN/blob/main/LICENSE
