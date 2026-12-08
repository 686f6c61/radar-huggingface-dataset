# vikasghodke/real-esrgan-onnx

## Resumen

Real-ESRGAN (ONNX) es una exportación a formato ONNX de los pesos oficiales del modelo Real-ESRGAN, una red de superresolución de imágenes desarrollada originalmente por Xintao Wang y colaboradores. Este repositorio, mantenido por el usuario vikasghodke, es un espejo sin modificaciones del repositorio thisismert/real-esrgan-onnx (commit 238b42e), pensado para ejecutar el modelo directamente en el navegador mediante ONNX Runtime Web o Transformers.js. El modelo resuelve el problema del reescalado de imágenes de baja resolución a 4x su tamaño original con calidad fotorrealista, incluyendo variantes especializadas para fotografía general, fotografía con reducción de ruido y anime/ilustración.

La relevancia de esta ficha radica en que permite desplegar superresolución de imágenes en el cliente (navegador) sin necesidad de infraestructura de servidor GPU, gracias a la exportación ONNX y a las versiones en media precisión (fp16). El repositorio incluye cuatro variantes de pesos: realesr-general-x4v3 (ligera, para fotos), realesr-general-wdn-x4v3 (con denoising), RealESRGAN_x4plus (mayor calidad, más pesada) y RealESRGAN_x4plus_anime_6B (para anime e ilustraciones). El tamaño total del repositorio es de 0,1 GB.

No se trata de un modelo de lenguaje ni de un transformer generativo de texto: es una red convolucional de superresolución de imágenes, por lo que muchas de las categorías habituales de esta ficha (contexto, parámetros activos, tool calling, benchmarks de MMLU) no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (variantes general-x4v3 y wdn-x4v3) y RRDBNet (variantes x4plus y x4plus_anime_6B), de BasicSR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 (ficheros `_fp16` con `keep_io_types=True`) |
| Idiomas soportados | no aplica (procesamiento de imágenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 17); entrada `[1, 3, H, W]` float32 RGB 0..1, salida `[1, 3, 4H, 4W]` float32 RGB ~0..1 |
| Factor de escala | 4x (altura y anchura) |
| Libreria | transformers.js / ONNX Runtime Web |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea dos arquitecturas convolucionales de la familia BasicSR. Las variantes `realesr-general-x4v3` y `realesr-general-wdn-x4v3` usan SRVGGNetCompact, una red VGG compacta diseñada para ser ligera y rápida, adecuada para inferencia en el navegador. Las variantes `RealESRGAN_x4plus` y `RealESRGAN_x4plus_anime_6B` usan RRDBNet, una red residual densa más profunda y pesada que ofrece mayor calidad de reconstrucción. Los pesos provienen de las versiones v0.2.5.0 (general), v0.1.0 (x4plus) y v0.2.2.4 (anime_6B) del repositorio oficial Real-ESRGAN.

El proceso de exportación consistió en reconstruir las arquitecturas en PyTorch puro, cargar los ficheros `.pth` oficiales de forma estricta y exportarlos con `torch.onnx.export` a opset 17. Las copias fp16 se generaron con `onnxconverter-common` manteniendo los tipos de entrada y salida en float32. Cada exportación se validó contra PyTorch: la diferencia absoluta máxima fue de 3,3e-5 para los ficheros fp32 y de 7,8e-3 para los fp16. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de entrenamiento en la información proporcionada.

## Capacidades

