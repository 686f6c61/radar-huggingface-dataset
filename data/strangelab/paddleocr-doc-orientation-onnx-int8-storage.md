# strangelab/paddleocr-doc-orientation-onnx-int8-storage

## Resumen

`strangelab/paddleocr-doc-orientation-onnx-int8-storage` es una versión cuantizada a 8 bits del clasificador de orientación documental de PaddleOCR, derivada de `PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx`. Su función es determinar en qué orientación (0°, 90°, 180° o 270°) llega una página escaneada antes de pasarla por el motor de OCR, de modo que el texto se reconozca en la dirección correcta. Está pensado para integrarse en el pipeline `doc_preprocessor` de PaddleOCR mediante ONNX Runtime en CPU.

El interés de este checkpoint es la relación entre tamaño y precisión: el grafo ONNX oficial pesa 6,79 MB y esta variante con almacenamiento de pesos en int8 pesa 1,87 MB, un 72,5 % menos. Según las mediciones del autor, ambos grafos producen decisiones idénticas en las 932 vistas evaluadas (732 de libros, manuales y horarios, y 200 de formularios FUNSD), con 730/732 y 199/200 aciertos respectivamente.

El modelo es una red convolucional ligera de la familia PP-LCNet, orientada a clasificación de imágenes, con licencia Apache 2.0. No es un modelo generativo: no maneja contexto textual, no admite tool calling ni razonamiento multi-paso; es un componente puntual de un pipeline de digitalización documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-LCNet (red convolucional ligera de clasificación de imágenes), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | Almacenamiento de pesos en int8 (8-bit weight storage); ONNX Runtime reconstruye los pesos para inferencia en FP32 |
| Idiomas soportados | no disponibles (la tarea es de orientación de imagen, independiente del idioma del texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo + manifiesto `manifest.json` para uso en navegador) |
| Tarea (pipeline) | image-classification |
| Clases de salida | 4 orientaciones: 0°, 90°, 180°, 270° |
| Tamano del modelo | 1,87 MB (frente a 6,79 MB del ONNX oficial) |
| Libreria | PaddleOCR |
| Modelo base | PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura es PP-LCNet, una red convolucional diseñada para clasificación de imágenes con bajo coste computacional. En este caso se emplea como clasificador de cuatro clases para orientación documental. El checkpoint no se ha entrenado desde cero: es una cuantización del modelo oficial `PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx`, en la que los pesos se almacenan en int8 y ONNX Runtime los reconstruye a FP32 durante la inferencia. El preprocesado de imagen es el original de PaddleOCR.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o imágenes vistas, ni sobre técnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de imagen). El autor documenta únicamente la evaluación del checkpoint cuantizado frente al oficial, con decisiones idénticas en todas las vistas probadas, y una latencia mediana en caliente de aproximadamente 4,0 ms por inferencia en un hilo de CPU Apple M4, excluyendo el preprocesado de imagen.

## Capacidades

- Clasificación de orientación documental en cuatro clases (0°, 90°, 180°, 270°) sobre páginas escaneadas o fotografías de documentos.
- Integración directa en el pipeline `doc_preprocessor` de PaddleOCR para enderezar páginas antes del OCR.
- Uso como clasificador independiente mediante `doc_img_orientation_classification`.
- Ejecución en CPU con ONNX Runtime (versión probada 1.32.0), sin necesidad de GPU.
- Ejecución en navegador mediante ONNX Runtime Web (probado con la versión 1.27.0) y el SDK JavaScript `web-sdk-pp-lcnet-x1-0-doc-ori` 0.2.0, usando el `manifest.json` incluido con comprobación de checksum.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: su única salida es una etiqueta de orientación.

## Casos de uso

- Digitalización de archivo histórico: enderezar páginas de libros escaneados en lotes antes de pasarlas por OCR. El modelo se aplica como paso previo en `doc_preprocessor`; en la prueba del autor con 12 páginas en cuatro orientaciones, Tesseract recuperó el 86,87 % de palabras de referencia tras la corrección frente al 24,70 % sin corregir.
- Procesamiento de formularios administrativos: clasificar la orientación de formularios tipo FUNSD (199/200 vistas correctas en la evaluación) antes de la extracción de campos con OCR.
- Pipeline de captura móvil: fotografías de documentos tomadas en cualquier dirección se normalizan en el dispositivo o en servidor antes del reconocimiento, reduciendo fallos de OCR por páginas invertidas o giradas.
- OCR en el navegador: aplicaciones web que procesan documentos localmente sin enviar imágenes a un servidor, usando ONNX Runtime Web y el manifiesto incluido; el autor verificó en Chrome con WASM la carga del grafo, la verificación del checksum y la devolución de 180° en la imagen de ejemplo de Paddle.
- Despliegue en entornos con recursos limitados: al pesar 1,87 MB y ejecutarse en CPU con unos 4 ms por inferencia en caliente, es apto para contenedores pequeños, dispositivos embebidos o funciones serverless donde el modelo oficial de 6,79 MB resulta excesivo.
- Preprocesado en pipelines de digitalización masiva: ahorro de 4,92 MB por descarga para usuarios de PaddleOCR que obtienen el modelo de orientación por separado, relevante en despliegues con muchos nodos o en distribución a clientes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de prueba "Strange Lab test — PaddleOCR CPU. Rotated views include multiple orientations of each page":

