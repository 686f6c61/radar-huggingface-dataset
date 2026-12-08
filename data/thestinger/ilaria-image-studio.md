# TheStinger/Ilaria-Image-Studio

## Resumen

Ilaria Image Studio es una aplicación de escritorio para Windows x64 distribuida a través de Hugging Face por el usuario TheStinger. No se trata de un modelo de IA con pesos propios, sino de un paquete de software portable que orquesta más de una veintena de modelos de visión por computador de terceros para tareas de reescalado, restauración, eliminación de ruido, colorización y recorte de fondos sobre imágenes fijas y animadas. El repositorio ocupa 3,4 GB e incluye el runtime completo (Python 3.10, PyTorch 2.11.0 con CUDA 12.8, ONNX Runtime GPU, PySide6, OpenCV contrib, rawpy, ExifRead, Spandrel y safetensors), pero no empaqueta los checkpoints: estos se descargan bajo demanda.

La herramienta cubre perfiles para fotografía (Real-ESRGAN x4plus, x2plus, RealESRNet, realesr-general-x4v3), anime e ilustración (RealESRGAN_x4plus_anime_6B, realesr-animevideov3, IllustrationJaNai 2x y siete variantes IllustrationJaNai V3), además de upscalers ligeros basados en OpenCV (FSRCNN, ESPCN, LapSRN) con aceleración OpenCL opcional. Incorpora etapas opcionales de colorización (DDColor, DeOldify, Manga Colorization v2), restauración facial (GFPGAN 1.3/1.4, CodeFormer), eliminación de artefactos JPEG (SCUNet Real GAN), reducción de ruido (TreeNetDenoiseHeavy) y segmentación de fondo (RMBG-1.4 FP16, ISNet General, ISNet Anime).

