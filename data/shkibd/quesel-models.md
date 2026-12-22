# shkibd/quesel-models

## Resumen

Quesel models es un repositorio de modelos empaquetados en formato ncnn para ejecución on-device en Android, desarrollado por el usuario shkibd como parte de la aplicación Quesel, una app de "circle to search" centrada en privacidad. El repositorio no contiene un único modelo generativo, sino una colección de modelos de visión por computador orientados a dos tareas: reconocimiento de texto (OCR) y segmentación de objetos. Todos los ficheros se distribuyen para su descarga desde una revisión fija del repositorio y se verifican mediante SHA-256 integrado en la app.

La colección agrupa conversiones a ncnn de modelos de terceros (PP-OCRv5 y PP-OCRv6 de PaddleOCR, tessdata_fast y tessdata_best de Tesseract, EdgeTAM de Meta y TopFormer-S entrenado en ADE20K) junto con modelos entrenados específicamente para Quesel (clasificadores de script, enrutadores de idioma y léxicos para árabe y kurdo sorani). El tamaño total del repositorio es de 0,3 GB y la licencia es mixta: cada modelo conserva la licencia de su fuente (Apache-2.0, AGPL-3.0-or-later o MIT), mientras que los artefactos propios de Quesel se publican bajo AGPL-3.0-or-later.

Su relevancia radica en que ofrece un conjunto coherente de modelos de OCR y segmentación listos para inferencia local en dispositivos móviles sin conexión, con verificación de integridad y perfiles de configuración predefinidos (accurate, best, fast), lo que simplifica la integración en aplicaciones Android con requisitos estrictos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: detectores y reconocedores PP-OCRv5/v6 (CNN), modelos Tesseract (LSTM/CNN), EdgeTAM (encoder-decoder para segmentación), TopFormer-S (transformer híbrido para segmentación semántica), clasificadores de script y léxicos propios |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos en ncnn; algunos modelos Tesseract con pesos convertidos a enteros (`tess_int/*`); no se detallan esquemas de cuantización adicionales |
| Idiomas soportados | No listados explícitamente; por las fuentes se infiere cobertura multilingüe (latino, cirílico, árabe, devanagari, vietnamita, jemer, entre otros) |
| Licencia | Mixta: Apache-2.0 (PP-OCR, Tesseract, EdgeTAM, TopFormer), AGPL-3.0-or-later (modelos propios de Quesel y manifiesto/perfiles), MIT (export ONNX de TopFormer) |
| Formato de pesos | ncnn (param + bin); manifiesto `MANIFEST.tsv` con tamaño, SHA-256 y ruta |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo único, sino que reúne componentes de distintos orígenes. Por un lado, los modelos de reconocimiento de texto provienen de PP-OCRv5 y PP-OCRv6 de PaddleOCR (detectores y reconocedores `tiny` y `small`), convertidos a ncnn con el grafo reescrito para mejorar la velocidad manteniendo los pesos originales. Se incluyen también modelos de orientación de línea de texto (`textline_ori_x025`) y lectores de Tesseract en variantes `tessdata_fast` y `tessdata_best`, estos últimos con pesos convertidos a enteros en la mayoría de casos salvo jemer.

Por otro lado, los modelos propios de Quesel incluyen reconocedores para árabe y kurdo sorani (`ckb28_rec`, `arx113_rec`) entrenados a partir del lector árabe de PaddleOCR sobre texto de Wikipedia (CC BY-SA 4.0) renderizado con fuentes OFL-1.1; clasificadores de script y enrutadores de idioma (`script_cls_v2`, `script_cls_v4`, `lang_route_v3`) generados a partir de frases de Tatoeba (CC BY 2.0 FR) y conteos de palabras de Wikipedia; y léxicos (`lex_ar_v1`, `lex_ckb_v1`) basados en conteos de HPLT 2.0 (CC0 1.0). Para segmentación de objetos se incluye EdgeTAM de Meta convertido a ncnn con entrada fija de 1024 × 448 (sin seguimiento de vídeo) y TopFormer-S entrenado en ADE20K, convertido desde su export ONNX.

No se dispone de información sobre número de tokens de entrenamiento, composición detallada de datasets ni uso de técnicas de alineación como RLHF o DPO, dado que no se trata de modelos de lenguaje.

## Capacidades

