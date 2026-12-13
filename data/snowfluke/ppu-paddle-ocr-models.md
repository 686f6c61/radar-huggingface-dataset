# snowfluke/ppu-paddle-ocr-models

## Resumen

`ppu-paddle-ocr-models` es un repositorio de modelos ONNX que empaqueta la familia completa PP-OCR de PaddleOCR (versiones v3, v4, v5 y la recién incorporada v6), junto con modelos auxiliares de análisis de layout documental, corrección de orientación, rectificación de documentos deformados, reconocimiento de tablas y reconocimiento de fórmulas matemáticas. No es un modelo generativo único, sino una colección de artefactos de inferencia pensados para ser consumidos por la librería `ppu-paddle-ocr`, un cliente TypeScript/JavaScript que resuelve las rutas de estos modelos en tiempo de ejecución.

El problema que resuelve es la distribución fiable de los pesos de OCR: los modelos originales viven en la infraestructura de PaddleOCR y en repositorios Git LFS con presupuestos de ancho de banda que pueden agotarse y cortar descargas. Este repositorio actúa como espejo en Hugging Face con CDN, sirviendo pesos y diccionarios desde una única base de URL, y añade variantes pre-serializadas en el formato FlatBuffers nativo de ONNX Runtime (`.ort`) que reducen el tiempo de creación de sesión de unos 24 ms a unos 7 ms en un Apple M1, con salida idéntica byte a byte.

La relevancia actual viene de la incorporación de PP-OCRv6 (variantes tiny, small y medium para detección y reconocimiento), que renueva la línea de modelos ligeros de PaddleOCR, y de la cobertura multilingüe por scripts (árabe, cirílico, devanagari, griego, eslavo, japonés, coreano, latino, tamil, telugu, tailandés) además de modelos específicos para inglés. El repositorio ocupa 2,9 GB y está publicado bajo licencia Apache 2.0, salvo el modelo de fórmulas que arrastra su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN para detección (DB, familia PP-OCR) y CNN + cabeza CTC para reconocimiento; transformers encoder-decoder para el modelo de fórmulas (pix2text-mfr); CNNs específicas para layout (PP-DocLayoutV2/V3/V4) y corrección (PP-LCNet, UVDoc, ArbDR) |
| Parametros totales | no disponible (repositorio con múltiples modelos; no se publica el recuento por variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión, sin ventana de contexto textual; la entrada es imagen) |
| Tipos de cuantizacion | ONNX en FP32 por defecto; variantes INT8 disponibles para `en_PP-OCRv5_mobile_rec_infer` (`_int8.onnx`) y para el modelo de fórmulas (`pix2text-mfr-int8`) |
| Idiomas soportados | Multilingüe por scripts: árabe, cirílico, devanagari, griego, eslavo, japonés, coreano, latino, tamil, telugu, tailandés, hebreo (carpeta presente), inglés; el modelo base PP-OCRv5/v6 cubre chino e inglés |
| Licencia | Apache 2.0 (el modelo de fórmulas tiene licencia propia, ver `LICENSE-pix2text-mfr`) |
| Formato de pesos | ONNX (`.onnx`) y ONNX Runtime FlatBuffers (`.ort`); diccionarios en `.txt`; tokenizer en `.json` para el modelo de fórmulas |

## Arquitectura y entrenamiento

El repositorio agrupa pipelines de OCR clásicos de PaddleOCR, no un modelo fundacional. La detección de texto usa la familia PP-OCR det (arquitectura basada en DB, Differentiable Binarization, sobre backbone ligero), con variantes mobile y server en v4 y v5, y variantes tiny, small y medium en v6. El reconocimiento usa la familia PP-OCR rec, con backbone convolucional y cabeza de clasificación CTC sobre un diccionario de caracteres específico por script; existen variantes mobile y server, y en v6 tres escalas (tiny, small, medium). Los modelos de layout (PP-DocLayoutV2, V3, V4) detectan regiones documentales con etiquetas en ficheros `_labels.txt`. Los modelos de corrección cubren orientación de línea de texto y de documento (PP-LCNet x0.25 y x1.0), rectificación de documentos deformados (UVDoc y UVDoc_grid) y corrección de curvatura (ArbDR con subredes cnet, fnet y lnet). El modelo de fórmulas es un encoder-decoder tipo transformer (pix2text-mfr) con tokenizer propio y variante INT8 con decoder y decoder_with_past separados para decodificación incremental.

