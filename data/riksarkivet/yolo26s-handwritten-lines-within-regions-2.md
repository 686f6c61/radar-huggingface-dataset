# Riksarkivet/yolo26s-handwritten-lines-within-regions-2

## Resumen

Swedish Lion OCR es un modelo de segmentación de instancias basado en YOLO26s, desarrollado por los Archivos Nacionales de Suecia (Riksarkivet), especializado en detectar y segmentar líneas de texto manuscrito dentro de regiones de texto ya recortadas en documentos históricos. Forma parte de la familia "Swedish Lion", orientada a construir pipelines completos de reconocimiento de texto manuscrito (HTR) para fondos documentales suecos y nórdicos.

El modelo no opera sobre páginas completas: está diseñado para ejecutarse como segunda etapa de un pipeline HTR, después de un modelo de segmentación de regiones de texto y antes de un modelo de reconocimiento (transcripción). Su salida son máscaras de instancia etiquetadas con la clase `textline`, que se recortan y alimentan al modelo de transcripción.

Es relevante porque cubre una etapa crítica y tradicionalmente costosa de los pipelines HTR históricos: la segmentación precisa de líneas en escritura manuscrita corrida, un dominio donde los detectores genéricos rinden mal. El modelo se distribuye bajo licencia AGPL-3.0 y se integra con el ecosistema Ultralytics y HTRflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (segmentación de instancias, familia YOLO de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de imagen; entrenado sobre manuscrito histórico sueco y finlandés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, formato Ultralytics) |

Otros datos: pipeline declarado `image-segmentation`, etiqueta de clase única `textline`, tamaño del repositorio 0,1 GB, versión v1.0.0 (2026-09-28).

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO26s en su variante de segmentación de instancias. YOLO26 es la generación de la familia YOLO de Ultralytics; la variante "s" (small) es un compromiso entre precisión y coste computacional. La configuración exacta de capas y hiperparámetros está en los ficheros `config.json` y `args.yaml` del repositorio, no reproducidos en la model card.

El entrenamiento se realizó sobre un conjunto anotado a nivel de línea de aproximadamente 31 000 páginas (alrededor de 1,7 millones de líneas) de manuscrito histórico sueco, compilado por los Archivos Nacionales de Suecia, el Archivo Municipal de Estocolmo, los Archivos Nacionales de Finlandia y Jämtlands läns fornskriftssällskap. La model card no detalla el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales. Los resultados de entrenamiento están publicados en `results.csv` del repositorio.

## Capacidades

- Segmentación de instancias de líneas de texto manuscrito dentro de regiones de texto recortadas.
- Salida con cajas delimitadoras y máscaras de segmentación por instancia, etiquetadas con la clase `textline`.
- Integración directa con la librería Ultralytics (`YOLO(...)`), con API de inferencia en Python.
- Diseñado para encadenarse en pipelines HTR: segmentación de regiones → segmentación de líneas → reconocimiento de texto.
- Compatible con el paquete HTRflow (según la model card, ver el modelo Swedish Lion Libre para un ejemplo de uso).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto: es un modelo puramente visual de segmentación.

## Casos de uso

- Digitalización masiva de fondos de archivo: procesar decenas de miles de páginas de manuscrito histórico sueco en un pipeline HTR, usando este modelo para aislar cada línea antes de pasarla al transcriptor. Es adecuado porque fue entrenado específicamente sobre 1,7 millones de líneas de manuscrito de archivo sueco y finlandés.
- Reconstrucción de texto en documentos encuadernados o con márgenes irregulares: al segmentar líneas dentro de regiones previamente detectadas, permite manejar páginas con columnas, notas marginales o layout complejo sin un detector de página completo.
- Investigación en humanidades digitales: extracción de líneas para corpus lingüísticos históricos, con anotación automática de estructura de línea para estudios de paleografía o lingüística de corpus.
- Pipelines de búsqueda y acceso en archivos públicos: indexar documentos manuscritos para búsqueda por texto, donde la segmentación de líneas es el cuello de botella de precisión antes de la transcripción.
- Evaluación y mejora de modelos HTR: generar recortes de línea estandarizados para comparar transcriptores o crear datasets de evaluación a nivel de línea.
- Integración en flujos con HTRflow: desplegar el pipeline completo (regiones → líneas → transcripción) en entornos de archivo con la librería HTRflow, usando este modelo como etapa intermedia.
- Procesamiento de manuscritos finlandeses y nórdicos: el dataset de entrenamiento incluye material de los Archivos Nacionales de Finlandia, por lo que es aplicable a fondos nórdicos con escritura histórica similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `results.csv` en el repositorio para ver los resultados de entrenamiento, pero no se incluyen métricas (mAP, precisión, recall) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,1 GB) y la variante "s" de YOLO26, es un modelo ligero que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente; también es viable en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se han publicado requisitos mínimos.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX/TensorRT vía Ultralytics (no documentada en la model card), integración con HTRflow.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, este modelo se sitúa en la categoría de segmentadores de líneas para HTR histórico (junto con enfoques como Kraken o los segmentadores incluidos en pipelines como Transkribus/HTRflow), pero no hay métricas en la información proporcionada para establecer una comparación cuantitativa.

| Modelo | Tarea | Parametros | Contexto | Licencia | Datos en la ficha |
|---|---|---|---|---|---|
| Swedish Lion OCR (YOLO26s) | Segmentación de líneas en regiones | no disponible | no aplica | AGPL-3.0 | Sí |
| Alternativas de segmentación HTR | Segmentación de líneas | no disponible | no aplica | variable | No disponible |

## Limitaciones y advertencias

- El modelo solo funciona sobre regiones de texto recortadas; no está diseñado para páginas completas. Usarlo sobre páginas enteras produce resultados incorrectos según la propia model card.
- Entrenado sobre manuscrito histórico sueco y finlandés; el rendimiento en otras escrituras, idiomas o documentos modernos no está documentado y previsiblemente será inferior.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte. El uso comercial en productos o servicios en red puede requerir liberar el código fuente derivado; es un caveat importante para producción.
- Riesgo de errores de segmentación en manuscritos con líneas muy juntas, tachaduras, deterioro o layouts atípicos; no se han publicado métricas de error en la información disponible.
- Depende del ecosistema Ultralytics, cuya licencia propia (AGPL-3.0 o comercial) también debe tenerse en cuenta.
- No se documentan sesgos específicos ni evaluación por subconjuntos (época, mano, tipo documental).
- La model card menciona "YOLOv9" en el comentario del código de ejemplo, una inconsistencia con el tipo declarado YOLO26s; conviene verificar la versión real del modelo al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2
- Configuración del modelo: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2/blob/main/config.json
- Hiperparámetros de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2/blob/main/args.yaml
- Resultados de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-lines-within-regions-2/blob/main/results.csv
- Ultralytics: https://github.com/ultralytics
- Modelo Swedish Lion Libre (ejemplo de uso con HTRflow): no disponible como enlace directo en la información proporcionada; buscar en https://huggingface.co/Riksarkivet
