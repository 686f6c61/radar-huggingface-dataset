# travibh/photo-editor-litert

## Resumen
photo-editor-litert es un repositorio de modelos LiteRT (`.tflite`) orientados a edición de fotos totalmente en dispositivo, publicado por el usuario travibh en Hugging Face. Reúne cinco archivos que cubren cuatro herramientas: reescalado (Real-ESRGAN general-x4v3), borrado de objetos grandes (MI-GAN Places2 en 512x512), selección por toque (MobileSAM, con encoder y decoder separados) y colorización (DDColor tiny en 512x512).

No se trata de modelos entrenados por el autor: cada archivo es una conversión de formato de un modelo ya publicado, sin reentrenamiento ni ajuste fino. El interés está en que permite integrar capacidades de edición fotográfica en aplicaciones Android sin enviar imágenes a la nube, con tamaños muy contenidos (desde 2,47 MB del reescalador hasta 57 MB del colorizador).

El repositorio ocupa aproximadamente 0,1 GB y cada componente conserva su licencia original (BSD-3-Clause, MIT y Apache-2.0), documentadas archivo por archivo en el fichero `NOTICE`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: SRVGGNetCompact (Real-ESRGAN), GAN generativa (MI-GAN), TinyViT encoder más decoder de máscaras (MobileSAM) y red de colorización con encoder ConvNeXt (DDColor tiny) |
| Parametros totales | No disponible de forma agregada. Ficheros: reescalador 2.469.740 bytes; MI-GAN 14 MB; MobileSAM encoder 28 MB y decoder 16 MB; DDColor tiny 57.075.032 bytes |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | float16 (reescalador y MI-GAN), float32 (MobileSAM encoder y decoder), int8 en pesos con cómputo float32 (DDColor tiny) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | per-file-bsd-3-clause-mit-apache-2.0: BSD-3-Clause (Real-ESRGAN), MIT (MI-GAN y diseño TinyViT/ConvNeXt), Apache-2.0 (MobileSAM y DDColor); detalle en NOTICE |
| Formato de pesos | LiteRT / TensorFlow Lite (`.tflite`) |

## Arquitectura y entrenamiento
Cada componente corresponde a una arquitectura de visión por computador distinta. El reescalador es SRVGGNetCompact con 64 características, 32 convoluciones, PReLU y pixel shuffle x4, convertido a float16; procesa teselas de 128x128x3 en NHWC y produce 512x512x3. MI-GAN genera relleno plausible de huecos sobre entradas de 512x512x4 (máscara más RGB) con pesos float16 y cómputo float32. MobileSAM separa el encoder TinyViT (embeddings de 256x64x64) del decoder, que acepta hasta 7 puntos de prompt y devuelve 4 máscaras candidatas con sus puntuaciones IoU. DDColor tiny toma una imagen en gris de 512x512 y predice los canales a y b de CIE Lab.

No hubo entrenamiento ni ajuste fino por parte del autor: solo conversión de formato. Los datos de entrenamiento son los de los modelos originales: DF2K (DIV2K y Flickr2K) más OST para Real-ESRGAN; Places2 para MI-GAN; SA-1B para MobileSAM (destilado de SAM); y los datos empleados por DDColor para su versión tiny. No se menciona RLHF, DPO ni técnicas de alineación, ya que no son modelos generativos de texto.

## Capacidades
- Reescalado de imagen 4x en teselas de 128x128 con solapamiento y mezcla posterior en la app; fidelidad numérica frente al original PyTorch de PSNR 76,7 a 80,4 dB y error absoluto medio de 0,00006 en imágenes sintéticas.
- Eliminación de objetos grandes mediante relleno de huecos con MI-GAN: recorte de ventana, redimensionado a 512x512, inferencia y sustitución solo de los píxeles del hueco, manteniendo la resolución original del resto.
- Segmentación interactiva por toques con MobileSAM: el encoder se ejecuta una vez por foto y el decoder convierte puntos (objeto/no objeto) en máscaras; diferencia máxima de 2 niveles en 8 bits frente al ONNX original y IoU de máscara de 1,0000 frente a PyTorch MobileSAM.
- Colorización automática de fotos en blanco y negro mediante DDColor tiny, prediciendo canales a y b en espacio CIE Lab (los colores son una estimación, no los reales).
- Ejecución completamente local en Android con LiteRT, sin salida de datos a servidores.
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Retoque fotográfico offline en una app Android: integración de los cuatro modelos en un editor tipo galería permite reescalar, borrar objetos, seleccionar regiones y colorizar sin conexión y sin subir fotos, gracias a los tamaños de 2,5 a 57 MB por fichero.
- Borrado de objetos no deseados en fotos de móvil: MI-GAN rellena huecos grandes en una ventana de 512x512 y solo reemplaza los píxeles del hueco, por lo que el resto de la foto conserva su resolución original.
- Colorización de archivo familiar o documental: DDColor tiny permite recuperar una aproximación cromática de fotos en blanco y negro en el propio dispositivo, útil cuando no se puede enviar el material a servicios externos.
- Restauración y ampliación de capturas de baja resolución: Real-ESRGAN general-x4v3 multiplica por 4 el tamaño en teselas de 128 píxeles con calidad casi idéntica a la implementación de referencia.
- Edición guiada por toques en apps de recorte y máscaras: MobileSAM con encoder caché (28 MB) permite respuesta interactiva al añadir puntos, reutilizando el embedding de la imagen entre selecciones.
- Pipelines de privacidad y cumplimiento: al no salir las imágenes del terminal, encaja en aplicaciones de salud, menores o entornos corporativos donde el tratamiento en nube está restringido.
- Prototipado de funciones de visión en dispositivo sin infraestructura: los modelos sirven como base para validar experiencias de edición en LiteRT antes de invertir en entrenamiento propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son comprobaciones de fidelidad frente a los modelos originales:

