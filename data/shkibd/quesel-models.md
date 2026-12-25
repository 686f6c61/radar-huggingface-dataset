# shkibd/quesel-models

## Resumen
Quesel models es un paquete de modelos empaquetados en formato ncnn que la aplicación Android Quesel descarga para ejecutar OCR y segmentación de imágenes directamente en el dispositivo, sin enviar fotografías a la nube. El repositorio, mantenido por shkibd, agrupa pesos convertidos desde proyectos de terceros (PaddleOCR, Tesseract, EdgeTAM, TopFormer y Ultralytics YOLOE) junto con modelos propios de detección de orientación, clasificación de escritura, enrutado de idioma y léxico para escrituras como el kurdo y el árabe.

El caso de uso central es el "circle to search" privado en Android: el usuario selecciona una región de la pantalla o de una imagen y el modelo realiza reconocimiento de texto, detección de objetos con contorno o segmentación por puntos. El repositorio pesa aproximadamente 0,3 GB y contiene únicamente archivos de pesos y manifiestos, con verificación SHA-256 integrada en la aplicación cliente.

La relevancia actual es la existencia de un pipeline OCR y segmentación completamente offline para móviles con licencias mixtas (Apache-2.0, AGPL-3.0 y MIT), utilizable en entornos con restricciones de privacidad o sin conectividad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixto: detección y reconocimiento de texto (subredes convolucionales tipo PP-OCR/Tesseract), segmentación semántica (TopFormer-S), segmentación guiada por puntos (EdgeTAM) y segmentación prompt-free (YOLOE-26s) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | Pesos en enteros (INT8) para `tess_int/*` y `tess_int/khmer`; el resto de modelos se distribuye con pesos originales convertidos a ncnn |
| Idiomas soportados | Multilingüe mediante Tesseract (tessdata_fast y tessdata_best), PaddleOCR (incluye cirílico), escrituras árabe y kurdo (ckb28_rec, arx113_rec), vietnamita y devanagari |
| Licencia | Mixta: Apache-2.0 (PaddleOCR, Tesseract, EdgeTAM, TopFormer), AGPL-3.0 (YOLOE-26s y scripts/clasificadores propios), AGPL-3.0-or-later (MANIFEST.tsv y profiles/), MIT (export ONNX de TopFormer) |
| Formato de pesos | ncnn (`.bin`/`.param`), manifiesto `MANIFEST.tsv` en TSV |

