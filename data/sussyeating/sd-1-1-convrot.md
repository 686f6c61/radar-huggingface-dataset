# SUSSYEATING/SD-1.1-ConvRot

## Resumen

SD-1.1-ConvRot es una familia de checkpoints de Stable Diffusion 1.1 cuantizados en un único archivo safetensors (formato *diffusion-single-file*) para su carga directa en ComfyUI. Lo publica el usuario SUSSYEATING como derivado cuantizado de CompVis/stable-diffusion-v1-1, el modelo original de generación texto-imagen de 2022, y está pensado para reducir huella de memoria y disco sin cambiar el flujo de trabajo habitual de ComfyUI.

El repositorio ofrece tres niveles de cuantización ConvRot: INT8 `int8_tensorwise` (1,87 GB), INT6 `w6a8_int8` (1,82 GB) e INT4 `asym_w4a8_int8` (1,75 GB), frente a los 2,13 GB del FP16 original. Las capas Conv2d, el codificador de texto CLIP y el VAE se mantienen en FP16, de modo que el modelo sigue funcionando con los nodos estándar `Load Checkpoint` (ComfyUI >= v0.45.0) y los kernels nativos de `comfy-kitchen`.

Su relevancia es de tipo práctico: permite ejecutar Stable Diffusion 1.1 en GPUs con poca VRAM o en pipelines donde el espacio en disco importa, con datos de fidelidad medidos frente al FP16 de referencia (SSIM, PSNR, LPIPS y similitud coseno) en un conjunto de 10 casos evaluados sobre una RTX 5070 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusión latente con codificador de texto CLIP (base Stable Diffusion 1.1); cuantización ConvRot sobre pesos del U-Net |
| Parametros totales | no disponible en la model card (los checkpoints de SD 1.1 rondan los 860 M en el U-Net y ~123 M en el VAE, pero el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; la limitación real es la longitud de prompt del tokenizador CLIP, 77 tokens, no indicada en la card) |
| Tipos de cuantizacion | INT8 `int8_tensorwise`, INT6 `w6a8_int8`, INT4 `asym_w4a8_int8`; Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponibles (el codificador CLIP de SD 1.x está entrenado principalmente en inglés) |
| Licencia | creativeml-openrail-m (CreativeML Open RAIL-M) |
| Formato de pesos | safetensors de archivo único (`diffusion-single-file`) |
| Tamaño del repositorio | 5,4 GB |
| Pipeline | text-to-image |
| Descargas / likes | 561 descargas, 0 likes (a 1 de enero de 2027) |
| Fecha de creación / actualización | 14 de diciembre de 2026 / 31 de diciembre de 2026 |

## Arquitectura y entrenamiento

SD-1.1-ConvRot no entrena ningún modelo nuevo: cuantiza los pesos de CompVis/stable-diffusion-v1-1, un modelo de difusión latente en el que un U-Net (bloques ResNet y mecanismos de atención) genera latentes a partir de ruido y de embeddings del prompt producidos por un codificador de texto CLIP, y un VAE decodifica esos latentes a imagen. La cuantización emplea el esquema ConvRot en tres variantes: `int8_tensorwise` (INT8 por tensor), `w6a8_int8` (pesos a 6 bits con activaciones INT8) y `asym_w4a8_int8` (pesos asimétricos a 4 bits con activaciones INT8). Según la card, cada tier empaquetado es de ancho de bits estrictamente único, sin capas de respaldo INT8 mezcladas en los niveles menores.

Los pesos cuantizados afectan al U-Net; el codificador CLIP y el VAE permanecen en FP16, lo que concentra la pérdida de fidelidad en la generación y preserva la codificación y decodificación de texto e imagen. Los checkpoints se cargan con los kernels nativos de `comfy-kitchen` en ComfyUI desde la versión v0.45.0, sin nodos adicionales. El autor publica mientras tanto otros derivados idénticos para SD 1.2, 1.3, 1.4 y 1.5 (SD-1.2-ConvRot, SD-1.3-ConvRot, SD-1.4-ConvRot, SD-1.5-ConvRot), todos bajo la misma licencia.

## Capacidades