| Metrica | ONNX oficial | Compacto int8 |
|---|---:|---:|
| Tamano de descarga del modelo (MB) | 6,79 | 1,87 |
| Angulos correctos en libros, manuales y horarios (de 732) | 730 | 730 |
| Angulos correctos en formularios FUNSD (de 200) | 199 | 199 |

Notas de la evaluacion del autor:
- 183 paginas de cuatro libros historicos, seis manuales y tres horarios publicos, cada una en cuatro orientaciones (732 vistas). Ambos modelos dieron respuestas identicas y fallaron en dos vistas de la misma pagina de horario.
- 50 formularios de test de FUNSD, cuatro vistas cada uno (200 vistas). Ambos modelos acertaron 199 y coincidieron en todas las decisiones.
- Latencia mediana en caliente de unos 4,0 ms en un hilo de CPU Apple M4, excluyendo preprocesado, para ambos modelos.
- En un subconjunto de 12 paginas en cuatro orientaciones (48 entradas), PaddleOCR genero imagenes corregidas identicas con ambos modelos; Tesseract recupero el 86,87 % de palabras de referencia frente al 24,70 % sin correccion de orientacion.
- Comparacion con OnnxTR (clasificador de 1,72 MB): dos versiones de 8 bits publicadas identificaron 200/200 vistas de formularios con el cargador de OnnxTR y obtuvieron 671 y 693 aciertos sobre las 732 vistas de libros, manuales y horarios. La forma de entrada, el nombre de entrada y el preprocesado de OnnxTR difieren de los de PaddleOCR.

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto y probado (ONNX Runtime 1.32.0 en CPU). No requiere GPU.
- VRAM: no aplica en el uso documentado; el modelo pesa 1,87 MB y se ejecuta en memoria del sistema.
- Latencia: aproximadamente 4,0 ms medianos en caliente en un hilo de CPU Apple M4, sin contar el preprocesado de imagen.
- Cabe en cualquier equipo, incluidos dispositivos embebidos y navegadores; en navegador, la carga en frio descarga ademas unos 26,83 MB de codigo WASM de ONNX Runtime Web.
- Despliegue: PaddleOCR 3.7.0 con PaddleX 3.7.2 y ONNX Runtime 1.32.0; tambien ONNX Runtime Web 1.27.0 con el SDK JavaScript 0.2.0. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Dependencias: instalar PaddleOCR por primera vez implica descargar sus dependencias Python, ademas del modelo.

## Comparativa con modelos similares

| Modelo | Tamano | Clases | Aciertos en 732 vistas (libros/manuales/horarios) | Aciertos en 200 vistas FUNSD | Licencia | Notas |
|---|---:|---:|---:|---:|---|---|
| Este checkpoint (PP-LCNet int8) | 1,87 MB | 4 | 730 | 199 | Apache 2.0 | Mismo preprocesado que PaddleOCR; decisiones identicas al ONNX oficial |
| PaddleOCR ONNX oficial (PP-LCNet x1.0 doc ori) | 6,79 MB | 4 | 730 | 199 | no disponible en la informacion | Grafo de referencia sin cuantizar |
| OnnxTR clasificador 8 bits (version 1) | 1,72 MB | 4 | 671 | 200 | no disponible en la informacion | Cargador, forma de entrada y preprocesado distintos |
| OnnxTR clasificador 8 bits (version 2) | 1,72 MB | 4 | 693 | 200 | no disponible en la informacion | Cargador, forma de entrada y preprocesado distintos |

## Limitaciones y advertencias

- La evaluacion cubre tipos de documento muestreados (libros historicos, manuales, horarios y formularios FUNSD); no hay garantia de comportamiento equivalente en otros dominios documentales.
- Ambos modelos fallaron en dos vistas de la misma pagina de horario, lo que sugiere confusiones puntuales en paginas con maquetacion densa o poco texto.
- Las metricas del model-index estan marcadas como no verificadas y proceden de mediciones del propio autor.
- El ahorro del 72,5 % se refiere solo al archivo del modelo; la instalacion inicial de PaddleOCR y sus dependencias anade descargas adicionales.
- La cuantizacion afecta al almacenamiento: los pesos se reconstruyen a FP32 en inferencia, por lo que no se documenta una ganancia de velocidad frente al modelo oficial (latencia practicamente identica en la medicion del autor).
- En navegador, la carga en frio descarga unos 26,83 MB de runtime WASM adicionales, muy superior al peso del modelo.
- Es un clasificador de cuatro clases: no corrige perspectiva, no endereza texto en columnas ni detecta idioma; para esos casos hace falta el resto del pipeline de PaddleOCR.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de PaddleOCR deben cumplir sus propias condiciones; no se detalla la licencia de OnnxTR en la informacion disponible.
- El repositorio figura con 0,0 GB de tamano y 125 descargas; no hay evidencia de mantenimiento continuado mas alla de la actualizacion de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/paddleocr-doc-orientation-onnx-int8-storage
- Model card y mediciones (commit referenciado): https://huggingface.co/strangelab/paddleocr-doc-orientation-onnx-int8-storage/blob/b61f41cf649aeeab601e71f3d2ecc800cb01e4e8/README.md
- Modelo base: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx
- SDK JavaScript y configuracion del runtime: https://github.com/chenmohan123/web-sdk-PP-LCNet_x1_0_doc_ori
- OnnxTR (comparativa): https://github.com/felixdittrich92/OnnxTR
- FUNSD (dataset de formularios): https://guillaumejaume.github.io/FUNSD/
- Imagen de ejemplo de PaddleOCR: https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/img_rot180_demo.jpg