| Componente | Métrica | Valor |
|---|---|---|
| Real-ESRGAN x4v3 | PSNR / MAE / error máximo en imágenes sintéticas 128x128 | 76,7-80,4 dB / ~0,00006 / 0,010 (escala 0-1) |
| MI-GAN 512 | Diferencia máxima 8-bit en hueco / MAE en salida -1..1 | 2 / 0,0005 |
| MobileSAM | Similitud coseno de embeddings / IoU de máscara | 1,000000 / 1,0000 |

## Requisitos de hardware
- No se dispone de cifras oficiales de VRAM ni de memoria: los modelos están pensados para ejecución en CPU/NPU de teléfonos Android mediante LiteRT.
- Rango de tamaño en disco aproximado: 2,47 MB (reescalador), 14 MB (MI-GAN), 44 MB combinados (encoder y decoder MobileSAM) y 57 MB (DDColor tiny); el conjunto total ronda los 0,1 GB.
- Caben holgadamente en cualquier GPU de consumo y, por diseño, en dispositivos móviles; no se especifican modelos de GPU concretos.
- Opciones de despliegue: LiteRT / TensorFlow Lite en Android; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| photo-editor-litert (este repo) | Conversiones LiteRT de 4 herramientas de edición | ~0,1 GB en total | BSD-3 + MIT + Apache-2.0 por fichero | Hugging Face, para Android on-device |
| Real-ESRGAN | Superresolución 4x | No disponible en la información | BSD-3-Clause | GitHub (xinntao/Real-ESRGAN) |
| MI-GAN (Picsart) | Inpainting | No disponible en la información | MIT (código y pesos) | GitHub y Hugging Face |
| MobileSAM | Segmentación interactiva | No disponible en la información | Apache-2.0 | GitHub y Hugging Face |
| DDColor | Colorización | Versión tiny en Hugging Face (piddnad) | Apache-2.0 | GitHub y Hugging Face |

La ventaja diferencial de este repositorio es el empaquetado listo para LiteRT en dispositivo; los modelos originales están orientados a PyTorch/ONNX y no ofrecen esa conversión de forma directa.

## Limitaciones y advertencias
- No son modelos de lenguaje ni mantienen contexto: no hay soporte de texto, chat, tool calling ni agentes.
- Los colores de DDColor son una predicción: no corresponden a la realidad de la escena original.
- El entrenamiento original impone restricciones: Places2 tiene términos para investigación y educación no comercial; SA-1B para investigación; DF2K/OST tienen sus propias condiciones. La licencia del repo debe evaluarse junto con los términos de los datasets subyacentes antes de un uso comercial.
- Licencia heterogénea por fichero (BSD-3-Clause, MIT, Apache-2.0): es necesario revisar `NOTICE` y cada `LICENSE-*` para cada componente integrado.
- Los modelos procesan ventanas fijas o redimensionadas (128x128 en el reescalador, 512x512 en MI-GAN y DDColor, 1024 en MobileSAM): la calidad depende del recorte y la mezcla que implemente la app.
- Riesgo de artefactos en escenas complejas o huecos muy grandes; no hay métricas de rendimiento en datos reales, solo en imágenes sintéticas.
- No se especifican idiomas ni datos de sesgo; al no ser modelos de texto, el riesgo de alucinación se traduce en rellenos o colores plausibles pero incorrectos.
- Fecha de actualización reciente (2026-12-26) y 0 descargas: no hay validación comunitaria ni mantenimiento demostrado.

## Enlaces
- Hugging Face: https://huggingface.co/travibh/photo-editor-litert
- Licencias y créditos: https://huggingface.co/travibh/photo-editor-litert/blob/main/NOTICE
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN
- MI-GAN (Hugging Face): https://huggingface.co/andraniksargsyan/migan
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- DDColor: https://github.com/piddnad/DDColor
- DDColor tiny (Hugging Face): https://huggingface.co/piddnad/ddcolor_paper_tiny