- Superresolución de imágenes con factor de escala 4x, aceptando alturas y anchuras arbitrarias en la entrada.
- Variante general (`realesr-general-x4v3`) optimizada para fotografías con inferencia rápida.
- Variante con reducción de ruido (`realesr-general-wdn-x4v3`) para imágenes con ruido o artefactos de compresión.
- Variante de alta calidad (`RealESRGAN_x4plus`) para fotografías donde prima la fidelidad sobre la velocidad.
- Variante especializada en anime e ilustraciones (`RealESRGAN_x4plus_anime_6B`) para arte digital y dibujos.
- Ejecución en navegador mediante ONNX Runtime Web o Transformers.js, sin backend GPU dedicado.
- Soporte de media precisión (fp16) para reducir el uso de memoria y acelerar la inferencia en hardware compatible.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Mejora de imágenes subidas por usuarios en aplicaciones web: el modelo puede ejecutarse en el cliente con Transformers.js, evitando enviar la imagen a un servidor y reduciendo costes de infraestructura.
- Restauración de fotografías antiguas o de baja resolución: la variante `realesr-general-wdn-x4v3` reduce ruido y artefactos mientras cuadruplica la resolución, adecuada para digitalización de archivos familiares.
- Preparación de miniaturas y avatares: la variante ligera `realesr-general-x4v3` permite generar versiones de alta resolución de imágenes de perfil en tiempo real dentro del navegador.
- Escalado de ilustraciones y arte digital: la variante `RealESRGAN_x4plus_anime_6B` está entrenada específicamente para líneas limpias y colores planos del anime, evitando el aspecto borroso que producen los modelos genéricos.
- Procesamiento por lotes en pipelines de prepublicación: la variante `RealESRGAN_x4plus` puede integrarse en flujos de trabajo de edición para elevar la resolución de imágenes destinadas a impresión o pantallas de alta densidad.
- Herramientas de edición de imagen en el navegador: al ser ONNX y funcionar con ONNX Runtime Web, el modelo puede integrarse en editores web sin dependencias de servidor, con la variante fp16 para dispositivos con recursos limitados.
- Prototipado rápido de aplicaciones de visión: el formato ONNX y la licencia BSD-3-Clause permiten experimentar y desplegar en producción sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la fidelidad de la exportación ONNX respecto a PyTorch: diferencia absoluta máxima de 3,3e-5 para fp32 y 7,8e-3 para fp16. No se proporcionan métricas de calidad de imagen (PSNR, SSIM, LPIPS) ni de velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ejecutarse en navegador mediante ONNX Runtime Web, el consumo depende de la resolución de entrada y de la variante. La variante fp16 reduce aproximadamente a la mitad el uso de memoria respecto a fp32.
- GPU recomendadas: no se especifican; al ser un modelo orientado a navegador, puede ejecutarse en GPU integradas y discretas de consumo mediante WebGPU o WebGL.
- Compatibilidad con GPU de consumo: sí, especialmente las variantes ligeras (`realesr-general-x4v3`); las variantes RRDBNet (`x4plus`) son más pesadas y pueden requerir GPU dedicada para resoluciones altas.
- Opciones de despliegue: ONNX Runtime Web, Transformers.js, ONNX Runtime (nativo), y cualquier runtime compatible con ONNX opset 17.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Escala | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| Real-ESRGAN ONNX (este repo) | SRVGGNetCompact / RRDBNet | 4x | ONNX | BSD-3-Clause | Sí (ONNX Runtime Web / Transformers.js) |
| Real-ESRGAN oficial (PyTorch) | SRVGGNetCompact / RRDBNet | 4x | .pth | BSD-3-Clause | No (requiere PyTorch) |
| SwinIR | Transformer (Swin) | 2x/3x/4x | .pth | Apache-2.0 | No de forma nativa |
| ESRGAN | RRDBNet | 4x | .pth | BSD-3-Clause | No de forma nativa |

La ventaja diferencial de este repositorio frente a las alternativas es la disponibilidad de pesos en ONNX con validación numérica explícita y variantes fp16, lo que facilita el despliegue en navegador. Frente a SwinIR, la licencia BSD-3-Clause es más permisiva para uso comercial y la arquitectura convolucional es más ligera para inferencia en cliente.

## Limitaciones y advertencias

- Es un espejo sin modificaciones de otro repositorio; el mantenimiento y las actualizaciones dependen del autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción ni de validación comunitaria.
- La salida debe recortarse (clamp) manualmente al rango 0..1; el modelo no lo hace por sí mismo.
- Las variantes fp16 introducen un error mayor (7,8e-3 frente a 3,3e-5 en fp32), aceptable para visualización pero potencialmente problemático en flujos que requieran fidelidad numérica estricta.
- No se proporcionan métricas de calidad de imagen ni comparativas con otros modelos de superresolución.
- Al ser un modelo de visión, no soporta texto, tool calling ni agentes; no debe confundirse con un modelo de lenguaje.
- La licencia BSD-3-Clause permite uso comercial, pero se debe conservar el aviso de copyright de Xintao Wang (2021).
- No se dispone de información sobre sesgos o alucinaciones en el sentido habitual; el riesgo principal es la generación de detalles plausibles pero inexistentes en la imagen original (artefactos de superresolución).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vikasghodke/real-esrgan-onnx
- Repositorio original espejado: https://huggingface.co/thisismert/real-esrgan-onnx
- Repositorio oficial Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Licencia oficial: https://github.com/xinntao/Real-ESRGAN/blob/master/LICENSE
- BasicSR (arquitecturas): https://github.com/XPixelGroup/BasicSR
