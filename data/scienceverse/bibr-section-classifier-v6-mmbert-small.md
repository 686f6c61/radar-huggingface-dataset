# scienceverse/bibr-section-classifier-v6-mmbert-small

## Resumen

bibr-section-classifier-v6-mmbert-small es un clasificador de secciones academicas desarrollado por scienceverse. Toma como base el modelo jhu-clsp/mmBERT-small y lo afina para resolver una tarea muy concreta: asignar a cada encabezado de un articulo cientifico una de 16 clases de seccion (introduccion, metodos, resultados, discusion, etc.), ademas de una etiqueta de nivel superior. El modelo se distribuye en formato ONNX FP32 con calibracion de temperatura (T=0.8982) y esta pensado para integrarse en pipelines de extraccion bibliografica.

La relevancia del modelo esta en su enfoque multilingue: se entreno con 567.776 filas de contexto de encabezado en mas de 21 idiomas, incluyendo unas 100.000 cabeceras no inglesas procedentes de NCBI multilingual JATS, SciELO, JATS de 610 editoriales, arXiv y corpus de editoriales abiertas. Frente a la version anterior basada en MiniLM, la v6 mejora la precision global en el benchmark `audit_gold_v2` en 25,58 puntos porcentuales y la precision en encabezados no ingleses en 31,82 puntos.

El modelo se publica con licencia Apache 2.0, un repositorio de 0,6 GB y verificacion de integridad mediante checksums. Su tamano reducido (derivado de mmBERT-small) y su empaquetado ONNX lo orientan a inferencia en produccion con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small), exportado a ONNX FP32 |
| Parametros totales | no disponible (derivado de jhu-clsp/mmBERT-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (unico formato publicado en el repo) |
| Idiomas soportados | mas de 21 idiomas en entrenamiento (sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder transformer multilingue de la familia BERT, y se afina como clasificador de secuencias con dos cabezas: una de 16 clases para secciones academicas y otra de nivel superior. La exportacion a ONNX FP32 mantiene paridad de argmax con la version PyTorch en 203 de 203 casos, con una diferencia absoluta maxima de logits de 1,62e-5. La salida se calibra con temperatura T=0.8982 para mejorar la calibracion de las probabilidades.

El entrenamiento utilizo 567.776 filas de contexto de encabezado en mas de 21 idiomas, con aproximadamente 100.000 encabezados no ingleses. Las fuentes incluyen NCBI multilingual JATS, SciELO, JATS de 610 editoriales, arXiv, corpus de editoriales abiertas y etiquetado por consenso entre varios modelos. El conjunto de entrenamiento no tiene solapamiento con las exclusiones ni con el conjunto `audit_gold_v2` en cuarentena. El bundle paso las comprobaciones `bundle check` (resultado `ok`) y `bundle scan` (0 coincidencias), con checksums registrados en `checksums.json`.

## Capacidades

- Clasificacion de encabezados academicos en 16 clases de seccion mas una etiqueta de nivel superior.
- Procesamiento multilingue de encabezados cientificos (mas de 21 idiomas en entrenamiento).
- Clasificacion de encabezados a partir de contexto (fila de encabezado con contexto asociado).
- Inferencia via ONNX Runtime con paridad numerica verificada frente a PyTorch.
- Salidas calibradas por temperatura para uso en umbrales de confianza.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Extraccion bibliografica estructurada: el modelo etiqueta cada encabezado de un PDF o JATS convertido a texto, permitiendo reconstruir la estructura de secciones de articulos cientificos de forma automatica.
- Indexacion de repositorios cientificos multilingues: al cubrir mas de 21 idiomas, permite clasificar secciones en corpus como SciELO o JATS de multiples editoriales sin depender de reglas especificas por idioma.
- Normalizacion de metadatos editoriales: en pipelines de publicacion, asigna la seccion correcta a encabezados heterogeneos (por ejemplo, "Materiales y metodos" frente a "Methods") antes de almacenar el documento.
- Enriquecimiento de bases de datos academicas: facilita busquedas por seccion (localizar solo resultados o solo discusion) sobre corpus ya digitalizados.
- Filtrado y control de calidad en revision por pares: detecta encabezados mal etiquetados o secciones ausentes en manuscritos enviados, marcando documentos para revision manual.
- Extraccion de conocimiento en pipelines de mineria de literatura: sirve como etapa previa para aislar metodos o resultados antes de aplicar modelos de extraccion de entidades o relaciones.
- Procesamiento por lotes en entornos con CPU: al estar en ONNX FP32 y derivar de un modelo small, puede ejecutarse en servidores sin GPU para volcados masivos de corpus.

## Benchmarks y rendimiento

| Benchmark | v5 (MiniLM) | v6 (mmBERT-small) | Ganancia |
|---|---:|---:|---:|
| `audit_gold_v2` precision global (735 encabezados, 50 articulos) | 43,40% | 68,98% | +25,58 pp |
| `audit_gold_v2` macro-F1 global | 54,75% | 72,20% | +17,45 pp |
| `audit_gold_v2` precision no ingles (484 encabezados) | 37,81% | 69,63% | +31,82 pp |
| `audit_gold_v2` macro-F1 no ingles | 40,34% | 77,56% | +37,22 pp |
| `test` reservado (35.271 encabezados) | no disponible | 94,77% acc / 0,9605 mF1 / 96,94% acc nivel superior | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un encoder small en FP32 con repo de 0,6 GB, la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; tambien viable en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU para lotes moderados.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se publican pesos en otros formatos como GGUF o safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bibr-section-classifier-v6-mmbert-small | no disponible (small) | no disponible | Clasificacion de secciones academicas, multilingue | Apache 2.0 | ONNX en Hugging Face |
| bibr-section-classifier v5 (MiniLM) | no disponible | no disponible | Clasificacion de secciones academicas | no disponible | Version anterior |
| jhu-clsp/mmBERT-small | no disponible (small) | no disponible | Encoder multilingue base | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Tarea restringida: solo clasifica encabezados de seccion; no genera texto ni responde preguntas.
- Sesgos: no documentados en la model card; el rendimiento en idiomas no representados en el entrenamiento puede degradarse.
- Riesgo de error en encabezados ambiguos o poco convencionales; la precision global en `audit_gold_v2` es del 68,98%, por lo que no es un clasificador perfecto en dominios dificiles.
- Idiomas: aunque se mencionan mas de 21 idiomas, no se publica la lista completa; conviene validar el rendimiento en el idioma objetivo antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y atribucion.
- Solo se publica el formato ONNX FP32; no hay versiones cuantizadas oficiales, lo que limita optimizaciones de despliegue.
- El modelo se creo y actualizo el 2026-12-10 y no registra descargas ni likes, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-section-classifier-v6-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