- Reconocimiento de texto (OCR) en imágenes mediante detectores y reconocedores PP-OCRv5 y PP-OCRv6.
- Reconocimiento de texto con motores Tesseract en múltiples variantes de idioma y script (latino, cirílico, árabe, devanagari, vietnamita, jemer).
- Detección de orientación de líneas de texto.
- Clasificación de script y enrutamiento de idioma para seleccionar el motor de OCR adecuado.
- Léxicos de apoyo para árabe y kurdo sorani.
- Segmentación de objetos con EdgeTAM (contornos de objetos, sin seguimiento de vídeo).
- Segmentación semántica con TopFormer-S entrenado en ADE20K.
- Ejecución completamente on-device en Android mediante ncnn, sin envío de imágenes a servidores.
- Verificación de integridad de cada fichero descargado mediante SHA-256.
- Perfiles de configuración del motor de OCR: accurate, best y fast.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda visual tipo "circle to search" en Android: la app captura una región de pantalla, segmenta el objeto con EdgeTAM o TopFormer-S y extrae el texto con PP-OCR para lanzar una búsqueda, todo localmente sin salida de datos del dispositivo.
- Digitalización de documentos en movilidad: el usuario fotografía un recibo o una página y el modelo detecta líneas, reconoce caracteres y devuelve texto editable, aprovechando los perfiles fast/best según la latencia requerida.
- Traducción asistida offline: combinando el clasificador de script (`script_cls_v2`/`v4`) con el enrutador de idioma (`lang_route_v3`), la app selecciona el reconocedor adecuado y extrae texto en idiomas como árabe, kurdo sorani o cirílico para su posterior traducción local.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla puede usar OCR on-device para leer carteles, etiquetas o documentos en tiempo real sin conexión y sin comprometer la privacidad.
- Indexación y búsqueda de texto en galería de fotos: el OCR integrado permite extraer texto de capturas y fotos almacenadas para habilitar búsqueda por contenido sin subir imágenes a la nube.
- Segmentación de objetos para edición o recorte: EdgeTAM genera contornos precisos de objetos en una imagen fija (entrada 1024 × 448) para funcionalidades de recorte o sustitución de fondo en apps de edición móvil.
- Clasificación semántica de escenas con TopFormer-S: útil para etiquetar regiones de una imagen (ADE20K) en aplicaciones de organización automática o filtros contextuales.
- Procesamiento de documentos multilingües en campo: técnicos o investigadores que trabajan con material en árabe, cirílico o devanagari pueden digitalizar texto sin conexión usando los reconocedores Tesseract y PP-OCR incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,3 GB, por lo que los modelos individuales son de tamaño reducido y aptos para memoria de dispositivo móvil.
- GPU recomendadas: no se especifican; el objetivo declarado es ejecución on-device en Android mediante ncnn, con soporte para CPU y aceleración GPU/NPU según el backend ncnn en el dispositivo.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los modelos (orientados a móvil); no se detallan modelos concretos de GPU de escritorio.
- Opciones de despliegue: ncnn (framework principal); los modelos de origen pueden obtenerse también desde PaddleOCR, Tesseract, EdgeTAM y TopFormer, pero las conversiones publicadas están en formato ncnn.
- Latencia y throughput estimados: no disponibles; los perfiles `accurate`, `best` y `fast` sugieren distintos compromisos de velocidad y precisión, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quesel models (este repo) | Colección OCR + segmentación en ncnn | Imágenes; EdgeTAM con entrada fija 1024 × 448 | Mixta (Apache-2.0, AGPL-3.0-or-later, MIT) | Hugging Face, 0 descargas, 1 like |
| PaddleOCR (PP-OCRv5/v6) | OCR completo | Imágenes de texto | Apache-2.0 | Repositorio oficial PaddlePaddle |
| Tesseract (tessdata_fast/best) | OCR | Imágenes de línea/página | Apache-2.0 | Repositorio tesseract-ocr |
| EdgeTAM (Meta) | Segmentación de objetos | Imágenes y vídeo (vídeo excluido en Quesel) | Apache-2.0 | Repositorio facebookresearch/EdgeTAM |
| TopFormer (Hust) | Segmentación semántica | Imágenes (ADE20K) | Apache-2.0 | Repositorio hustvl/TopFormer |

La ventaja diferencial de Quesel models frente a las fuentes originales es el empaquetado unificado en ncnn con verificación SHA-256 y perfiles de configuración listos para Android; su desventaja es la licencia mixta (AGPL-3.0-or-later en componentes propios) y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Licencia mixta: los componentes propios de Quesel (`script_cls_*`, `lang_route_v3`, `lex_*`, `MANIFEST.tsv`, `profiles/`) están bajo AGPL-3.0-or-later, lo que impone obligaciones de copyleft en caso de redistribución o modificación; el uso comercial debe revisarse con cuidado.
- Cada modelo conserva la licencia de su fuente; es necesario consultar `LICENSE-Apache-2.0.txt`, `LICENSE-AGPL-3.0.txt` y `LICENSE-MIT-ONNX-TopFormer.txt` antes de integrar.
- EdgeTAM se ha convertido con entrada fija de 1024 × 448 y sin seguimiento de vídeo, por lo que no sirve para vídeo ni para resoluciones arbitrarias sin reescalado.
- No hay resultados de benchmarks publicados, por lo que el rendimiento real en precisión y latencia no está verificado de forma independiente.
- El repositorio tiene 0 descargas y 1 like, lo que indica un proyecto reciente o de nicho sin validación comunitaria amplia.
- Los modelos propios entrenados sobre Wikipedia y Tatoeba pueden heredar sesgos de esas fuentes y presentar cobertura desigual entre idiomas y scripts.
- No se documentan idiomas soportados de forma explícita ni métricas de error por idioma.
- Al tratarse de modelos de OCR y segmentación, no son adecuados para tareas generativas, razonamiento, tool calling ni agentes.
- La verificación SHA-256 está integrada en la app Quesel; otros consumidores deben implementar su propia comprobación de integridad usando `MANIFEST.tsv`.

## Enlaces

- Hugging Face: https://huggingface.co/shkibd/quesel-models
- Repositorio de la app Quesel: https://github.com/shkibd/quesel
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- ncnn: https://github.com/Tencent/ncnn
- Tesseract tessdata_fast: https://github.com/tesseract-ocr/tessdata_fast
- Tesseract tessdata_best: https://github.com/tesseract-ocr/tessdata_best
- EdgeTAM (Meta): https://github.com/facebookresearch/EdgeTAM
- TopFormer: https://github.com/hustvl/TopFormer
- Export ONNX de TopFormer: https://github.com/ibaiGorordo/ONNX-TopFormer-Semantic-Segmentation
- Wikipedia: https://www.wikipedia.org
- Tatoeba: https://tatoeba.org
- HPLT 2.0: https://hplt-project.org
