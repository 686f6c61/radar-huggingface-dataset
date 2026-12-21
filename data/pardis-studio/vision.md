# pardis-studio/vision

## Resumen

Pardis Studio Vision es un paquete de modelos de visión por computador pre-cuantizados y empaquetados en el formato propietario PRDS0001 (`.prds`) por Pardis Studio. Agrupa cuatro modelos derivados de proyectos open source: eliminación de fondo (`FeyNoBg`, basado en BiRefNet Swin-L), moderación de imágenes NSFW (`Marqo NSFW-384`, ViT-Tiny), y tres variantes de superresolución de Real-ESRGAN (AnimeVideo v3, General x4v3 y x4plus). El repositorio ocupa 4,4 GB e incluye múltiples niveles de cuantización por modelo, con arenas estáticas PLAN0001 embebidas y alineación de página para `mmap` de solo lectura.

La propuesta diferencial no es un modelo nuevo, sino un formato de contenedor optimizado para inferencia en CPU con paneles SIMD pre-empaquetados, verificación SHA-256 y una CLI (`pardis-studio`) que gestiona la descarga y ejecución. Cada subdirectorio mantiene su propia licencia y un `manifest.json` que enlaza con el repositorio upstream exacto y la revisión fijada. Es relevante para desarrolladores que necesitan pipelines de procesamiento de imagen (recorte, escalado, moderación) en entornos sin GPU, con requisitos de reproducibilidad y trazabilidad de licencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: BiRefNet Swin-L (FeyNoBg), ViT-Tiny (Marqo NSFW-384), SRVGGNetCompact y RRDBNet-23B (Real-ESRGAN) |
| Parámetros totales | No disponible (no se declara el recuento por submodelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen) |
| Tipos de cuantización | `b1`, `b2`, `q1`, `q2`, `q3`, `f32` (FeyNoBg); `bf16`, `fp32`, `q4_0`, `q8_0` (Marqo NSFW-384); `direct-f32`, `direct-q8`, `wino2x2-bf16`, `wino2x2-f32`, `wino4x4-bf16`, `wino4x4-f32` (Real-ESRGAN) |
| Idiomas soportados | No disponible (modelos de imagen, sin componente textual) |
| Licencia | `other` en el repositorio; licencias upstream: Apache-2.0 (FeyNoBg, Marqo NSFW-384) y BSD-3-Clause (Real-ESRGAN) |
| Formato de pesos | PRDS0001 (`.prds`), contenedor propietario con `mmap` alineado a 64 B y 4 KiB, paneles SIMD y arenas PLAN0001 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta y cuantiza builds derivados de modelos upstream. FeyNoBg emplea BiRefNet con backbone Swin-L para segmentación de primer plano; Marqo NSFW-384 es un ViT-Tiny de 384 px para clasificación de contenido; y las tres variantes de Real-ESRGAN cubren superresolución: AnimeVideo v3 (orientada a vídeo anime, 2x/3x/4x), General x4v3 (SRVGGNetCompact de 32 convoluciones) y x4plus (RRDBNet-23B, 4x). No se detallan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que son modelos de visión y el trabajo de Pardis Studio se centra en la cuantización y el empaquetado.

La innovación técnica está en el formato PRDS0001: lectura mediante `mmap` de solo lectura con alineación de página, paneles SIMD pre-empaquetados para ejecución en CPU, arenas estáticas PLAN0001 embebidas y verificación SHA-256 por fichero. Se aplican transformaciones como Winograd 2x2 y 4x4 en las variantes de Real-ESRGAN (`wino2x2-bf16`, `wino4x4-bf16`, etc.) para acelerar convoluciones en CPU. El proyecto aplica un "quality gate" que excluye cuantizaciones que degradan la calidad (por ejemplo, `q4-probe` en FeyNoBg o `wino4x4-bf16` en x4plus).

## Capacidades

