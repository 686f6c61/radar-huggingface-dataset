# strangelab/paddleocr-doc-orientation-onnx-int8-storage

## Resumen

Este repositorio contiene una versión cuantizada a int8 del clasificador de orientación documental de PaddleOCR, basado en la arquitectura PP-LCNet x1.0. El modelo original lo desarrolla PaddlePaddle, y esta variante la publica el usuario strangelab (Strange Lab). Su función es determinar la rotación de una página escaneada entre cuatro posibles orientaciones (0°, 90°, 180° y 270°) para enderezarla antes de pasarla por un motor OCR, un paso previo habitual en pipelines de digitalización de documentos.

La relevancia de esta ficha no está en el modelo en sí (es un clasificador de imagen pequeño y especializado), sino en el ejercicio de compresión: se han convertido 31 tensores de pesos convolucionales a almacenamiento de 8 bits con una escala por canal de salida, reduciendo el fichero de 6,79 MB a 1,87 MB (un 72,5 % menos) sin que, según las mediciones del autor, cambien las decisiones de clasificación respecto al grafo oficial en las pruebas realizadas.

Se distribuye como grafo ONNX (opset 9) compatible con el motor ONNX Runtime de PaddleOCR y con un SDK JavaScript para ejecución en navegador vía WASM. La licencia es Apache 2.0 y el modelo base es `PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-LCNet x1.0 (CNN ligera de clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | int8 en almacenamiento de pesos (31 tensores convolucionales, escala por canal de salida); inferencia en FP32 tras reconstrucción por ONNX Runtime |
| Idiomas soportados | no disponible (no procesa texto; clasifica orientación de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 9), con manifiesto JSON para el SDK web |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes basado en PP-LCNet x1.0, una red convolucional ligera diseñada por PaddlePaddle para tareas de visión de bajo coste computacional. La tarea concreta es una clasificación de cuatro clases que predice el ángulo de rotación de un documento (0°, 90°, 180° o 270°). La salida del grafo son cuatro probabilidades en FP32.

No se ha reentrenado el modelo: esta publicación es una conversión de precisión del checkpoint oficial. Strange Lab transformó 31 tensores de pesos convolucionales a almacenamiento entero de 8 bits con una escala independiente por canal de salida, mientras que la primera convolución, el clasificador, los sesgos y los parámetros de normalización conservan su precisión original. El grafo mantiene el preprocesado de imagen original de PaddleOCR. No hay información disponible sobre el dataset de entrenamiento original, el número de imágenes ni si hubo ajuste fino posterior.

## Capacidades

- Clasificación de orientación documental en cuatro clases: 0°, 90°, 180° y 270°.
- Integración directa con el motor ONNX Runtime de PaddleOCR mediante el flag `--doc_orientation_classify_model_dir`.
- Uso como clasificador independiente a través de `paddleocr doc_img_orientation_classification`.
- Ejecución en navegador mediante el SDK JavaScript `web-sdk-pp-lcnet-x1-0-doc-ori` con backend WASM y ONNX Runtime Web.
- Verificación de integridad del grafo mediante checksum en el manifiesto del SDK web.
- No soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües: es exclusivamente un clasificador de imagen.

## Casos de uso

- Digitalización de archivos históricos: enderezar páginas escaneadas con orientaciones variables antes de pasarlas por OCR, como en el caso de los cuatro libros históricos usados en la evaluación del autor.
- Procesamiento de formularios administrativos: clasificar la orientación de formularios tipo FUNSD antes de la extracción de campos, donde el modelo acertó 199 de 200 vistas en las pruebas publicadas.
- Pipelines de OCR en producción: sustituir el grafo oficial de 6,79 MB por esta versión de 1,87 MB en entornos con restricciones de ancho de banda o almacenamiento, manteniendo las mismas decisiones de clasificación según las mediciones del autor.
- OCR en el navegador: usar el SDK WASM para clasificar la orientación de documentos subidos por el usuario sin enviar la imagen a un servidor, útil en aplicaciones de escaneo web.
- Preprocesado en dispositivos de borde: el modelo corre en CPU (un hilo de Apple M4 con inferencia en caliente de unos 4,0 ms de mediana, sin contar preprocesado), lo que permite integrarlo en flujos con hardware modesto.
- Mejora de la tasa de acierto de Tesseract: según el autor, corregir la orientación con este modelo elevó la recuperación de palabras de referencia del 24,70 % al 86,87 % en un subconjunto de 12 páginas.
- Automatización de escaneo por lotes: clasificar lotes de páginas con orientaciones mixtas y rotarlas automáticamente antes de archivarlas o indexarlas.

## Benchmarks y rendimiento

| Prueba | Vistas evaluadas | Aciertos modelo compacto | Aciertos modelo oficial | Observaciones |
|---|---|---|---|---|
| Libros históricos, manuales y horarios | 732 | 730 | 730 | Decisiones idénticas en todas las vistas; ambos fallan en dos vistas de la misma página de horario |
| FUNSD (formularios) | 200 | 199 | 199 | Decisiones idénticas en todas las vistas; cuatro vistas comparten una página fuente |
| Subconjunto de 12 páginas con 4 orientaciones | 48 | imágenes corregidas idénticas | imágenes corregidas idénticas | Tesseract recupera 86,87 % de palabras con corrección frente a 24,70 % sin corrección |
| Comparación con OnnxTR (1,72 MB, 8 bits) | 200 / 732 | — | — | OnnxTR acierta 200/200 en FUNSD y 671 y 693/732 en el conjunto de libros, manuales y horarios |

Latencia medida por el autor: mediana de aproximadamente 4,0 ms en inferencia en caliente sobre un hilo de CPU Apple M4, excluyendo el preprocesado de imagen, para ambos modelos (compacto y oficial).

## Requisitos de hardware

- VRAM: no aplica de forma significativa; el modelo es un clasificador CNN de 1,87 MB que se ejecuta en CPU por defecto.
- CPU: funciona en CPU convencional; el autor reporta unos 4,0 ms de mediana por inferencia en un hilo de Apple M4.
- GPU: no se especifican requisitos de GPU; al ser un modelo ONNX ligero, puede ejecutarse en GPU mediante ONNX Runtime si el despliegue lo requiere, pero no hay datos publicados.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo, aunque su uso típico es en CPU.
- Despliegue: PaddleOCR 3.7.0 con PaddleX 3.7.2 y ONNX Runtime 1.32.0; también SDK JavaScript con ONNX Runtime Web 1.27.0 en navegador (WASM).
- Nota de despliegue web: en carga en frío el navegador descarga además 26,83 MB de código WASM del runtime.
- Throughput: no disponible más allá de la latencia puntual reportada.

## Comparativa con modelos similares

| Modelo | Tamano | Clases | Licencia | Entorno | Rendimiento reportado |
|---|---|---|---|---|---|
| Este modelo (PP-LCNet x1.0 int8, Strange Lab) | 1,87 MB | 4 orientaciones | Apache 2.0 | PaddleOCR + ONNX Runtime, navegador | 730/732 y 199/200 vistas correctas |
| PP-LCNet x1.0 doc orientation oficial (ONNX) | 6,79 MB | 4 orientaciones | Apache 2.0 | PaddleOCR + ONNX Runtime | 730/732 y 199/200 vistas correctas |
| OnnxTR clasificador de 4 orientaciones (8 bits) | 1,72 MB | 4 orientaciones | no disponible en la información | OnnxTR | 200/200 en FUNSD; 671 y 693/732 en el conjunto mixto |

## Limitaciones y advertencias

- El ahorro del 72,5 % se refiere solo al fichero del modelo; una instalación nueva de PaddleOCR en Python requiere además todas las dependencias del framework.
- La evaluación se limita a tipos de documento muestreados (libros históricos, manuales, horarios y formularios FUNSD); no hay garantía de comportamiento en otros dominios (fotos de móvil, documentos manuscritos, páginas con ruido extremo).
- El modelo solo distingue cuatro orientaciones de 90°; no corrige inclinaciones arbitrarias ni perspectiva.
- No procesa texto ni mantiene conversación: no tiene capacidades de razonamiento, código ni tool calling.
- No se dispone de información sobre sesgos del modelo original ni sobre su dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y del SDK web de terceros utilizados.
- El SDK JavaScript y el manifiesto proceden de un autor externo (chenmohan123) y no de PaddlePaddle; su mantenimiento no está garantizado.
- La fecha de creación del repositorio (2026-11-26) y el tamaño reportado del repo (0.0 GB) deben contrastarse con el contenido real antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/paddleocr-doc-orientation-onnx-int8-storage
- Modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx
- Revisión fijada del modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx/tree/7330ab7039123e46af2dc03154b9969aa412c61d
- SDK y runtime web: https://github.com/chenmohan123/web-sdk-PP-LCNet_x1_0_doc_ori
- Dataset FUNSD: https://guillaumejaume.github.io/FUNSD/
- OnnxTR: https://github.com/felixdittrich92/OnnxTR
- Imagen de ejemplo de Paddle: https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/img_rot180_demo.jpg