- Generación de imágenes texto-imagen (text-to-image), tal como indica el `pipeline_tag`.
- Conversión de imagen a imagen con el mismo checkpoint (la evaluación incluye 2 casos de photo I2I).
- Generación en resoluciones cuadradas de 512x512 y no cuadradas, incluyendo formatos apaisados 768x512 y verticales 512x768 (comprobados por la card con muestras visuales).
- Inferencia con 30 pasos y samplers `euler` / `normal`.
- Integración nativa en ComfyUI mediante el nodo `Load Checkpoint` (v0.45.0 o superior) y kernels `comfy-kitchen` en GPU CUDA.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multiturno: no es un modelo de lenguaje.
- Capacidad multilingüe: no documentada; la card no declara idiomas y el CLIP de SD 1.x está orientado a inglés.
- Sin modo "thinking", visión de entrada ni audio: es únicamente un generador de imágenes.

## Casos de uso

- Generación de ilustraciones en local con VRAM limitada: los tiers INT6 e INT4 reducen el checkpoint a 1,82 GB y 1,75 GB, lo que permite cargar SD 1.1 en GPUs de 6-8 GB con cuantización disponible para el VAE y los latentes.
- Prototipado rápido en ComfyUI: el flujo es el mismo que con el checkpoint FP16 (mismos nodos y resoluciones 512), por lo que se puede sustituir el archivo sin rehacer workflows, como muestra el `workflows/sd_1_1_t2i.json` incluido.
- Evaluación de cuantización en investigación: el repo publica métricas por tier (SSIM, PSNR, LPIPS, coseno) sobre 10 casos, lo que sirve como referencia reproducible para comparar esquemas ConvRot con otras técnicas.
- Generación de imágenes para entornos sin conectividad o air-gapped: un único archivo safetensors de 1,75-1,87 GB es fácil de distribuir y auditar en despliegues cerrados.
- Generación de fondos y assets de 768x512 o 512x768: la card muestra comparativas específicas en esos formatos, útiles para fondos de web o thumbnails sin recortar.
- Conversión imagen a imagen puntual (I2I, por ejemplo variado de una foto): la evaluación incluyó dos casos I2I y el checkpoint mantiene el VAE en FP16.
- Reducción de almacenamiento en flotas de ComfyUI: frente a los 2,13 GB del FP16, el tier INT4 ahorra un 18 % de disco por checkpoint, relevante si se replican varios modelos SD 1.x (1.1 a 1.5).

## Benchmarks y rendimiento

La card no publica benchmarks de calidad estándar (FID, CLIP Score, etc.). Publica métricas de fidelidad frente a FP16 de referencia y tiempos de inferencia medidos en RTX 5070 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I):

| Tier | Coseno (media / mín.) | SSIM (media / mín.) | PSNR (media / mín.) | LPIPS (media) | Tiempo/img en caliente |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,68 s |
| BF16 (referencia) | 0,99635 / 0,98665 | 0,96482 / 0,86396 | 33,60 / 23,74 dB | 0,0175 | 1,67 s |
| INT8 ConvRot | 0,99916 / 0,99781 | 0,98483 / 0,96963 | 35,23 / 28,59 dB | 0,0068 | 1,76 s |
| INT6 ConvRot | 0,99132 / 0,93987 | 0,91340 / 0,51769 | 29,23 / 16,14 dB | 0,0533 | 2,80 s |
| INT4 ConvRot | 0,98424 / 0,95985 | 0,82505 / 0,62032 / 0,67388 (mín.) | 22,88 / 18,30 dB | 0,0964 | 2,68 s |

Los datos indican que el tier INT8 es el único prácticamente indistinguible del FP16 y que, incluso frente a BF16, mejora en SSIM y PSNR; INT6 pierde fidelidad de forma notable (mínimo de SSIM 0,51769) y su tiempo de inferencia crece más del 60 %; INT4 degrada la calidad de forma clara (SSIM medio 0,82505) con el menor tamaño de archivo.

## Requisitos de hardware

- Los checkpoints ocupan 1,75 GB (INT4), 1,82 GB (INT6) y 1,87 GB (INT8), frente a 2,13 GB del FP16; el CLIP y el VAE, siempre en FP16, añaden unos cientos de MB adicionales.
- La evaluación del autor se hizo en una RTX 5070 de 12 GB; con este tamaño de archivo caben en GPUs consumer de 6-8 GB siempre que el VAE y los latentes se gestionen con margen (no se publican cifras exactas de VRAM pico).
- Requiere GPU CUDA: los kernels `comfy-kitchen` y los formatos INT6/INT4 no están documentados para CPU.
- Requiere ComfyUI >= v0.45.0 para la carga nativa con `Load Checkpoint`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no para este difusión).
- Latencia: 1,76 s/imagen (INT8), 2,80 s/imagen (INT6) y 2,68 s/imagen (INT4) en RTX 5070 12 GB, 30 pasos, frente a 1,68 s/imagen del FP16; throughput inverso aproximado de 0,57, 0,36 y 0,37 imágenes por segundo respectivamente.
- No hay cifras de latencia ni VRAM medidas para otras GPU (A100, H100, RTX 4090, etc.).