- Eliminación de fondo (matting/segmentación de primer plano) con FeyNoBg, con métricas verificadas en CPU (GT MAE 0,01566 y bIoU 0,8522 en un conjunto de 462 imágenes de 6 dominios para `q2`).
- Superresolución 2x, 3x y 4x con Real-ESRGAN en tres variantes: anime/vídeo, general y x4plus de alta capacidad.
- Detección de contenido NSFW mediante clasificación de imágenes con Marqo NSFW-384.
- Inferencia en CPU con hilos configurables (`--threads`), sin requerir GPU.
- Ejecución mediante CLI `pardis-studio` (subcomando `rembg` documentado) y catálogo legible por máquina (`catalog.json`) para gestores de modelos.
- Verificación de integridad por SHA-256 y trazabilidad de la revisión upstream exacta mediante `manifest.json`.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingües (no aplican a modelos de imagen).

## Casos de uso

- Eliminación de fondo en catálogos de e-commerce: FeyNoBg `q2` (456 MiB) procesa imágenes en CPU y genera recortes con bIoU 0,8522, adecuado para lotes masivos en servidores sin GPU.
- Superresolución de vídeo anime: Real-ESRGAN AnimeVideo v3 en `wino2x2-bf16` (2,2 MiB) ofrece 57,89 dB PSNR frente a F32, pensado para reescalar 2x/3x/4x fotogramas de animación con calidad casi idéntica al modelo de referencia.
- Mejora de fotografías de baja resolución: Real-ESRGAN General x4v3 en `wino2x2-bf16` (4,2 MiB) con 54,58 dB PSNR / 0,9990 SSIM frente a F32, útil para pipelines de restauración de imágenes en CPU.
- Restauración de alta fidelidad: Real-ESRGAN x4plus en `wino2x2-bf16` (56,7 MiB) con 53,44 dB PSNR / 0,9987 SSIM y seam MAE 0,0000, para casos donde se requiere máxima calidad y coste computacional mayor.
- Moderación de contenido en plataformas UGC: Marqo NSFW-384 en `bf16` (11,2 MiB) alcanza 46,0 req/s en CPU (4x1 hilo HTTP, 32 MiB RSS) frente a 24,1 req/s de ONNX Runtime FP32, con 0/43 cambios de clasificación entre cuantizaciones.
- Procesamiento en dispositivos edge o contenedores ligeros: las variantes compactas (`marqo-nsfw-384-q4_0` de 4,3 MiB, `realesr-general-x4v3-direct-q8` de 1,4 MiB) permiten empaquetar los modelos en imágenes Docker mínimas o entornos sin aceleración.
- Auditoría y reproducibilidad de licencias: el `manifest.json` por submodelo enlaza con la revisión upstream exacta, útil en equipos que deben justificar el origen de cada peso en producción.

## Benchmarks y rendimiento

| Modelo / cuantización | Métrica | Resultado | Comparación |
|---|---|---|---|
| FeyNoBg `q2` (456 MiB) | GT MAE / bIoU | 0,01566 / 0,8522 | Suite de 462 imágenes, 6 dominios |
| FeyNoBg `q3` (406 MiB) | Latencia | 1.449 ms @ 16 hilos | — |
| Marqo NSFW-384 `bf16` | Throughput | 46,0 req/s | 24,1 req/s con ORT FP32 |
| Marqo NSFW-384 (4 cuantizaciones) | Cambios de clasificación | 0/43 | — |
| Real-ESRGAN AnimeVideo v3 `wino2x2-bf16` | PSNR / SSIM vs F32 | 57,89 dB / 0,9995 | — |
| Real-ESRGAN General x4v3 `wino2x2-bf16` | PSNR / SSIM vs F32 | 54,58 dB / 0,9990 | — |
| Real-ESRGAN x4plus `wino2x2-bf16` | PSNR / SSIM / seam MAE vs F32 | 53,44 dB / 0,9987 / 0,0000 | — |

## Requisitos de hardware

