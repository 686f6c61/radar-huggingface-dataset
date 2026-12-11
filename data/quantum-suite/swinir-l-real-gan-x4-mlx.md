# quantum-suite/SwinIR-L-real-GAN-x4-MLX

## Resumen

SwinIR-L real-world GAN x4 (Quantum MLX) es una conversión a float16 y formato safetensors del checkpoint oficial de SwinIR en su variante large para superresolución de imágenes reales con factor de escala 4x, entrenada con una GAN. El modelo original lo desarrollan Jingyun Liang, Jiezhang Cao, Guolei Sun, Kai Zhang, Luc Van Gool y Radu Timofte, y esta conversión la publica el usuario quantum-suite para su uso en Apple Silicon a través del motor Quantum Upscaler. No se ha reentrenado ni ajustado nada: los pesos son idénticos al original salvo por el redondeo a fp16.

El modelo resuelve el problema de ampliar fotografías reales de calidad desconocida (con ruido, compresión JPEG, desenfoque) multiplicando por cuatro la resolución y aplicando un denoising intenso. Está pensado para el caso típico de una foto de móvil de 400x300 píxeles que se quiere llevar a 1600x1200 con el ruido eliminado. La arquitectura es SwinIR-L, un transformer basado en Swin Transformer con 859 tensores y unos 70,7 MB de pesos en fp16.

La relevancia de esta ficha es doble: por un lado documenta un modelo de restauración de imagen de referencia (SwinIR) en su variante real-world GAN; por otro, aclara que se trata de una conversión no oficial, con paridad numérica medida frente al código original pero sin evaluación de calidad visual publicada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte de que `recommendedMemoryGB` es un marcador de posición, no una medición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SwinIR-L (Swin Transformer para restauración de imagen), variante real-world SR con GAN |
| Parametros totales | no disponible (859 tensores; pesos fp16 de 70.723.822 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp16 (no cuantizado); el checkpoint original está en fp32 |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16), con manifiesto JSON `native/quantum-model.json` |
| Factor de escala | 4x |
| Tamano del repo | 0,1 GB |
| Libreria | mlx |
| Pipeline | image-to-image |
| Layout de tensores | nombres y layouts de PyTorch originales (convoluciones `[out, in, kH, kW]`); el motor transpone al cargar |

## Arquitectura y entrenamiento

SwinIR es un transformer basado en Swin Transformer diseñado específicamente para tareas de restauración de imagen (superresolución, denoising, eliminación de artefactos JPEG). La variante large (SwinIR-L) emplea ventanas de atención desplazadas y un diseño de bloques residuales Swin Transformer (RSTB) que combina atención por ventanas con convoluciones. El checkpoint convertido corresponde a `003_realSR_BSRGAN_DFOWMFC_s64w8_SwinIR-L_x4_GAN.pth`, es decir, el modelo real-world SR entrenado con una GAN sobre el dataset BSRGAN con degradaciones DFOWMFC (desenfoque, downsample, ruido, compresión JPEG y otras). El sufijo `s64w8` indica ventana de 8 y tamaño de parche de 64.

Esta conversión concreta no introduce ningún cambio de arquitectura ni de entrenamiento: se cargó el checkpoint original verificando su SHA-256, se eliminaron los contadores `num_batches_tracked` de las capas BatchNorm (sin efecto en inferencia), se castearon todos los tensores a float16 y se escribieron como safetensors. El autor declara explícitamente que no hubo reentrenamiento, fine-tuning, merging ni pruning, y que los valores difieren del original solo por el redondeo a fp16. La paridad medida frente al código oficial en fp32 sobre CPU da un error relativo máximo de 8,9e-6 en la salida fp32, y una diferencia máxima absoluta de 0,0121 en imágenes normalizadas 0..1 para la ruta fp16 de producción. Con tiling (`--tile 64 --tile_overlap 32`, 12 teselas) el error baja a 4,0e-6.

## Capacidades