No se publican en la información disponible los volúmenes de datos de entrenamiento, la composición de los datasets ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicable en OCR). La innovación técnica destacable de este repositorio no está en el entrenamiento sino en la distribución y el empaquetado: los ficheros `.ort` son los mismos grafos pre-serializados en FlatBuffers de ONNX Runtime, lo que acelera la creación de sesión entre 3 y 5 veces y exige cargarlos con `graphOptimizationLevel: "disabled"` para evitar que ORT reoptimice un grafo ya optimizado. También se incluye un directorio `convert` con scripts en Python (gestionados con `uv`) para convertir pesos Paddle a ONNX.

## Capacidades

- Detección de regiones de texto en imágenes (text detection) con modelos de escala mobile, server, tiny, small y medium.
- Reconocimiento de texto (text recognition) sobre recortes de línea, con salida de cadena de caracteres según diccionario.
- OCR multilingüe por script: árabe, cirílico, devanagari, griego, eslavo, japonés, coreano, latino, tamil, telugu, tailandés, hebreo e inglés.
- Análisis de layout documental con PP-DocLayoutV2, V3 y V4, que clasifican regiones (texto, tablas, figuras, etc.) según etiquetas en ficheros de labels.
- Corrección de orientación de línea de texto y de página completa (PP-LCNet x0.25 y x1.0).
- Rectificación de documentos deformados o curvados (UVDoc, UVDoc_grid, ArbDR).
- Reconocimiento de fórmulas matemáticas a partir de imagen mediante pix2text-mfr, con tokenizer y variante INT8.
- Reconocimiento de tablas (mencionado en la model card como parte de la familia, sin detalle de ficheros específicos en el árbol mostrado).
- Ejecución en ONNX Runtime, con formatos `.onnx` y `.ort`, lo que permite despliegue en Node.js, navegador y entornos nativos sin dependencia de Paddle.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un pipeline de visión, no un modelo de lenguaje.

## Casos de uso

- Digitalización de facturas y albaranes en back office: encadenar PP-DocLayoutV4 para segmentar regiones, PP-OCRv6_small_det para localizar líneas y PP-OCRv6_small_rec para transcribir, con el modelo de corrección de orientación previo para escaneos girados. La combinación cubre documentos heterogéneos sin reentrenamiento.
- Extracción de texto en aplicaciones web o Electron sin backend Python: al ser ONNX puro, el pipeline se ejecuta con `onnxruntime-web` o `onnxruntime-node` dentro de la librería `ppu-paddle-ocr`, evitando levantar un servicio Paddle independiente.
- Procesamiento de documentación multilingüe en archivos históricos o administrativos: seleccionar el modelo de reconocimiento por script (latino, cirílico, árabe, devanagari) según el idioma detectado y usar el diccionario correspondiente, lo que permite cubrir fondos documentales mixtos con un solo runtime.
- Lectura de fórmulas científicas en artículos y apuntes: el modelo pix2text-mfr convierte recortes de ecuaciones a representación textual, útil para indexar papers o digitalizar cuadernos técnicos; la variante INT8 reduce el coste en CPU.
- Corrección de fotos de móvil antes de OCR: aplicar UVDoc o ArbDR para rectificar páginas curvadas y PP-LCNet x1.0 para enderezar la orientación del documento, mejorando la tasa de acierto del reconocedor en capturas no profesionales.
- Automatización de matrículas, carteles o señalética en entornos con recursos limitados: los modelos tiny y mobile de detección y reconocimiento caben en CPU y permiten inferencia en dispositivos edge o en contenedores sin GPU.
- Preprocesado para pipelines RAG documental: usar layout más OCR para generar texto plano y coordenadas de regiones que luego se indexan en un motor de búsqueda vectorial, manteniendo la estructura de tablas y secciones.
- Migración desde PaddleOCR en producción: el repositorio permite fijar versiones de pesos y diccionarios con una URL base estable en Hugging Face, lo que simplifica la reproducibilidad de builds y evita roturas por cambios en el CDN original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una métrica de rendimiento de carga: la creación de sesión con ficheros `.ort` baja de aproximadamente 24 ms a aproximadamente 7 ms en un Apple M1, con salida idéntica byte a byte respecto al `.onnx` equivalente.

