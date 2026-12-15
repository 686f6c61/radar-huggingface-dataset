# strangelab/paddleocr-doc-orientation-onnx-int8-storage

## Resumen

`paddleocr-doc-orientation-onnx-int8-storage` es una versión cuantizada a int8 del clasificador de orientación documental de cuatro clases (0°, 90°, 180° y 270°) de PaddleOCR, derivado de `PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx`. Lo publica el usuario `strangelab` y su propósito es reducir el tamaño del fichero de pesos de 6,79 MB a 1,87 MB (un 72,5 % menos) manteniendo las mismas decisiones de clasificación que el modelo oficial. Se usa como paso previo al OCR para enderezar páginas escaneadas antes de la detección y el reconocimiento de texto.

El modelo es una red convolucional PP-LCNet x1.0 de clasificación de imágenes, exportada a ONNX con almacenamiento de pesos en 8 bits. La inferencia se reconstruye a FP32 en tiempo de ejecución mediante ONNX Runtime, por lo que el ahorro afecta al tamaño en disco y a la descarga, no a la precisión numérica del cálculo. Se integra en el motor ONNX Runtime que ya utiliza PaddleOCR, sin cambios en el preprocesado de imagen original.

Su relevancia práctica es de despliegue: para aplicaciones que descargan el clasificador de orientación por separado (por ejemplo, en pipelines de digitalización o en el navegador vía WASM), el ahorro de casi 5 MB por instalación y la compatibilidad directa con el manifiesto del SDK web lo convierten en una alternativa de bajo coste al grafo oficial, con comportamiento medido idéntico en los conjuntos de prueba del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-LCNet x1.0 (CNN de clasificacion de imagenes), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | int8 (almacenamiento de pesos en 8 bits; reconstruccion a FP32 en inferencia) |
| Idiomas soportados | no disponible (clasificador de orientacion, independiente del idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con manifiesto `manifest.json` para el SDK web) |

## Arquitectura y entrenamiento

La arquitectura es PP-LCNet x1.0, una red convolucional ligera de PaddlePaddle diseñada para clasificación de imágenes en CPU. El modelo base es `PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx`, un clasificador de orientación documental de cuatro clases que predice 0°, 90°, 180° o 270°. Esta variante es una cuantización del grafo base: los pesos se almacenan en int8 y ONNX Runtime los reconstruye para inferencia en FP32, manteniendo el preprocesado de imagen original de PaddleOCR.

No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si hubo ajuste por refuerzo o preferencias; el autor no los publica en la model card. La innovación técnica destacable es exclusivamente de empaquetado: la reducción del 72,5 % del tamaño del fichero (de 6,79 MB a 1,87 MB) sin cambios en las decisiones de clasificación, verificado con comparación directa contra el grafo oficial en 932 vistas de documentos. El modelo se ejecuta con el motor ONNX Runtime de PaddleOCR (versiones probadas: `paddleocr==3.7.0`, `paddlex==3.7.2`, `onnxruntime==1.32.0`) y también mediante el SDK JavaScript `web-sdk-pp-lcnet-x1-0-doc-ori` en navegador con backend WASM (ONNX Runtime Web 1.27.0).

## Capacidades

- Clasificación de orientación documental en cuatro clases: 0°, 90°, 180° y 270°.
- Enderezado de páginas escaneadas como paso previo al OCR (integrable en el `doc_preprocessor` de PaddleOCR).
- Clasificación directa de imagen mediante el comando `doc_img_orientation_classification`.
- Ejecución en CPU con ONNX Runtime, sin GPU.
- Ejecución en navegador mediante WASM con el SDK JavaScript y el manifiesto incluido.
- Compatibilidad con el preprocesado de imagen original de PaddleOCR, sin cambios en el pipeline.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen, no un modelo de lenguaje.

## Casos de uso

- Digitalización de archivos históricos: el modelo endereza páginas de libros y manuales escaneados antes de pasarlas al OCR. En la evaluación del autor, con las imágenes corregidas Tesseract recuperó el 86,87 % de las palabras de referencia frente al 24,70 % sin corrección de orientación.
- Pipeline de OCR en producción con PaddleOCR: se sustituye el directorio del clasificador de orientación por este checkpoint (`--doc_orientation_classify_model_dir`) y se ahorran 4,92 MB por instalación sin cambiar el código ni el preprocesado.
- Procesamiento de formularios escaneados: en las 50 vistas de test de FUNSD el modelo clasificó correctamente 199 de 200 vistas, con decisiones idénticas a las del modelo oficial, lo que lo hace adecuado para lotes de formularios administrativos.
- Clasificación de orientación en el navegador: el SDK JavaScript con backend WASM carga el grafo y el manifiesto directamente desde Hugging Face y devuelve el ángulo de una imagen `Blob` o `File`, útil para aplicaciones web de escaneo sin backend.
- Despliegue en entornos con ancho de banda o almacenamiento limitados: el fichero de 1,87 MB frente a 6,79 MB reduce el coste de descarga en instalaciones distribuidas o en dispositivos embebidos que ejecutan OCR en CPU.
- Preprocesado en servidores CPU de bajo coste: con una inferencia en caliente de unos 4,0 ms de mediana en un hilo de CPU Apple M4 (sin preprocesado de imagen), el modelo es viable para procesar lotes de páginas en máquinas sin GPU.
- Normalización previa en pipelines de extracción de datos: al predecir el ángulo exacto (0/90/180/270) se puede rotar la imagen antes de la detección de texto, evitando fallos de reconocimiento en páginas giradas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por el editor):

