# reyrodrigues/PP-OCRv5-Mobile-EN-ONNX

## Resumen

PP-OCRv5-Mobile-EN-ONNX es un paquete de exportaciones ONNX de los modelos móviles de PaddleOCR PP-OCRv5 para detección de líneas de texto y reconocimiento de texto en inglés. Lo publica el usuario reyrodrigues como espejo de los ficheros de RapidOCR 3.10 (ModelScope `RapidAI/RapidOCR`, versión `v3.10.0`), convertidos a partir de PaddleOCR. El objetivo es facilitar su uso en dispositivos y entornos sin dependencias de PaddlePaddle, ejecutando la inferencia directamente sobre runtime ONNX.

El repositorio incluye dos ficheros: un detector de líneas de texto basado en DB (4.819.576 bytes) y un reconocedor de texto inglés basado en CTC (7.872.351 bytes). El reconocedor almacena su lista de caracteres en la clave de metadatos ONNX `character`, con las clases ordenadas como blank CTC, lista de caracteres y espacio. El pipeline declarado es image-to-text y los idiomas soportados se limitan al inglés.

Es relevante para desarrolladores que necesitan un pipeline OCR ligero, reproducible y verificable (se publican hashes SHA-256 de ambos ficheros) para aplicaciones on-device, extracción documental o procesamiento en el borde, sin depender del stack completo de PaddleOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DB (text-line detector) + reconocedor CTC, exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son ONNX sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`ch_PP-OCRv5_det_mobile.onnx`, `en_PP-OCRv5_rec_mobile.onnx`) |

## Arquitectura y entrenamiento

El paquete contiene dos redes independientes que se encadenan en un pipeline OCR clasico. El detector es un modelo mobile de PP-OCRv5 basado en DB (Differentiable Binarization), que localiza lineas de texto sobre la imagen. El reconocedor es un modelo mobile de PP-OCRv5 con cabeza CTC, especializado en texto en ingles, con altura de entrada de 48 píxeles.

Los pesos son conversiones byte a byte de los publicados por RapidOCR 3.10 (ModelScope `RapidAI/RapidOCR`, `v3.10.0`), a su vez derivados de PaddleOCR PP-OCRv5. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; se trata de modelos discriminativos de vision, no de modelos generativos de lenguaje.

El preprocesado y postprocesado siguen la convencion de RapidOCR (`ch_ppocr_det` / `ch_ppocr_rec`): entrada BGR normalizada con media y desviacion tipica de 0.5; lado corto de la imagen de entrada del detector de al menos 736 píxeles, con lados múltiplos de 32; umbral de 0.3, umbral de caja de 0.5 y unclip ratio de 1.6; altura de 48 para el reconocedor.

## Capacidades

- Deteccion de lineas de texto en imagenes mediante el modelo DB.
- Reconocimiento de texto en ingles mediante el modelo CTC.
- Pipeline completo image-to-text: deteccion de cajas y transcripcion de cada linea.
- Ejecucion via runtime ONNX, sin necesidad de PaddlePaddle.
- Integracion en aplicaciones on-device o en el borde gracias al tamano reducido de ambos ficheros.
- Verificacion de integridad mediante hashes SHA-256 publicados.
- No dispone de soporte multilingue: el reconocedor esta especializado en ingles.
- No dispone de tool calling, agentes ni modos de razonamiento: es un modelo OCR, no un LLM.

## Casos de uso

- Digitalizacion de documentos en el dispositivo: ejecutar el detector y el reconocedor con ONNX Runtime en movil o escritorio para extraer texto de facturas, formularios o tickets en ingles sin enviar imagenes a la nube.
- Pipelines de extraccion documental en backend: integrar los dos ONNX en un servicio que reciba imagenes y devuelva lineas de texto con sus cajas, aprovechando el preprocesado documentado (lado corto >= 736, umbrales 0.3/0.5, unclip 1.6) para reproducir resultados.
- Procesamiento en el borde con recursos limitados: el detector ocupa ~4,8 MB y el reconocedor ~7,9 MB, lo que permite desplegarlos en dispositivos con poca memoria y sin GPU dedicada.
- Verificacion de integridad en cadena de suministro: los hashes SHA-256 publicados permiten comprobar que los ficheros ONNX son identicos a los de RapidOCR 3.10 antes de desplegarlos en produccion.
- OCR de capturas y fotos en aplicaciones de accesibilidad: transcribir texto en ingles de imagenes capturadas por el usuario para lectores de pantalla o busqueda local.
- Indexacion de archivos escaneados en ingles: extraer texto de PDFs convertidos a imagen para alimentar un motor de busqueda o un sistema RAG, usando el pipeline deteccion + reconocimiento como etapa previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los ficheros (~12,7 MB en total) el modelo es apto para CPU y para GPUs de gama baja.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100 o H100) puede ejecutarlo, aunque el modelo esta disenado para entornos moviles y de borde.
- Cabe en GPU consumer: si, en cualquier GPU consumer con ONNX Runtime; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, NNAPI), integracion con RapidOCR, y conversiones adicionales a otros formatos compatibles con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv5-Mobile-EN-ONNX (este) | Detector DB + reconocedor CTC mobile | Ingles | Apache-2.0 | ONNX | Hugging Face (espejo de RapidOCR 3.10) |
| PaddleOCR PP-OCRv5 | Detector + reconocedor | Multilingue (segun modelo) | Apache-2.0 | Paddle (inference model) | Repositorio PaddleOCR |
| RapidOCR 3.10 | Detector + reconocedor | Multilingue (segun modelo) | Apache-2.0 | ONNX | ModelScope / GitHub RapidAI |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El reconocedor solo soporta ingles; el texto en otros idiomas no se transcribira correctamente.
- Es un pipeline OCR determinista: no genera texto libre ni razona sobre el contenido.
- El repositorio no incluye datos de evaluacion ni benchmarks; el rendimiento real depende de la calidad de la imagen y del preprocesado.
- Los ficheros son un espejo de RapidOCR 3.10; cualquier correccion o mejora debe rastrearse en el proyecto original.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar la atribucion a los autores de PaddlePaddle y RapidOCR.
- El reconocedor depende de la clave de metadatos ONNX `character`; si se reexporta o se modifica el fichero, debe preservarse esa lista para que el mapeo de clases (blank CTC, caracteres, espacio) siga siendo valido.
- Los parametros de preprocesado (BGR, normalizacion 0.5, lado corto >= 736, umbrales 0.3/0.5, unclip 1.6, altura 48) deben respetarse para obtener resultados consistentes.

## Enlaces

- Hugging Face: https://huggingface.co/reyrodrigues/PP-OCRv5-Mobile-EN-ONNX
- RapidOCR (GitHub): https://github.com/RapidAI/RapidOCR
- PaddleOCR (GitHub): https://github.com/PaddlePaddle/PaddleOCR
- ModelScope RapidAI/RapidOCR: https://modelscope.cn/models/RapidAI/RapidOCR