Su relevancia radica en ofrecer un pipeline de restauración de imagen completo, offline y con interfaz gráfica, sin necesidad de instalar Python ni dependencias manualmente. La ficha se limita a describir el paquete y los modelos que integra; no se dispone de información sobre métricas de calidad propias, licencia del conjunto ni idiomas de la interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de escritorio que orquesta modelos CNN, transformer y GAN de terceros (Real-ESRGAN, SPAN, DAT2, HAT-L, DDColor, DeOldify, GFPGAN, CodeFormer, SCUNet, RMBG, ISNet) |
| Parametros totales | no disponible (varía por checkpoint; no se publican recuentos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 para RMBG-1.4; el resto de checkpoints se usan en precisión nativa; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (interfaz y documentación en inglés; los modelos procesan imagen, no texto) |
| Licencia | no disponible en la información proporcionada |
| Formato de pesos | `.pth`, `.pt`, `.safetensors`, `.ckpt` (vía Spandrel) y `.onnx` (ONNX Runtime GPU); no se incluyen en el ZIP, se descargan bajo demanda |
| Tamano del repositorio | 3,4 GB (runtime portable, sin checkpoints) |
| Plataforma | Windows x64; ejecución desde código fuente con Python 3.10+ |
| Aceleración hardware | CUDA 12.8 (PyTorch 2.11.0 y ONNX Runtime GPU), OpenCL (OpenCV) y CPU como fallback |
| Tiles de proceso | hasta 1024 px, con `auto_tile` y step-down ante OOM de CUDA |

## Arquitectura y entrenamiento

El paquete no entrena modelos propios: actúa como capa de integración sobre checkpoints de la comunidad. La arquitectura subyacente es una mezcla de redes convolucionales para superresolución (Real-ESRGAN, RealESRNet, FSRCNN, ESPCN, LapSRN), modelos transformer eficientes para restauración (SPAN, DAT2, HAT-L dentro de la familia IllustrationJaNai V3, cargados mediante Spandrel con verificación SHA-256), GAN para restauración facial (GFPGAN 1.3 y 1.4, CodeFormer) y modelos de colorización y segmentación ejecutados en ONNX Runtime GPU (DDColor, DeOldify, Manga Colorization v2, RMBG-1.4, ISNet).

El pipeline encadena etapas de forma configurable: pre-denoising con TreeNetDenoiseHeavy (con soporte de RAW vía rawpy), limpieza de artefactos JPEG con SCUNet Real GAN, upscaling con el perfil elegido, restauración facial opcional, colorización y eliminación de fondo. La reconstrucción de bordes transparentes emplea antialiasing analítico MLAA en float32, escalado de alfa con SDF de Taubin calibrado, "edge bleeding" jerárquico pull-push y un modo alfa con doble fondo asistido por IA. No se publican detalles sobre datasets de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que corresponden a los modelos originales de terceros y no al paquete.

## Capacidades

- Upscaling de imágenes con 26 perfiles integrados y modelos personalizados: factores 2x, 3x, 4x y 8x según el perfil.
- Perfiles especializados por dominio: fotografía, anime/cartoons, ilustraciones y uso general rápido.
- Colorización de imágenes en blanco y negro con cinco modelos ONNX y control de intensidad de 0 a 100 %.
- Pistas de color interactivas (swatches, selector, cuentagotas) con difusión isotrópica edge-stopping y filtrado guiado; cinco canales nativos en Manga Colorization v2.
- Restauración facial con GFPGAN 1.3, GFPGAN 1.4 y CodeFormer, con sliders de fuerza y fidelidad.
- Eliminación de ruido previa con TreeNetDenoiseHeavy y soporte de archivos RAW de cámara.
- Limpieza de artefactos de compresión JPEG con SCUNet Real GAN a escala 1x.
- Eliminación de fondo con RMBG-1.4 FP16, ISNet General e ISNet Anime, más reconstrucción de bordes transparentes.
- Procesamiento de imágenes animadas fotograma a fotograma en GIF, WebP y APNG.
- Comparación A/B en vista dividida y lado a lado, con exportación de la comparación.
- ROI interactivo con zoom, arrastre, ocho manejadores de redimensionado y atajos de teclado.
- Cola por lotes con arrastre, carga recursiva de subcarpetas, plantillas de nombre, reanudación inteligente y guardado atómico.
- Ajuste y exportación con tamaño objetivo, escalado en dos pasadas a 8x, post-proceso (nitidez, grano, contraste, saturación), normalización EXIF y preservación de perfil ICC.
- Exportación en PNG, JPEG, WebP, TIFF, BMP, TGA, PPM y AVIF cuando el sistema lo soporta.
- Copia y pegado desde el portapapeles con `Ctrl+C` y `Ctrl+V`.
- Gestión de checkpoints con descarga bajo demanda y funcionamiento completamente offline una vez descargados.

## Casos de uso

- Restauración de archivo fotográfico: digitalizar y mejorar fotografías antiguas en blanco y negro combinando TreeNetDenoiseHeavy para el ruido, GFPGAN o CodeFormer para los rostros y DDColor o DeOldify para la colorización, con exportación en TIFF o PNG sin pérdida.
- Limpieza de escaneos de manga y línea art: aplicar Manga Colorization v2 con pistas de color de cinco canales y el borrador difuminado para corregir zonas mal coloreadas, manteniendo los trazos nítidos gracias a los perfiles IllustrationJaNai V3.
- Preparación de assets para impresión: usar el escalado en dos pasadas a 8x y el tamaño de salida objetivo para generar imágenes de alta resolución listas para imprenta, con normalización EXIF y perfil ICC preservado.
- Postproducción de ilustración digital: comparar en vista dividida RealESRGAN_x4plus_anime_6B frente a IllustrationJaNai 2x o DAT2 4x para elegir el perfil que mejor preserve el estilo del autor antes de procesar el lote completo.
- Recorte de fondos para catálogo de producto: eliminar el fondo con RMBG-1.4 FP16 o ISNet General y aprovechar la reconstrucción de bordes transparentes para obtener alfa limpio en PNG, procesando carpetas enteras en cola.
- Recuperación de material audiovisual animado: procesar GIF, WebP y APNG fotograma a fotograma con realesr-animevideov3 para reescalar animaciones sin desalinear los fotogramas.
- Limpieza de capturas y material web: eliminar artefactos de compresión con SCUNet Real GAN antes de reescalar capturas de pantalla o imágenes descargadas de baja calidad.
- Flujo de trabajo por lotes en estudio: cargar una carpeta recursiva con plantillas de nombre y exportación en árbol de carpetas, con reanudación inteligente ante errores por archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de PSNR, SSIM, LPIPS ni comparativas cuantitativas entre perfiles.

## Requisitos de hardware

- VRAM estimada: la aplicación muestra estimaciones de VRAM en vivo tomando como referencia una RTX 4070 de 12 GiB; los tamaños de tile llegan hasta 1024 px y existe step-down automático ante OOM de CUDA.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 12.8; el runtime incluye PyTorch 2.11.0 con CUDA 12.8 y ONNX Runtime GPU. No se documentan requisitos para GPU AMD o Intel.
- GPU de consumo: sí, cabe en tarjetas consumer NVIDIA; la referencia explícita es RTX 4070 de 12 GiB. Los perfiles ligeros OpenCV (FSRCNN, ESPCN, LapSRN) pueden ejecutarse en CPU o con OpenCL.
- CPU: fallback completo disponible para sistemas sin GPU NVIDIA compatible.
- Almacenamiento: el ZIP portable ocupa parte de los 3,4 GB del repositorio; los checkpoints se descargan aparte en `App/checkpoints`, por lo que el espacio final depende de los perfiles usados.
- Opciones de despliegue: aplicación de escritorio portable (doble clic en `Ilaria Image Studio.exe`) o ejecución desde código fuente con Python 3.10+ y `App/Setup.cmd`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del perfil, del tamaño de imagen, del tile y del hardware.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos integrados | Contexto de uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ilaria Image Studio | Suite de escritorio con GUI | Real-ESRGAN, IllustrationJaNai V3, DDColor, DeOldify, GFPGAN, CodeFormer, SCUNet, RMBG, ISNet | Restauración, upscaling, colorización y recorte en lote sobre Windows | no disponible | Hugging Face, ZIP portable |
| Real-ESRGAN (standalone) | Modelo de superresolución | Solo familia Real-ESRGAN | Upscaling por línea de comandos o script | no disponible en esta información | Repositorio original de los autores |
| Upscayl | GUI de escritorio | Real-ESRGAN y variantes NCNN | Upscaling de imágenes con interfaz multiplataforma | no disponible en esta información | Distribución propia del proyecto |
| Chainner | Editor de nodos | Múltiples modelos de restauración | Pipelines personalizables por nodos | no disponible en esta información | Distribución propia del proyecto |

La comparativa se limita a categorías de herramienta, ya que la información proporcionada no incluye datos de rendimiento ni licencias de los proyectos alternativos.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor del repositorio: la calidad final depende de los checkpoints de terceros que se descargan bajo demanda.
- El ZIP no incluye pesos; sin conexión a internet en el primer uso no es posible descargar los checkpoints.
- Licencia no especificada en la información disponible: es imprescindible verificar las licencias de cada checkpoint (Real-ESRGAN, GFPGAN, CodeFormer, DDColor, DeOldify, RMBG, ISNet, IllustrationJaNai V3) antes de un uso comercial.
- Plataforma limitada a Windows x64 para la distribución portable; la ejecución desde fuente requiere Python 3.10+ y dependencias adicionales.
- La aceleración GPU está pensada para NVIDIA con CUDA 12.8; en equipos sin GPU compatible se recurre a CPU, con mayor latencia.
- Riesgo de artefactos y alucinación visual: los modelos GAN de restauración facial y colorización pueden generar rasgos o colores plausibles pero inexistentes en la imagen original.
- Los perfiles de colorización automática pueden producir resultados inconsistentes en imágenes con iluminación mixta o dominantes de color; se recomienda el uso de pistas de color y del borrador.
- El procesamiento de animaciones fotograma a fotograma puede generar parpadeo si no se mantienen parámetros idénticos entre fotogramas.
- No se documentan sesgos demográficos de los modelos de restauración facial; cabe esperar un rendimiento desigual según el grupo étnico, la edad o la calidad del rostro original.
- No se dispone de información sobre idiomas de la interfaz ni sobre la composición de los datasets de entrenamiento de los modelos integrados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStinger/Ilaria-Image-Studio
- Descarga del paquete portable: https://huggingface.co/TheStinger/Ilaria-Image-Studio/resolve/main/Ilaria%20Image%20Studio%20v1.zip?download=true
- Real-ESRGAN (fuente citada en la model card): https://github.com/xinntao/Real-ESRGAN
