# strangelab/paddleocr-doc-orientation-onnx-int8-storage

## Resumen

Este repositorio contiene una versión compacta y cuantizada del clasificador de orientación de documentos de PaddleOCR, derivado de `PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx`. Lo publica Strange Lab y su función es determinar en qué ángulo está girada una página escaneada (0°, 90°, 180° o 270°) antes de pasarla por el motor de OCR, de modo que el texto se reconozca en la orientación correcta. Es una pieza auxiliar dentro de un pipeline de digitalización de documentos, no un modelo generativo.

La aportación principal es el tamaño: el grafo ONNX pasa de 6,79 MB a 1,87 MB (un 72,5% menos) gracias a la conversión de 31 tensores de pesos convolucionales a almacenamiento entero de 8 bits con una escala por canal de salida. La primera convolución, el clasificador, los sesgos y los parámetros de normalización conservan su precisión original, y el grafo mantiene las cuatro probabilidades de salida en FP32.

El modelo es relevante para quienes despliegan PaddleOCR en CPU o en navegador, ya que reduce la descarga del clasificador de orientación en 4,92 MB y funciona con el mismo motor ONNX Runtime y el mismo preprocesado de imagen que la versión oficial. Según las pruebas del autor, las decisiones del modelo compacto y del oficial son idénticas en todas las vistas evaluadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PP-LCNet x1.0 (CNN ligera de clasificación de imágenes), exportada a ONNX opset 9 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | almacenamiento de pesos en int8 con escala por canal de salida; inferencia en FP32 tras reconstrucción de pesos |
| Idiomas soportados | no disponible (independiente del idioma del documento) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo único con pesos int8 almacenados), más `manifest.json` para uso en navegador |

## Arquitectura y entrenamiento

Se trata de una red convolucional PP-LCNet x1.0 orientada a clasificación de imágenes de documentos, con cuatro clases de salida correspondientes a los ángulos 0°, 90°, 180° y 270°. No hay información en la model card sobre el dataset de entrenamiento original, el número de tokens o imágenes, ni sobre el uso de RLHF o ajuste fino; esos datos pertenecen al modelo base de PaddlePaddle y no se detallan aquí.

La modificación de Strange Lab es puramente de compresión: convierte 31 tensores de pesos convolucionales a enteros con signo de 8 bits con una escala independiente por canal de salida, dejando en precisión original la primera convolución, el clasificador final, los sesgos y los parámetros de normalización. El grafo resultante conserva el preprocesado de imagen original de PaddleOCR y emite cuatro probabilidades en FP32. No se indica que se haya reentrenado el modelo ni ajustado tras la cuantización.

## Capacidades

- Clasificación de orientación de páginas escaneadas en cuatro clases: 0°, 90°, 180° y 270°.
- Integración directa con el motor ONNX Runtime de PaddleOCR mediante el flag de directorio de modelo.
- Uso como clasificador independiente (`doc_img_orientation_classification`) o como etapa previa del preprocesador de documentos.
- Ejecución en navegador mediante el SDK JavaScript publicado y ONNX Runtime Web (WASM).
- Preprocesado de imagen idéntico al del modelo oficial, sin necesidad de adaptar el pipeline existente.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües; es exclusivamente un clasificador de imágenes.

## Casos de uso

- Digitalización masiva de archivos: colocar esta etapa antes del OCR para girar automáticamente páginas escaneadas en cualquier orientación, con un coste de descarga de solo 1,87 MB por instancia.
- OCR en el navegador: usar el SDK JavaScript y el manifiesto incluido para clasificar la orientación de un archivo subido por el usuario sin enviar la imagen a un servidor, útil en aplicaciones de escaneo web.
- Pipelines de PaddleOCR en CPU: sustituir el modelo oficial por este checkpoint en el flag `--doc_orientation_classify_model_dir` sin cambiar el resto del código, reduciendo el tamaño del despliegue.
- Procesamiento de formularios escaneados: el autor reporta 199 de 200 vistas correctas en el conjunto FUNSD, lo que lo hace adecuado para digitalizar formularios administrativos antes de la extracción de campos.
- Digitalización de libros y manuales históricos: con 730 de 732 vistas correctas en las pruebas del autor sobre libros, manuales y horarios, encaja en proyectos de archivo que necesitan corregir orientación antes de un OCR posterior.
- Despliegues con recursos limitados o contenedores pequeños: al ocupar menos de 2 MB, es viable en entornos donde el tamaño de la imagen de contenedor o el ancho de banda de descarga es crítico.
- Corrección previa a Tesseract u otros motores: el autor reporta que, con las imágenes corregidas, Tesseract recupera el 86,87% de las palabras de referencia frente al 24,70% sin corregir la orientación.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Evaluación (CPU) | ONNX oficial | ONNX compacto |
|---|---:|---:|
| Tamaño de descarga | 6,79 MB | 1,87 MB |
| Ángulos correctos en vistas de libros, manuales y horarios | 730 / 732 | 730 / 732 |
| Ángulos correctos en vistas de formularios FUNSD | 199 / 200 | 199 / 200 |
| Latencia de inferencia en caliente (1 hilo, Apple M4, sin preprocesado) | ~4,0 ms | ~4,0 ms |

