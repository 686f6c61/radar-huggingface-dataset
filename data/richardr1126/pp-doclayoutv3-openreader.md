# richardr1126/PP-DocLayoutV3-OpenReader

## Resumen

PP-DocLayoutV3-OpenReader es una conversión a Apple Core AI del modelo PP-DocLayoutV3 de PaddlePaddle, realizada por el usuario richardr1126. Se trata de un modelo de detección de objetos especializado en el análisis de maquetación de documentos (document layout analysis), es decir, la identificación y localización de elementos como bloques de texto, títulos, tablas, figuras o encabezados dentro de páginas de PDF. El objetivo es ejecutar esta detección de forma local en dispositivos iOS y Mac Catalyst dentro de la aplicación OpenReader, sin depender de servicios de inferencia alojados.

El modelo deriva de los pesos safetensors originales de PaddlePaddle/PP-DocLayoutV3 (Apache 2.0) y se ha convertido a un formato fijo de entrada de 800 × 800 píxeles RGB normalizados, con activos propios de Core AI. La conversión sustituye una operación de muestreo de rejilla no soportada por una implementación bilineal equivalente y expone logits de clasificación y cajas normalizadas. No se realizó entrenamiento adicional. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que permite integrar análisis de maquetación documental en aplicaciones nativas de Apple con ejecución local, lo que resulta útil para flujos de OCR y extracción de estructura en entornos con requisitos de privacidad o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de detección de objetos para maquetación documental (PP-DocLayoutV3, PaddlePaddle); detalles internos de la arquitectura no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/detección; entrada fija de 800 × 800 RGB normalizado) |
| Tipos de cuantizacion | no disponible (conversión a Core AI; no se especifican esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de visión independiente del idioma; etiquetas de maquetación en inglés según config.json heredado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Activos Core AI (main.mlirb); pesos originales en safetensors (PaddlePaddle/PP-DocLayoutV3_safetensors) |

## Arquitectura y entrenamiento

El modelo es una conversión de PP-DocLayoutV3, un detector de maquetación documental desarrollado por los contribuyentes de PaddlePaddle/PaddleOCR. La arquitectura interna concreta (backbone, cabeza de detección, número de capas) no se detalla en la información disponible. La conversión a Core AI adapta la entrada a un tensor fijo de 800 × 800 píxeles RGB normalizados y sustituye una operación de muestreo de rejilla no soportada por una implementación bilineal equivalente. La salida expone logits de clasificación de etiquetas de maquetación y cajas delimitadoras normalizadas.

No se realizó entrenamiento adicional durante la conversión. Los datos de entrenamiento originales (número de tokens o imágenes, composición del dataset, uso de técnicas como RLHF o DPO) no están disponibles en la información proporcionada. El mapeo de etiquetas de maquetación se hereda del archivo config.json de una exportación ONNX bajo Apache 2.0 (Bei0001/PP-DocLayoutV3-ONNX), con SHA-256 3cf834b91d23a756b1519bce4db42c09e852f3e35c35092dd5a3e253a50c071a.

## Capacidades

- Detección de objetos de maquetación documental: identifica y localiza elementos estructurales en páginas de PDF (bloques de texto, títulos, tablas, figuras, encabezados, etc., según el mapeo de etiquetas heredado).
- Salida de logits de clasificación y cajas delimitadoras normalizadas por elemento detectado.
- Ejecución local en iOS y Mac Catalyst mediante Apple Core AI, sin servicio de inferencia alojado.
- Entrada de imagen fija de 800 × 800 píxeles RGB normalizados.
- Integración en flujos de OCR y extracción de estructura documental (pipeline PaddleOCR/OpenReader).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo conversacional; es un modelo exclusivamente de detección.

## Casos de uso

- Análisis de maquetación en aplicaciones iOS y Mac Catalyst: el modelo se ejecuta localmente dentro de OpenReader para segmentar páginas de PDF en bloques (texto, títulos, tablas, figuras) antes de aplicar OCR, aprovechando la conversión a Core AI y la entrada fija de 800 × 800.
- Digitalización de documentos con privacidad: al ejecutarse en el dispositivo sin servicio alojado, permite procesar PDFs sensibles (contratos, informes médicos, documentos legales) sin enviar imágenes a servidores externos.
- Preprocesado para pipelines de OCR: la detección de regiones de texto y no texto permite ordenar y recortar bloques antes de pasarlos a un motor OCR, mejorando la precisión en documentos con maquetación compleja (varias columnas, tablas, pies de página).
- Extracción de estructura para archivado y búsqueda: las cajas y etiquetas de maquetación permiten construir un árbol estructural del documento (títulos, secciones, tablas) para indexación y recuperación posterior.
- Procesamiento por lotes de PDFs en macOS: al ser un modelo ligero (repo de 0,1 GB) y ejecutable en Mac Catalyst, puede integrarse en herramientas de escritorio para clasificar y segmentar grandes volúmenes de documentos.
- Integración en flujos de lectura accesible: la detección de bloques y su orden permite reflow de contenido para lectores de pantalla o modos de lectura adaptados en dispositivos Apple.
- Validación de calidad de digitalización: detectar tablas y figuras permite marcar páginas que requieren revisión manual o un OCR especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo ligero apto para ejecución en dispositivo.
- GPU recomendadas: no disponible; el modelo está orientado a Apple Core AI en iOS y Mac Catalyst (aceleración por Neural Engine/GPU de Apple), no a GPUs de servidor como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el formato de pesos es Core AI (main.mlirb), no GGUF ni safetensors listo para llama.cpp.
- Opciones de despliegue: Apple Core AI en iOS y Mac Catalyst (aplicación OpenReader); para el modelo original PP-DocLayoutV3, PaddlePaddle/PaddleOCR y exportaciones ONNX (Bei0001/PP-DocLayoutV3-ONNX). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-DocLayoutV3-OpenReader (este) | Detección de maquetación, Core AI | no disponible | Entrada fija 800 × 800 RGB | Apache 2.0 | Hugging Face (richardr1126) |
| PaddlePaddle/PP-DocLayoutV3_safetensors | Detección de maquetación, safetensors | no disponible | no disponible | Apache 2.0 | Hugging Face (PaddlePaddle) |
| Bei0001/PP-DocLayoutV3-ONNX | Detección de maquetación, ONNX | no disponible | no disponible | Apache 2.0 | Hugging Face (Bei0001) |

Los tres modelos comparten el mismo origen (PP-DocLayoutV3 de PaddleOCR) y difieren en el formato de exportación y el entorno de ejecución. No se dispone de datos de rendimiento comparativo ni de otros modelos de maquetación documental en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato sin entrenamiento adicional; cualquier sesgo o limitación del PP-DocLayoutV3 original se hereda.
- La entrada está fijada a 800 × 800 píxeles RGB normalizados, lo que puede afectar a la detección en páginas con relaciones de aspecto extremas o resoluciones muy altas.
- La conversión sustituye una operación de muestreo de rejilla por una implementación bilineal equivalente; pueden existir diferencias numéricas menores frente al modelo original.
- El mapeo de etiquetas de maquetación depende del config.json heredado de una exportación ONNX de terceros (Bei0001/PP-DocLayoutV3-ONNX); conviene verificar la correspondencia de etiquetas en producción.
- El modelo solo realiza detección de maquetación; no genera texto, no hace OCR ni razonamiento. Requiere un motor OCR posterior para extraer contenido.
- Uso comercial permitido bajo Apache 2.0, con obligación de conservar avisos de licencia y atribución a PaddlePaddle/PaddleOCR y a los autores de la conversión.
- El repositorio contiene solo activos y metadatos del modelo; no incluye documentos PDF, resultados OCR ni datos de usuario.
- No se dispone de información sobre idiomas, sesgos, tasas de alucinación (no aplica a un detector) ni métricas de precisión/recall.
- El modelo está empaquetado para Apple Core AI (iOS/Mac Catalyst); no es directamente desplegable en entornos Linux/servidor sin usar el modelo original o su exportación ONNX.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/richardr1126/PP-DocLayoutV3-OpenReader
- Modelo base (safetensors): https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- Revisión concreta del modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors/tree/e4f489dc536556fc1be02b973ba06756e0d4a2ac
- Exportación ONNX (mapeo de etiquetas): https://huggingface.co/Bei0001/PP-DocLayoutV3-ONNX
- Repositorio de la aplicación OpenReader iOS: https://github.com/richardr1126/openreader-ios