| Metrica | ONNX oficial | Compacto (este modelo) |
|---|---|---|
| Tamano de descarga del modelo | 6,79 MB | 1,87 MB |
| Angulos correctos en libros, manuales y horarios (de 732 vistas) | 730 / 732 | 730 / 732 |
| Angulos correctos en formularios FUNSD (de 200 vistas) | 199 / 200 | 199 / 200 |

Notas de la evaluación del autor: cada página fuente se probó en cuatro orientaciones; ambos modelos dieron respuestas idénticas en las 732 vistas y en las 200 vistas de FUNSD. Los dos fallos en el conjunto de libros, manuales y horarios corresponden a dos vistas de la misma página de horario. En un subconjunto de 12 páginas con cuatro orientaciones (48 entradas), PaddleOCR produjo imágenes corregidas idénticas con ambos modelos. Latencia: mediana en caliente de aproximadamente 4,0 ms en un hilo de CPU Apple M4 para cualquiera de los dos modelos, excluyendo el preprocesado de imagen. El SDK web requiere además 26,83 MB de código WASM en una carga en frío.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para inferencia en CPU con ONNX Runtime. No se publican requisitos de GPU.
- GPU recomendadas: no disponible; el autor solo documenta ejecución en CPU (`--device cpu`) y en navegador con WASM.
- Cabe en cualquier CPU moderna: el fichero de pesos ocupa 1,87 MB y la inferencia en caliente medida es de unos 4,0 ms por imagen en un hilo de Apple M4.
- Opciones de despliegue: PaddleOCR 3.7.0 con PaddleX 3.7.2 y ONNX Runtime 1.32.0 (Python 3.12); SDK JavaScript `web-sdk-pp-lcnet-x1-0-doc-ori` 0.2.0 con ONNX Runtime Web 1.27.0 en navegador (backend WASM).
- Latencia y throughput: mediana en caliente de ~4,0 ms por imagen en un hilo de CPU Apple M4, sin incluir el preprocesado de imagen. No se publican cifras de throughput por segundo ni mediciones en otras CPUs.

## Comparativa con modelos similares

| Modelo | Tamano | Clases | Resultado en libros/manuales/horarios (732 vistas) | Resultado en FUNSD (200 vistas) | Licencia | Cargador |
|---|---|---|---|---|---|---|
| Este modelo (compacto int8) | 1,87 MB | 4 orientaciones | 730 / 732 | 199 / 200 | Apache-2.0 | PaddleOCR ONNX Runtime |
| PP-LCNet_x1_0_doc_ori_onnx oficial | 6,79 MB | 4 orientaciones | 730 / 732 | 199 / 200 | Apache-2.0 (modelo base de PaddlePaddle) | PaddleOCR ONNX Runtime |
| OnnxTR, version 8-bit (dos versiones publicadas) | 1,72 MB | 4 orientaciones | 671 y 693 / 732 | 200 / 200 | no disponible en la informacion proporcionada | OnnxTR |

El modelo oficial y esta versión compacta producen decisiones idénticas en todas las vistas probadas; la diferencia es solo el tamaño del fichero. Frente a OnnxTR, este modelo obtiene mejores resultados en el conjunto de libros, manuales y horarios (730 frente a 671 y 693), mientras que OnnxTR acierta las 200 vistas de FUNSD frente a 199 de este modelo. OnnxTR usa una forma de entrada, un nombre de entrada y un preprocesado distintos de los de PaddleOCR, por lo que no son intercambiables sin adaptar el pipeline.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo se evaluó sobre un conjunto muestreado de tipos documentales (cuatro libros históricos, seis manuales, tres horarios públicos y formularios FUNSD), por lo que su comportamiento fuera de esos tipos no está verificado.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de clasificación errónea del ángulo; el autor reporta 2 fallos de 732 vistas en libros, manuales y horarios y 1 de 200 en FUNSD.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto; es independiente del idioma. Solo distingue cuatro orientaciones (0°, 90°, 180°, 270°); no se documenta soporte para ángulos arbitrarios ni para páginas curvadas.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y aviso de licencia; el modelo base es de PaddlePaddle y la model card cita también la licencia Apache-2.0 del manifiesto del SDK.
- Caveats para producción: el ahorro del 72,5 % aplica solo al fichero del modelo; una instalación nueva de Python requiere además las dependencias (PaddleOCR, PaddleX, ONNX Runtime). En navegador, la carga en frío descarga 26,83 MB de código WASM adicional. Los resultados de benchmarks están declarados por el autor y marcados como no verificados. La inferencia reconstruye los pesos a FP32, por lo que no se obtiene ahorro de memoria en tiempo de ejecución, solo de almacenamiento y descarga.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/paddleocr-doc-orientation-onnx-int8-storage
- Model card (mediciones y limitaciones): https://huggingface.co/strangelab/paddleocr-doc-orientation-onnx-int8-storage/blob/b61f41cf649aeeab601e71f3d2ecc800cb01e4e8/README.md
- Modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx
- SDK y configuración del runtime web: https://github.com/chenmohan123/web-sdk-PP-LCNet_x1_0_doc_ori
- Conjunto FUNSD: https://guillaumejaume.github.io/FUNSD/
- OnnxTR (alternativa comparable): https://github.com/felixdittrich92/OnnxTR
- Imagen de ejemplo de PaddleOCR: https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/img_rot180_demo.jpg