## Comparativa con modelos similares

| Modelo | Formato / tamaño | Cuantización | Según la info disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.1-ConvRot (INT8/INT6/INT4) | safetensors único, 1,75-1,87 GB | ConvRot `int8_tensorwise`, `w6a8_int8`, `asym_w4a8_int8` | Métricas de fidelidad frente a FP16 (SSIM, PSNR, LPIPS, coseno) en 10 casos | CreativeML Open RAIL-M | Hugging Face, ComfyUI nativo |
| CompVis/stable-diffusion-v1-1 (FP16) | ~2,13 GB FP16 / 4,27 GB FP32 | Sin cuantización | Línea base de referencia del repo | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.2-ConvRot | safetensors único | ConvRot (mismos tags del repo) | No detallado en esta ficha | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.3-ConvRot | safetensors único | ConvRot (mismos tags del repo) | No detallado en esta ficha | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.4-ConvRot | safetensors único | ConvRot (mismos tags del repo) | No detallado en esta ficha | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.5-ConvRot | safetensors único | ConvRot (mismos tags del repo) | No detallado en esta ficha | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de comparación con otras técnicas de cuantización (por ejemplo, formatos de 8, 6 y 4 bits de la comunidad de ComfyUI o Auto1111) en la información proporcionada.

## Limitaciones y advertencias

- Modelo antiguo: SD 1.1 es de 2022 y su calidad y fidelidad semántica están por debajo de modelos posteriores de la familia SD (1.5, SDXL, SD3); la cuantización reduce tamaño, no mejora calidad.
- En INT6 e INT4 la pérdida de fidelidad es apreciable: SSIM mínimo de 0,51769 en INT6 y SSIM medio de 0,82505 con PSNR medio de 22,88 dB en INT4; pueden aparecer artefactos y deterioro en detalles, texturas y manos.
- Los benchmarks de fidelidad son frente a la propia salida del FP16, no frente a datos reales; no hay FID ni evaluación de calidad humana publicada.
- Sesgos y alucinaciones visuales: no hay documentación específica de sesgos en esta card, pero el modelo hereda los sesgos conocidos de Stable Diffusion 1.x (estereotipos personas, incapacidad de texto legible) y puede generar contenido incoherente con el prompt.
- Idioma: el CLIP de SD 1.1 está entrenado principalmente en inglés; no hay datos de soporte multilingüe y la card no declara idiomas.
- Resolución: el modelo original está entrenado a 512x512; la evaluación de la card usa además 768x512 y 512x768, pero no documenta calidad a resoluciones mayores.
- Licencia: CreativeML Open RAIL-M impone restricciones de uso basadas en casos (Use-Based Restrictions, Attachment A). Cualquier redistribución debe incluir `LICENSE.md` y `NOTICE`; el uso comercial requiere revisar los términos.
- Requisito duro de GPU CUDA y ComfyUI >= v0.45.0; sin soporte documentado para CPU, llama.cpp, difusión en Auto1111, A1111-WebUI o TGI.
- SI el autor declara "sin capas de respaldo INT8 mezcladas", confírmalo en el archivo real antes de desplegar vendiéndolo como INT6/INT4 puro (esto no se puede verificar desde la model card).
- Tamaño del repo (5,4 GB) incluye comparaciones, métricas y workflows además de los tres safetensors; no es el tamaño de despliegue de un solo checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-1
- Derivados relacionados: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot, https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot, https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot, https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Licencia: `./LICENSE.md` en el repositorio
- Atribuciones: `./NOTICE` en el repositorio
- Workflow de ejemplo: `./workflows/sd_1_1_t2i.json` y `./workflows/sd_1_1_t2i.png`
- Métricas por tier: `./metrics/sd_v1_1_int8.json`, `./metrics/sd_v1_1_int6.json`, `./metrics/sd_v1_1_int4.json`
- Comparativas visuales: `./comparisons/sd_v1_1_p2_nature_4way.png`, `./comparisons/sd_v1_1_p3_macro_4way.png`, `./comparisons/sd_v1_1_p5_urban_4way.png`, `./comparisons/sd_v1_1_p6_wide_4way.png`, `./comparisons/sd_v1_1_p7_tall_4way.png`