Cada página de origen se probó en cuatro orientaciones. El autor indica que ambos modelos tomaron decisiones idénticas en todas las vistas evaluadas. En un subconjunto de 12 páginas con cuatro orientaciones cada una, PaddleOCR generó imágenes corregidas idénticas con ambos modelos en las 48 entradas. Como referencia, el autor menciona que OnnxTR ofrece un clasificador de 1,72 MB cuyas dos versiones de 8 bits publicadas acertaron 200 de 200 vistas de formularios y entre 671 y 693 de las 732 vistas de libros, manuales y horarios, aunque con forma de entrada, nombre de entrada y preprocesado distintos.

## Requisitos de hardware

- VRAM: no aplica en la mayoría de despliegues; el modelo está pensado para CPU y navegador. En GPU el consumo es mínimo por el tamaño del grafo.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime sirve, aunque el caso de uso declarado es CPU.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Despliegue: PaddleOCR 3.7.0 con PaddleX 3.7.2 y ONNX Runtime 1.32.0 (probado en Python 3.12), o el SDK JavaScript `web-sdk-pp-lcnet-x1-0-doc-ori` con ONNX Runtime Web 1.27.0 en el navegador.
- Latencia: aproximadamente 4,0 ms de mediana en inferencia en caliente con un hilo de CPU en Apple M4, excluyendo el preprocesado de imagen.
- Navegador: la prueba en Chrome con WASM descargó además 26,83 MB de código del runtime WASM en carga en frío.

## Comparativa con modelos similares

| Modelo | Tamaño | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Este modelo (PP-LCNet x1.0 doc ori, int8) | 1,87 MB | ONNX, almacenamiento int8, preprocesado PaddleOCR | Apache 2.0 | Hugging Face |
| PaddleOCR PP-LCNet x1.0 doc ori (oficial ONNX) | 6,79 MB | ONNX FP32, preprocesado PaddleOCR | Apache 2.0 | Hugging Face |
| OnnxTR clasificador de orientación | 1,72 MB | ONNX, versiones de 8 bits, preprocesado propio | no disponible en la información proporcionada | Repositorio OnnxTR |

En precisión, este modelo y el oficial de PaddleOCR empatan en las pruebas del autor (730/732 y 199/200). Frente a OnnxTR, el modelo de este repositorio acierta más en las vistas de libros, manuales y horarios (730 frente a 671-693), aunque la comparación no es directa porque el preprocesado y la forma de entrada difieren.

## Limitaciones y advertencias

- Solo clasifica cuatro orientaciones; no corrige perspectiva, deformaciones ni recortes.
- La evaluación se limita a tipos de documento muestreados (libros históricos, manuales, horarios y formularios FUNSD); el rendimiento en otros dominios no está documentado.
- El ahorro de 4,92 MB corresponde solo al archivo del modelo; una instalación nueva de Python sigue requiriendo las dependencias de PaddleOCR y ONNX Runtime.
- En navegador, la carga en frío implica descargar unos 26,83 MB de runtime WASM adicionales.
- No hay información sobre sesgos, ya que es un clasificador geométrico y no un modelo de lenguaje; el riesgo de alucinación no aplica en el sentido habitual, pero sí puede producir clasificaciones erróneas en páginas ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia del modelo base de PaddlePaddle.
- Los datos de rendimiento provienen del propio autor del repositorio y no de una evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/paddleocr-doc-orientation-onnx-int8-storage
- Modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx
- Revisión fijada del modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx/tree/7330ab7039123e46af2dc03154b9969aa412c61d
- SDK y runtime en navegador: https://github.com/chenmohan123/web-sdk-PP-LCNet_x1_0_doc_ori
- OnnxTR: https://github.com/felixdittrich92/OnnxTR
- Conjunto FUNSD: https://guillaumejaume.github.io/FUNSD/
- Imagen de ejemplo de PaddleOCR: https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/img_rot180_demo.jpg