- VRAM: no aplica; el repositorio está orientado a inferencia en CPU (`cpu-inference` en los tags).
- Espacio en disco: 4,4 GB para el repositorio completo; los modelos individuales van desde 1,4 MiB (`realesr-general-x4v3-direct-q8`) hasta 1.002,8 MiB (`feynobg-f32`).
- GPU: no se documentan requisitos ni soporte GPU en la información disponible.
- Memoria RAM: Marqo NSFW-384 `bf16` reporta 32 MiB RSS en configuración 4x1 hilo HTTP.
- Despliegue: CLI `pardis-studio` (subcomando `rembg`), servidor HTTP mencionado en las pruebas de Marqo NSFW-384; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: FeyNoBg `q3` 1.449 ms con 16 hilos; Marqo NSFW-384 46,0 req/s en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pardis Studio Vision (FeyNoBg) | Eliminación de fondo | 406–1.003 MiB | PRDS0001 (`q1`–`q3`, `b1`, `b2`, `f32`) | Apache-2.0 upstream | HF `pardis-studio/vision` |
| BiRefNet (upstream FeyNoBg) | Eliminación de fondo | No disponible | Pesos originales | Apache-2.0 | HF `feyninc/FeyNobg` |
| Pardis Studio Vision (Marqo NSFW-384) | Moderación | 4,3–21,4 MiB | PRDS0001 (`q4_0`, `q8_0`, `bf16`, `fp32`) | Apache-2.0 upstream | HF `pardis-studio/vision` |
| Marqo NSFW-384 (upstream) | Moderación | No disponible | Pesos originales | Apache-2.0 | HF `Marqo/nsfw-image-detection-384` |
| Pardis Studio Vision (Real-ESRGAN) | Superresolución | 1,4–18,5 MiB (x4v3) / 2,2–9,4 MiB (anime) / 56,7 MiB (x4plus) | PRDS0001 (`wino*`, `direct-*`) | BSD-3-Clause upstream | HF `pardis-studio/vision` |
| Real-ESRGAN (upstream) | Superresolución | No disponible | Pesos originales | BSD-3-Clause | GitHub `xinntao/Real-ESRGAN` |

No se dispone de datos de benchmarks comparativos directos entre las builds PRDS0001 y los pesos originales de cada upstream más allá de las métricas frente a F32 reportadas en la model card.

## Limitaciones y advertencias

- La licencia del repositorio figura como `other`; aunque los upstream son Apache-2.0 y BSD-3-Clause, el uso comercial del formato PRDS0001 y de la CLI `pardis-studio` debe verificarse en cada `LICENSE` y `manifest.json` por submodelo.
- El formato PRDS0001 es propietario: la inferencia requiere la librería `pardis-studio`, por lo que no es directamente compatible con ONNX Runtime, PyTorch, TensorFlow ni otras herramientas estándar.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de dominio; las métricas reportadas provienen de conjuntos internos (462 imágenes en 6 dominios para FeyNoBg) y no de benchmarks públicos independientes.
- Algunas cuantizaciones fueron excluidas por el quality gate (`q4-probe` en FeyNoBg, `wino4x4-bf16` en x4plus), lo que indica que no todas las combinaciones de cuantización y transformación son viables.
- Los modelos de moderación NSFW pueden presentar falsos positivos o negativos en dominios no representados en su entrenamiento; no se documenta umbral de decisión ni calibración.
- No hay soporte declarado para GPU, lo que limita el throughput en cargas de alta concurrencia frente a alternativas aceleradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pardis-studio/vision
- Repositorio del motor: https://github.com/pardis-studio
- Catálogo legible por máquina: https://huggingface.co/pardis-studio/vision/blob/main/catalog.json
- Upstream FeyNoBg: https://huggingface.co/feyninc/FeyNobg
- Upstream Marqo NSFW-384: https://huggingface.co/Marqo/nsfw-image-detection-384
- Upstream Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