- Superresolución de imágenes reales con factor de escala 4x (por ejemplo, 400x300 a 1600x1200).
- Denoising intenso de fotografías con ruido de sensor o de compresión.
- Eliminación de artefactos de compresión JPEG y de desenfoque moderado, al estar entrenado con degradaciones BSRGAN.
- Restauración de imágenes de calidad desconocida ("real-world SR") sin necesidad de conocer la degradación previa.
- Procesamiento por teselas (tiling) para imágenes grandes, con solapamiento configurable.
- Ejecución en Apple Silicon mediante el motor Quantum Upscaler (carga el modelo como `photo` con `family: "swinir"`, `netScale: 4`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de imagen a imagen.

## Casos de uso

- Mejora de fotos de móvil antiguas: ampliar una foto de 400x300 a 1600x1200 eliminando el ruido de sensor y los artefactos de compresión, que es exactamente el escenario de ejemplo que documenta el autor.
- Restauración de archivo fotográfico: recuperar imágenes escaneadas o descargadas de baja resolución con ruido, aplicando el modelo en modo tiling para originales de varios megapíxeles.
- Preprocesado para pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de pasarlas a un detector o clasificador que rinda mejor con más píxeles.
- Limpieza de capturas y miniaturas en aplicaciones de escritorio en macOS: al ejecutarse sobre MLX en Apple Silicon, encaja en apps nativas que quieran upscaling local sin depender de la nube.
- Preparación de material para impresión a pequeña escala: ampliar imágenes de baja resolución a 4x para usos donde 1600x1200 sea suficiente (folletos, web de alta densidad, presentaciones).
- Restauración de fotogramas de vídeo de baja calidad: aplicar el modelo fotograma a fotograma (con tiling) para mejorar metraje antiguo o de baja resolución, aceptando el coste de inferencia por frame.
- Recuperación de imágenes de productos o catálogo: ampliar y limpiar fotos de catálogo con ruido de compresión antes de publicarlas en una tienda online.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de paridad numérica frente al código oficial de PyTorch, no métricas de calidad (PSNR, SSIM, LPIPS) ni comparativas con otros modelos:

| Metrica de paridad | Valor |
|---|---|
| Error relativo maximo, salida fp32 vs referencia oficial fp32 (CPU) | 8,9e-6 |
| Diferencia absoluta maxima fp16 vs port fp32 (imagenes 0..1) | 0,0121 |
| Error con tiling 64/32 (12 teselas) | 4,0e-6 |

El autor advierte explícitamente de que no se ha probado la calidad visual en la app, ni la velocidad, ni el pico de memoria en producción, ni imágenes de más de 1 MP, y que no hay evaluación de calidad publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El manifiesto incluye un campo `recommendedMemoryGB` que el propio autor califica de marcador de posición, no de medición.
- Pesos: 70,7 MB en fp16, por lo que caben holgadamente en cualquier GPU consumer y en memoria unificada de Apple Silicon.
- GPU recomendadas: no hay datos medidos. Por tamaño, cualquier GPU con al menos 2-4 GB de memoria libre debería poder cargarlo; en Apple Silicon se ejecuta vía MLX.
- Cabe en GPU consumer: sí, por tamaño de pesos (70,7 MB), aunque el consumo real depende de la resolución de entrada y del tiling.
- Opciones de despliegue: motor Quantum Upscaler (Apple Silicon, vía MLX); para PyTorch, chaiNNer o similares, el autor recomienda usar el checkpoint original enlazado abajo, no este archivo, porque el layout de tensores no es MLX nativo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwinIR-L real-world GAN x4 (esta conversion) | no disponible (859 tensores, 70,7 MB fp16) | 4x | no aplica | Apache 2.0 | Hugging Face (quantum-suite) |
| SwinIR-L oficial (PyTorch) | mismo checkpoint original | 4x | no aplica | Apache 2.0 | GitHub releases de JingyunLiang/SwinIR |
| Otras variantes SwinIR (classical SR, denoising) | no disponible en esta informacion | variable | no aplica | Apache 2.0 | GitHub de JingyunLiang/SwinIR |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos (Real-ESRGAN, ESRGAN, etc.) que permitan una comparativa cuantitativa rigurosa. La comparación se limita a la relación entre esta conversión y el checkpoint oficial del que deriva.

## Limitaciones y advertencias

- Conversión no oficial: el autor declara explícitamente que no es un release oficial de los autores de SwinIR; los pesos son una conversión, nada se ha reentrenado.
- Sin evaluación de calidad visual publicada: no hay PSNR, SSIM ni LPIPS; la paridad medida es numérica frente al port fp32, no frente a la red oficial en fp16.
- No probado en producción: velocidad, pico de memoria y comportamiento con imágenes de más de 1 MP no están medidos. `recommendedMemoryGB` es un placeholder.
- Layout no nativo de MLX: los tensores conservan nombres y layouts de PyTorch; el motor transpone al cargar. Para PyTorch o chaiNNer hay que usar el checkpoint original, no este archivo.
- Precisión fp16: los valores difieren del original por el redondeo a fp16 (diferencia máxima absoluta de 0,0121 en imágenes 0..1), lo que puede introducir diferencias sutiles frente al modelo en fp32.
- Modelo de imagen, no de texto: no tiene capacidades de lenguaje, tool calling, agentes ni multilingüismo; no aplica la sección de idiomas.
- Sesgos y alucinación: no hay información sobre sesgos en la documentación; en restauración de imagen el riesgo equivalente es la generación de detalle plausible pero inexistente (especialmente con GAN), que no está cuantificado aquí.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar la atribución y el aviso de cambios recogidos en `NOTICE`.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/SwinIR-L-real-GAN-x4-MLX
- Repositorio oficial de SwinIR: https://github.com/JingyunLiang/SwinIR
- Checkpoint original: https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/003_realSR_BSRGAN_DFOWMFC_s64w8_SwinIR-L_x4_GAN.pth
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper de SwinIR: SwinIR: Image Restoration Using Swin Transformer (Jingyun Liang, Jiezhang Cao, Guolei Sun, Kai Zhang, Luc Van Gool, Radu Timofte); enlace directo no incluido en la información disponible.