## Arquitectura y entrenamiento
El repositorio no entrena un modelo único: agrupa varios modelos heterogéneos convertidos a ncnn. Para OCR incluye detectores y reconocedores PP-OCRv6 (v6_tiny_det_fg, v6_small_det_fg, v6_tiny_rec_fg, v6_small_rec_fg) y PP-OCRv5 (v5_packs_ip/*, cyrillic_all_rec), orientación de línea de texto (`textline_ori_x025`) y modelos Tesseract `tessdata_fast` y `tessdata_best`. Los grafos de los modelos PaddleOCR fueron reescritos para mejorar la velocidad manteniendo los pesos originales.

Los modelos propios `ckb28_rec` y `arx113_rec` se entrenaron a partir del lector árabe de PaddleOCR usando texto de Wikipedia (CC BY-SA 4.0) renderizado con fuentes OFL-1.1. Los clasificadores `script_cls_v2`, `script_cls_v4` y `lang_route_v3` se entrenaron sobre frases de Tatoeba (CC BY 2.0 FR) y conteos de palabras de Wikipedia; `lex_ar_v1` y `lex_ckb_v1` usan conteos de palabras de HPLT 2.0 (CC0 1.0). Para segmentación incluye EdgeTAM (checkpoint oficial convertido para entrada fija 1024 × 448, sin seguimiento de vídeo), TopFormer-S entrenado en ADE20K (convertido a ncnn desde ONNX) y YOLOE-26s prompt-free (checkpoint oficial `yoloe-26s-seg-pf.pt`, entrada fija 640 × 288, con la parte de nombrado de objetos en un archivo separado).

## Capacidades
- Reconocimiento de texto (OCR) multilingüe en imágenes, con perfiles de precisión (`accurate`, `best`, `fast`).
- Detección de líneas de texto y clasificación de orientación.
- Clasificación de escritura y enrutado de idioma previo al OCR.
- Reconocimiento de escrituras árabe y kurdo (empleando ckb28_rec y arx113_rec).
- Segmentación semántica genérica con TopFormer-S (entrenado en ADE20K).
- Segmentación guiada por puntos del objeto pulsado con EdgeTAM (sin seguimiento de vídeo).
- Detección y segmentación prompt-free con YOLOE-26s, con la fase de nombrado separable.
- Ejecución completamente en dispositivo, sin salida de imágenes por red.
- Verificación de integridad de cada archivo mediante SHA-256 integrado en la aplicación.
- No dispone de generación de texto, razonamiento ni tool calling.

## Casos de uso
- Búsqueda por recorte en Android: la aplicación selecciona un objeto o región de la pantalla y llama a YOLOE-26s o EdgeTAM para obtener su contorno y nombre; el reconocimiento de texto complementa la consulta con el texto presente en la imagen.
- OCR offline en dispositivos sin conectividad: usando los perfiles `fast` o `accurate` de PP-OCRv6, se puede leer texto de capturas, documentos o carteles sin enviar la imagen a servidores.
- Digitalización de fuentes con escrituras no latinas: los clasificadores de escritura (`script_cls_v2`, `lang_route_v3`) enrutan la petición a Tesseract (vietnamita, devanagari, khmer) o a los lectores PaddleOCR árabes para decidir qué modelo cargar.
- Aplicaciones de accesibilidad: sobre un ecosistema móvil, el pipeline OCR + detección de línea de orientación permite leer en voz alta el contenido textual de la pantalla a personas con discapacidad visual sin subir datos a la nube.
- Segmentación de objetos en capturas: TopFormer-S clasifica regiones semánticas (ADE20K) y se usa como filtro previo antes de EdgeTAM, reduciendo falsos positivos del contorno.
- Procesado de documentos en entornos regulados: al ejecutarse íntegramente en el teléfono y verificar SHA-256 de cada peso, el sistema resulta apto para entornos con restricciones de privacidad (salud, banca, administración pública).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa aproximadamente 0,3 GB, lo que da una cota superior de memoria en pesos.
- GPU recomendadas: no son necesarias; los modelos ncnn están orientados a ejecución en CPU/GPU integrada de dispositivos Android.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con más de 1 GB de VRAM si se usa el backend Vulkan de ncnn; en teléfonos de gama media es viable.
- Opciones de despliegue: ncnn (runtime principal); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del dispositivo y del perfil elegido (`fast`/`accurate`/`best`).

## Comparativa con modelos similares
| Modelo | Tipo | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| Quesel models | OCR + segmentación | ncnn | Mixta (Apache-2.0 / AGPL-3.0 / MIT) | On-device Android |
| PaddleOCR (original) | OCR (det + rec) | Paddle / ONNX | Apache-2.0 | Servidor / generalista |
| Tesseract (tessdata_fast/best) | OCR | Tesseract | Apache-2.0 | On-device / CPU |
| EdgeTAM (original) | Segmentación guiada por puntos | PyTorch | Apache-2.0 | Investigación / servidor |
| YOLOE-26s (original) | Segmentación prompt-free | PyTorch | AGPL-3.0 | Servidor / generalista |

## Limitaciones y advertencias
- La licencia es mixta; en particular, `script_cls_v2`, `script_cls_v4`, `lang_route_v3`, `lex_ar_v1`, `lex_ckb_v1`, `MANIFEST.tsv`, `profiles/` y `yoloe/*` están bajo AGPL-3.0, lo que puede afectar a integraciones comerciales cerradas.
- Algunos modelos son propios pero solo se han entrenado con fuentes específicas (Wikipedia, Tatoeba, HPLT 2.0); su precisión en dominios distintos no está documentada.
- Los modelos Tesseract e PaddleOCR heredan sus sesgos y errores de reconocimiento; el idioma no está listado explícitamente, por lo que la cobertura exacta depende de los packs incluidos.
- EdgeTAM se incluye sin seguimiento de vídeo y con entrada fija 1024 × 448; no admite otras resoluciones sin reconversión.
- YOLOE-26s está limitado a entrada 640 × 288 y su parte de nombrado se distribuye como archivo independiente.
- El proyecto está diseñado para servir a la aplicación Quesel y se distribuye como checkout por revisión fija; no hay API estable ni versionado semántico independiente.
- No se publican benchmarks, por lo que no hay garantías cuantitativas de precisión frente a alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/shkibd/quesel-models
- Repositorio de la aplicación Quesel: https://github.com/shkibd/quesel
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Tesseract tessdata_fast: https://github.com/tesseract-ocr/tessdata_fast
- Tesseract tessdata_best: https://github.com/tesseract-ocr/tessdata_best
- EdgeTAM: https://github.com/facebookresearch/EdgeTAM
- TopFormer: https://github.com/hustvl/TopFormer
- Export ONNX de TopFormer: https://github.com/ibaiGorordo/ONNX-TopFormer-Semantic-Segmentation
- Ultralytics: https://github.com/ultralytics/ultralytics
- ncnn: https://github.com/Tencent/ncnn
- Licencia (model card): https://huggingface.co/shkibd/quesel-models/blob/main/README.md
