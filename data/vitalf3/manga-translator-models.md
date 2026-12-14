# vitalf3/manga-translator-models

## Resumen

`vitalf3/manga-translator-models` es un repositorio de pesos ONNX que actúa como espejo de distribución para el motor en Rust de la aplicación [manga-translator](https://github.com/vitorandreazza/manga-translator). No se trata de un modelo generativo único, sino de un paquete de artefactos de inferencia que cubren tres etapas del pipeline de traducción de manga: detección de texto (ComicTextDetector), reconocimiento óptico de caracteres japonés (manga-ocr, exportado como grafo ONNX con caché KV dividida en cross-attention y step) e inpainting para eliminar el texto original (LaMa, big-lama). El repositorio incluye además la fuente Noto Sans CJK Bold como fallback tipográfico para el rotulado del texto traducido.

El autor del repositorio es vitalf3, que actúa como empaquetador y distribuidor de pesos originales de terceros, no como entrenador. Los modelos subyacentes proceden de proyectos consolidados: dmMaze/comic-text-detector (detector), kha-white/manga-ocr-base (OCR) y advimman/lama (inpainting). La relevancia actual radica en que el motor Rust fija cada fichero por URL con commit, sha256 y tamaño en un manifiesto compilado, de modo que el repositorio funciona como un registro inmutable de artefactos verificables, con variantes fp32 y fp16 para reducir el pico de VRAM.

El tamaño total del repositorio es de 1,1 GB. No hay información sobre parámetros totales, longitud de contexto ni idiomas soportados más allá del enfoque específico en texto japonés de manga. La licencia es mixta: GPL-3.0 para el detector, Apache-2.0 para manga-ocr y LaMa, y OFL-1.1 para la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX con tres componentes: detector de texto (ComicTextDetector), OCR (manga-ocr, ViT encoder + decoder con caché KV dividida) e inpainting (LaMa, FFCResNetGenerator con DFT por matmul) |
| Parametros totales | no disponible (repositorio de artefactos, no un único modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y fp16 (conversión `convert_float_to_float16` con `keep_io_types=True`); no se documentan GGUF, int8 ni otras |
| Idiomas soportados | japonés (OCR de manga); no se documenta soporte multilingüe adicional |
| Licencia | mixta: GPL-3.0 (detector), Apache-2.0 (manga-ocr, LaMa), OFL-1.1 (fuente Noto Sans CJK) |
| Formato de pesos | ONNX (`.onnx`), vocabulario `.txt` y fuente `.ttc` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos; exporta y empaqueta pesos ya entrenados. El detector `comictextdetector.pt.onnx` es un espejo byte a byte del release `beta-0.3` de zyddnys/manga-image-translator, a su vez exportación ONNX de dmMaze/comic-text-detector. El OCR procede de kha-white/manga-ocr-base en la revisión `aa6573bd10b0d446cbf622e29c3e084914df9741`, exportado mediante `scripts/export/export_kv.py` en el commit `497e3d8` del motor, con una división personalizada de la caché KV en dos grafos: `cross.onnx` (K/V de cross-attention) y `step_reorder.onnx` (paso del decoder con caché KV y reordenamiento de beam). El encoder ViT se exporta por separado como `encoder.onnx`.

El inpainting usa LaMa (big-lama) exportado desde `big-lama.pt` mediante `scripts/export/export_mat.py`, cargando estrictamente en el `FFCResNetGenerator` de advimman/lama con la `FourierUnit` sustituida por una DFT implementada como matmul. El grafo admite altura y anchura dinámicas en múltiplos de 8. Las variantes fp16 se generan con onnxconverter-common 1.16.0; en LaMa se pliegan las estadísticas de BatchNorm en escala y desplazamiento, las activaciones ocultas se escalan por 2^-10 (exacto) y el cuerpo del generador corre en fp16 hasta la última convolución, mientras que la sigmoide y el compuesto final permanecen en fp32. El encoder de manga-ocr se mantuvo en fp32 hasta el issue #174 del motor, momento en que se añadió `encoder_fp16.onnx` como conversión directa, aceptando que cambian 3 de 733 textos del corpus a cambio de 236 MiB menos de pico de VRAM y 172 MB menos de descarga.

La validación se realiza mediante una suite de paridad del motor: el texto OCR es exacto en las 94 páginas del corpus (y en los 733 bloques con los ficheros fp16, antes del encoder #174), y el LaMa fp32 queda dentro del umbral R4 de píxel en los execution providers CUDA y CPU. El LaMa fp16 no presenta desbordamiento en los 442 recortes del corpus y cada recorte alcanza al menos 44 dB de PSNR frente a fp32.

## Capacidades

- Detección de regiones de texto en páginas de manga mediante ComicTextDetector.
- Reconocimiento OCR de texto japonés en bocadillos y rótulos de manga mediante manga-ocr.
- Decodificación con beam search y caché KV optimizada para el paso autoregresivo del OCR.
- Inpainting de las regiones de texto detectadas para eliminar el texto original antes de rotular la traducción, con LaMa y dimensiones dinámicas.
- Rotulado tipográfico con fallback a Noto Sans CJK Bold cuando la fuente de lettering embebida en el motor no cubre el bloque de texto.
- Ejecución en CPU y CUDA a través de los execution providers de ONNX Runtime.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking; el alcance es específico del pipeline de traducción de manga.

## Casos de uso

- Traducción automática de manga en producción: el pipeline completo (detección, OCR, inpainting y rotulado) se integra en el motor Rust de manga-translator, que descarga estos pesos en la primera ejecución y los verifica por sha256 y tamaño, garantizando reproducibilidad en cada despliegue.
- Escaneo y digitalización de archivos de manga: el detector y el OCR permiten extraer el texto japonés de páginas escaneadas para su indexación, búsqueda o subtitulado, sin necesidad de infraestructura GPU dedicada si se ejecuta en CPU.
- Localización de capítulos completos: el inpainting de LaMa elimina el texto original de los bocadillos y el motor superpone la traducción con la fuente Noto Sans CJK, reduciendo el trabajo manual de retoque.
- Integración en herramientas de edición de cómics: los grafos ONNX pueden invocarse desde cualquier runtime compatible (ONNX Runtime, tract, etc.) para construir editores que detecten y sustituyan texto de forma interactiva.
- Despliegue en entornos con VRAM limitada: las variantes fp16 reducen el pico de VRAM en 236 MiB (encoder) y el tamaño de descarga en 172 MB, lo que permite ejecutar el pipeline en GPUs de consumo y en portátiles.
- Verificación de integridad en pipelines CI/CD: el manifiesto compilado con URL fijada por commit, sha256 y tamaño permite auditar que los artefactos desplegados son exactamente los esperados, útil para builds reproducibles.
- Investigación en OCR japonés: los grafos exportados y la suite de paridad documentada sirven como referencia para comparar exportaciones ONNX frente al pipeline PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta métricas de paridad interna: texto OCR exacto en 94 páginas del corpus (733 bloques con fp16 antes del encoder #174), LaMa fp32 dentro del umbral R4 de píxel en CUDA y CPU, y LaMa fp16 con al menos 44 dB de PSNR frente a fp32 en 442 recortes, sin desbordamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; la model card cuantifica una reducción de 236 MiB de pico de VRAM al usar `encoder_fp16.onnx` frente a `encoder.onnx`.
- Tamaño de descarga: 1,1 GB para el repositorio completo; los ficheros fp32 suman aproximadamente 344 MB (encoder), 108 MB (step_reorder), 9 MB (cross) y 208 MB (LaMa), mientras que los fp16 suman aproximadamente 173 MB, 54 MB, 5 MB y 106 MB respectivamente.
- GPU recomendadas: no se especifican modelos concretos; el pipeline funciona en CPU y CUDA mediante ONNX Runtime. Por el tamaño de los grafos, cabe en GPUs de consumo con suficiente memoria libre, aunque no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, según los tamaños de fichero indicados, aunque no se detalla el mínimo exacto.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA) a través del motor manga-translator; cualquier runtime compatible con ONNX debería poder cargar los grafos, aunque solo se valida la paridad en el motor y sus execution providers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vitalf3/manga-translator-models | Pipeline ONNX (detector + OCR + inpainting) | no disponible | no disponible | mixta (GPL-3.0, Apache-2.0, OFL-1.1) | Hugging Face |
| kha-white/manga-ocr-base | OCR japonés (PyTorch) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| dmMaze/comic-text-detector | Detector de texto en cómics | no disponible | no disponible | GPL-3.0 | GitHub |
| advimman/lama (big-lama) | Inpainting | no disponible | no disponible | Apache-2.0 | GitHub |

La diferencia principal frente a los modelos originales es el formato: este repositorio ofrece exportaciones ONNX con caché KV dividida, variantes fp16 y verificación por sha256, mientras que los originales se distribuyen en PyTorch. No se dispone de datos de rendimiento comparativos entre ambas distribuciones más allá de las métricas de paridad citadas.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor; es un espejo de pesos de terceros, por lo que los sesgos y limitaciones son los de los modelos originales (manga-ocr, ComicTextDetector, LaMa).
- El OCR está especializado en japonés de manga; no se documenta soporte para otros idiomas ni para texto fuera de ese dominio.
- Riesgo de alucinación y errores de OCR en tipografías estilizadas, texto vertical, furigana o rótulos pequeños; la model card solo reporta paridad frente al pipeline PyTorch, no precisión absoluta frente a ground truth.
- La licencia es mixta y el detector es GPL-3.0, lo que impone obligaciones de copyleft si se redistribuye o se integra en productos derivados; es necesario revisar `LICENSE.md` antes de uso comercial.
- Los ficheros se declaran inmutables y fijados por commit; una nueva exportación recibe un nombre nuevo, de modo que los motores antiguos siguen apuntando a los fp32 originales (commit `5b2793b`), lo que puede generar confusión sobre qué variante se está usando.
- La conversión fp16 del encoder cambia 3 de 733 textos del corpus, aceptada por el propietario; en aplicaciones donde la exactitud del OCR sea crítica conviene validar con el corpus propio.
- No se documentan requisitos mínimos de hardware, latencia ni throughput, lo que dificulta el dimensionamiento previo de despliegues en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy baja y poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vitalf3/manga-translator-models
- Motor manga-translator: https://github.com/vitorandreazza/manga-translator
- manga-ocr-base: https://huggingface.co/kha-white/manga-ocr-base
- manga-image-translator: https://github.com/zyddnys/manga-image-translator
- comic-text-detector: https://github.com/dmMaze/comic-text-detector
- LaMa: https://github.com/advimman/lama
- Noto CJK: https://github.com/notofonts/noto-cjk
