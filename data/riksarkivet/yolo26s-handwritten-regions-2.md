# Riksarkivet/yolo26s-handwritten-regions-2

## Resumen

`Riksarkivet/yolo26s-handwritten-regions-2` es un modelo de segmentación de instancias basado en YOLO26s (variante small) desarrollado por los Archivos Nacionales de Suecia (Riksarkivet) para detectar y segmentar regiones de texto en documentos manuscritos históricos. No es un modelo de lenguaje ni un OCR completo: es el primer eslabón de una cadena HTR (Handwritten Text Recognition) que separa regiones de texto en una página, para después segmentar líneas dentro de cada región y finalmente transcribirlas con un modelo HTR.

Su relevancia radica en que forma parte del ecosistema "Swedish Lion", una iniciativa de digitalización masiva de fondos manuscritos suecos y fineses. El modelo se entrenó con un conjunto anotado de 31 000 páginas (aproximadamente 1,7 millones de líneas) procedente de los Archivos Nacionales de Suecia, el Archivo Municipal de Estocolmo, los Archivos Nacionales de Finlandia y la sociedad Jämtlands läns fornskriftssällskap. Se distribuye con licencia CC BY 4.0, lo que permite uso comercial con atribución, y el repositorio ocupa unos 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (segmentación de instancias, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta de clase única: `textregion`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible en la model card (pesos Ultralytics `.pt` según el ejemplo de uso) |

## Arquitectura y entrenamiento

El modelo es una red YOLO26s de segmentación de instancias, una variante small de la familia YOLO26 de Ultralytics. Produce máscaras de segmentación y cajas delimitadoras para una única clase, `textregion`, aplicada a regiones de texto en documentos manuscritos de escritura continua (running-text). La model card remite a `config.json` y `args.yaml` del repositorio para los hiperparámetros exactos de arquitectura y entrenamiento, que no se detallan en el texto.

El entrenamiento se realizó sobre un corpus de 31 000 páginas anotadas a nivel de región (aproximadamente 1,7 millones de líneas) compilado por los Archivos Nacionales de Suecia, el Archivo Municipal de Estocolmo, los Archivos Nacionales de Finlandia y Jämtlands läns fornskriftssällskap. No se indica en la información disponible el número de épocas, el esquema de aumento de datos ni si hubo fases de ajuste fino adicionales. La evaluación se publica en el archivo `results.csv` del repositorio.

## Capacidades

- Segmentación de instancias de regiones de texto en documentos manuscritos históricos (clase única `textregion`).
- Detección de cajas delimitadoras y máscaras de segmentación por región.
- Integración en pipelines HTR de varias etapas: segmentación de regiones, segmentación de líneas y transcripción.
- Compatible con el ecosistema Ultralytics (carga mediante `YOLO(...)` y ejecución con `model(img)`).
- Uso previsto con el paquete HTRflow, según la model card.
- No soporta generación de texto, tool calling, agentes, visión general ni capacidades multilingües: es exclusivamente un modelo de segmentación visual.

## Casos de uso

- Digitalización de fondos de archivo: segmentar automáticamente las regiones de texto de páginas manuscritas escaneadas antes de pasarlas a un modelo de segmentación de líneas y a un modelo HTR, reduciendo el trabajo manual de anotación en proyectos de digitalización masiva.
- Pipeline HTR completo con HTRflow: usar el modelo como primera etapa del flujo documentado por Riksarkivet (regiones → líneas → transcripción), aprovechando la integración con el paquete HTRflow y el modelo Swedish Lion Libre.
- Procesamiento de corpus históricos suecos y fineses: aplicar el modelo a documentos de los archivos participantes (Suecia, Estocolmo, Finlandia, Jämtland) para los que el entrenamiento cubre la distribución de escritura y maquetación.
- Extracción de regiones para OCR posterior: aislar regiones de texto en páginas con múltiples columnas, anotaciones marginales o mezcla de texto e imágenes, de modo que las etapas siguientes trabajen solo sobre las zonas relevantes.
- Investigación en HTR: servir como componente base reproducible (licencia CC BY 4.0) para experimentos de segmentación de regiones en escritura histórica, comparando variantes del pipeline.
- Preprocesado en proyectos de humanidades digitales: generar máscaras de región para indexación, recorte o visualización de documentos manuscritos en visores web.
- Automatización de control de calidad: detectar páginas sin regiones de texto o con segmentaciones anómalas antes de enviarlas a la etapa de transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al archivo `results.csv` del repositorio para las métricas de entrenamiento y evaluación, pero los valores no aparecen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repositorio (0,1 GB) y la variante small de YOLO26, es previsible que quepa en GPU de consumo, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: Ultralytics (carga con `YOLO('path/to/model.pt')`), integración con HTRflow; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el propio ecosistema Swedish Lion incluye el modelo Swedish Lion Libre para la etapa HTR, pero no se dispone de especificaciones ni métricas de ese modelo en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio muy específico: entrenado para regiones de texto en manuscritos históricos suecos y fineses; su rendimiento fuera de ese dominio (impresos, otros idiomas, otras maquetaciones) no está documentado.
- Clase única (`textregion`): no distingue tipos de región (títulos, márgenes, tablas, etc.).
- No es un OCR: no transcribe texto; requiere etapas posteriores del pipeline.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir segmentaciones erróneas (regiones omitidas o falsos positivos) que propaguen errores a las etapas siguientes.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar a The Swedish National Archives según el BibTeX de la model card.
- Los hiperparámetros y métricas exactas están en archivos externos (`config.json`, `args.yaml`, `results.csv`) no incluidos en la información proporcionada.
- La model card contiene una referencia a "YOLOv9" en un comentario del código de ejemplo, lo que puede ser un residuo y no debe interpretarse como la arquitectura real (la model card indica Yolo26s).
- Descargas muy bajas (11) y 0 likes en el momento de la consulta: ecosistema de uso todavía reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2
- Configuración del modelo: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2/blob/main/config.json
- Hiperparámetros de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2/blob/main/args.yaml
- Resultados de entrenamiento: https://huggingface.co/Riksarkivet/yolo26s-handwritten-regions-2/blob/main/results.csv
- Ultralytics (software): https://github.com/ultralytics