## Requisitos de hardware

- VRAM estimada: no disponible por variante. Los modelos de detección y reconocimiento mobile/tiny están diseñados para ejecución en CPU; los modelos server y medium requieren más memoria pero no se publica cifra.
- GPU recomendadas: no se especifican. Al ser ONNX Runtime, funcionan con CUDA, TensorRT, DirectML, CoreML y CPU; una RTX 4090 o A100 no son necesarias para las variantes mobile, y las variantes server se benefician de cualquier GPU con soporte CUDA.
- Cabe en GPU de consumo: sí, las variantes mobile, tiny y small están pensadas para hardware modesto, incluyendo iGPU y CPU. Las variantes server y medium también caben en GPUs de consumo, aunque sin cifras publicadas de VRAM.
- Opciones de despliegue: ONNX Runtime (Node.js, navegador, Python, C++), con los ficheros `.ort` para carga rápida y `graphOptimizationLevel: "disabled"`. La integración de referencia es la librería `ppu-paddle-ocr`.
- Latencia y throughput: solo se documenta el tiempo de creación de sesión (aproximadamente 7 ms con `.ort` frente a aproximadamente 24 ms con `.onnx` en M1). No hay datos de latencia por imagen ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Formatos | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppu-paddle-ocr-models (este repo) | Colección OCR completa (detección, reconocimiento, layout, corrección, fórmulas) | ONNX, ORT | Multilingüe por script | Apache 2.0 (fórmulas con licencia aparte) | Hugging Face y GitHub |
| PaddleOCR original | Colección OCR de referencia | Paddle inference, conversión a ONNX | Multilingüe por script | Apache 2.0 | GitHub y web oficial |
| Tesseract | Motor OCR clásico | Modelos propios (traineddata) | Muy amplio | Apache 2.0 | GitHub y paquetes del sistema |
| EasyOCR | Pipeline OCR basado en PyTorch | PyTorch | Multilingüe | Apache 2.0 | GitHub y PyPI |

La diferencia principal frente a PaddleOCR original es el empaquetado en ONNX y ORT con espejo CDN estable; frente a Tesseract, la arquitectura basada en deep learning suele dar mejor resultado en imágenes no limpias, aunque no hay cifras comparativas publicadas en la información disponible. Frente a EasyOCR, la ventaja es la ausencia de dependencia de PyTorch en producción.

## Limitaciones y advertencias

- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; cualquier expectativa de uso como LLM es incorrecta.
- Los sesgos concretos por idioma o script no están documentados en la información disponible; la calidad varía según el modelo y diccionario elegidos, y los scripts con menos hablantes (tamil, telugu, tailandés, hebreo) tienen menos variantes publicadas.
- Riesgo de error de reconocimiento en textos con tipografías decorativas, baja resolución, ruido o dominios especializados; no se publican tasas de error por variante.
- El modelo de fórmulas (`pix2text-mfr`) tiene licencia propia distinta de Apache 2.0; hay que revisar `LICENSE-pix2text-mfr` antes de uso comercial.
- La carpeta de hebreo aparece truncada en el árbol mostrado y no se detalla su contenido completo; conviene verificar los ficheros antes de depender de ella.
- Los ficheros `.ort` requieren cargarse con la optimización de grafo desactivada; hacerlo de otro modo puede degradar el rendimiento o alterar el comportamiento esperado.
- El repositorio se actualiza mediante un flujo automatizado que sube solo lo que cambia; para producción conviene fijar revisiones concretas en lugar de apuntar a `main`.
- Al ser un espejo, la fuente de verdad técnica sigue siendo PaddleOCR; las mejoras y correcciones llegan con retraso respecto al proyecto original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snowfluke/ppu-paddle-ocr-models
- Librería cliente `ppu-paddle-ocr`: https://github.com/PT-Perkasa-Pilar-Utama/ppu-paddle-ocr
- Repositorio de modelos en GitHub: https://github.com/PT-Perkasa-Pilar-Utama/ppu-paddle-ocr-models
- Documentación oficial de PaddleOCR: https://www.paddleocr.ai/main/en/index.html
