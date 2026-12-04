# standardapplied/gliner2.5-small-v1-onnx

## Resumen

GLiNER 2.5 small v1 ONNX es una exportación a formato ONNX del modelo `fastino/gliner2.5-small-v1`, un extractor de entidades nombradas (NER) de tipo zero-shot basado en DeBERTa-v3-xsmall con 74 millones de parámetros. Lo publica el usuario `standardapplied` como artefacto auxiliar para el detector de PII y PHI del SDK Java Helios. Los pesos son los originales de Fastino, sin modificar; este repositorio solo cambia el formato de serialización a ONNX en precisión fp32.

El modelo resuelve la extracción de entidades mediante consultas en lenguaje natural: en lugar de tener un conjunto fijo de etiquetas, el host construye un prompt con las etiquetas deseadas y el modelo devuelve los spans correspondientes. Esto lo hace útil para detección dinámica de información sensible (nombres, direcciones, identificadores) sin reentrenamiento. La exportación separa el encoder (DeBERTa) y la cabeza de fronteras (boundary) en dos grafos ONNX independientes.

Es relevante para despliegues en JVM y entornos sin PyTorch, donde ONNX Runtime permite ejecutar inferencia en CPU con latencia controlada. La licencia Apache-2.0 del modelo original se mantiene. El repositorio tiene 0,3 GB y fue creado el 2 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-xsmall (transformer encoder) + cabeza de extracción de spans tipo GLiNER |
| Parametros totales | 74 millones (según model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 únicamente (exportación ONNX en fp32) |
| Idiomas soportados | inglés (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, IR version 10), tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v3-xsmall, un transformer encoder con atención desacoplada, sobre el que GLiNER añade una cabeza de emparejamiento entre representaciones de palabras y representaciones de consultas (etiquetas). La exportación divide el modelo en dos grafos: `encoder.onnx` (283,5 MB) que recibe `input_ids` y `attention_mask` y produce `hidden_states`, y `boundary.onnx` (3,4 MB) que recibe `token_states`, `text_mask`, `query_states` y `query_mask` y produce `pair_logits`, `candidate_indices`, `candidate_valid` y `null_logits`.

El proceso de exportación se realizó con `gliner2` 2.2.0, torch 2.15.0 en CPU y onnx 1.23.2, usando trazado TorchScript, opset 18 e IR version 10. La exportación es determinista a nivel de byte y se verificó contra PyTorch en 46 formas de entrada (diferencia máxima de logits de aproximadamente 1e-4, conjuntos de candidatos idénticos) y, a través del detector Java de Helios, contra la salida del paquete `gliner2` en un conjunto dorado (spans y etiquetas idénticos). No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Extracción de entidades nombradas zero-shot mediante etiquetas definidas en el prompt por el host.
- Detección de información personal identificable (PII) e información sanitaria protegida (PHI), uso previsto por el autor de la exportación.
- Emparejamiento dinámico entre estados de palabra y estados de consulta, con número variable de palabras y etiquetas.
- Soporte de lotes de tamaño 1 y al menos dos palabras por entrada.
- Salida de logits de emparejamiento, índices candidatos y logits nulos para resolución de solapamientos en el host.
- No incluye cabezas de clasificación, relación ni registro.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Detección de PII en pipelines de datos: el modelo permite identificar nombres, direcciones, teléfonos y documentos en texto libre definiendo las etiquetas en el prompt, sin reentrenar, integrándose en procesos de anonimización previos a almacenamiento.
- Cumplimiento de PHI en entornos sanitarios: al ejecutarse vía ONNX Runtime en JVM, puede desplegarse dentro del SDK Helios para marcar información sanitaria protegida en registros clínicos antes de su exportación.
- Extracción de entidades en documentos jurídicos: permite localizar partes, fechas y referencias normativas mediante consultas dinámicas, adaptándose a distintos tipos de contrato sin cambiar el modelo.
- Procesamiento en CPU sin GPU: al ser una exportación ONNX de 74 M de parámetros en fp32, cabe en servidores modestos y evita dependencias de PyTorch en producción.
- Integración en servicios Java empresariales: el par de grafos ONNX encaja en arquitecturas donde el host construye el prompt, aplica umbrales y resuelve solapamientos, tal como hace el paquete `gliner2`.
- Enriquecimiento de bases de conocimiento: extracción de entidades para poblar grafos o índices de búsqueda a partir de corpus en inglés, con etiquetas ajustadas por dominio en cada ejecución.
- Moderación y filtrado de contenido: detección de categorías definidas por el operador (por ejemplo, datos de contacto) en flujos de mensajería, con latencia controlada al ejecutarse en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; al ser ONNX en fp32, el encoder ocupa aproximadamente 283,5 MB en disco y una cantidad similar en memoria al cargarse.
- GPU recomendadas: no disponible; el autor no especifica requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con al menos 1 GB de memoria libre, aunque no se proporcionan medidas oficiales.
- Opciones de despliegue: ONNX Runtime (incluido el binding para Java usado por Helios), con los dos grafos `encoder.onnx` y `boundary.onnx` y el `tokenizer.json` original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| standardapplied/gliner2.5-small-v1-onnx | 74 M | no disponible | inglés | Apache-2.0 | ONNX fp32 |
| fastino/gliner2.5-small-v1 | 74 M | no disponible | inglés | Apache-2.0 | safetensors (PyTorch) |
| GLiNER base (referencia genérica) | no disponible | no disponible | multilingüe en algunas variantes | no disponible | no disponible |

La comparación directa más relevante es con el modelo base `fastino/gliner2.5-small-v1`: mismos pesos, misma licencia y mismas capacidades, con la diferencia de formato (ONNX frente a PyTorch) y de ecosistema de ejecución. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con otras alternativas.

## Limitaciones y advertencias

- Solo extracción de entidades: no incluye cabezas de clasificación, relación ni registro.
- El host debe construir el prompt, reunir los estados de palabra y etiqueta, aplicar umbrales y resolver solapamientos; el modelo no lo hace por sí solo.
- Tamaño de lote fijo a 1 y requisito de al menos dos palabras por entrada.
- Idiomas: únicamente inglés según la model card; no se garantiza comportamiento en castellano.
- Riesgo de alucinación de spans y etiquetas en textos ambiguos o dominios alejados del entrenamiento; se recomienda validación con conjuntos dorados.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución a Fastino como autor original de los pesos.
- Al ser una exportación de un tercero, la responsabilidad de mantenimiento y verificación recae en `standardapplied`; conviene validar la equivalencia con el modelo base antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/standardapplied/gliner2.5-small-v1-onnx
- Modelo base: https://huggingface.co/fastino/gliner2.5-small-v1
- Commit del modelo base referenciado: `b5d42bf7dc7d01c40304ae4ed43c2f13c325a75b`
- Paquete `gliner2` (usado en la exportación): no disponible como enlace en la información proporcionada
- SDK Java Helios: no disponible como enlace en la información proporcionada
