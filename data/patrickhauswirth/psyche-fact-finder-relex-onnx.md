# patrickhauswirth/psyche-fact-finder-relex-onnx

## Resumen
psyche-fact-finder-relex-onnx es un modelo de extracción de entidades y relaciones construido sobre knowledgator/gliner-relex-base-v1.0 y exportado a ONNX con pesos de 8 bits. Lo desarrolla el usuario patrickhauswirth y está orientado a identificar nombres y los hechos que los relacionan en registros personales como correo, notas y recibos. Responde a un pipeline de token-classification, por lo que marca fragmentos de texto en lugar de generar lenguaje natural.

El modelo se ha reentrenado específicamente para extraer relaciones como "met with", "travelled to" y "travelled with" en textos en inglés. Su principal interés práctico es que puede ejecutarse en CPU sin PyTorch gracias a la exportación ONNX int8, lo que facilita su despliegue en entornos ligeros o sin GPU. La licencia Apache-2.0 heredada del modelo base permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GLiNER-Relex para extracción conjunta de entidades y relaciones (token-classification) |
| Parametros totales | No disponible (repo de 1.9 GB con pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 tokens (los textos largos deben trocearse) |
| Tipos de cuantizacion | int8 en bloques de 32 (MatMulNBits, operadores com.microsoft) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (reader.int8.onnx) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura GLiNER-Relex de knowledgator/gliner-relex-base-v1.0: un encoder tipo transformer que recibe como entrada el texto junto con indicaciones de tipos de entidad y tipos de relación, y devuelve spans de entidades y relaciones detectadas entre ellas. La exportación a ONNX utiliza cuantización int8 en bloques de 32 con el operador MatMulNBits, lo que exige onnxruntime con los operadores de com.microsoft. Las entradas son input_ids, attention_mask, words_mask y text_lengths; las salidas, logits, rel_idx, rel_logits, rel_mask y entity_spans. El modelo limita la búsqueda de relaciones a las 64 entidades más seguras de cada ventana.

El entrenamiento adicional se realizó sobre unos 18.000 textos en inglés, la mayoría sintéticos generados con modelos abiertos y nombres aleatorios mediante Faker, y el resto pasajes públicos de FineWeb. El etiquetado se hizo con Qwen3.6-35B-A3B-FP8 y Qwen4-35B-A3B, requiriendo acuerdo entre dos lecturas independientes para considerar válido un hecho. No se usaron datos personales reales ni salidas de modelos cerrados. Esta versión se afinó con aproximadamente 1.100 textos nuevos centrados en reuniones y viajes, y trata las listas de personas presentes como una reunión entre ellas.

## Capacidades
- Extracción de entidades con tipos solicitados por el usuario: nombres de persona, empresas u organizaciones, lugares, productos, dispositivos, vehículos, aplicaciones o mascotas.
- Extracción de relaciones configurables: "works at", "lives in", "located in", "met with", "bought from", "travelled to", "travelled with", "reports to", "married to", "parent of", "sibling of", "member of", "owns".
- Detección de reuniones a partir de listas de asistentes.
- Inferencia en CPU sin PyTorch mediante onnxruntime.
- No genera texto: únicamente etiqueta spans y relaciones sobre el texto proporcionado.
- Soporte multilingüe limitado al inglés.

## Casos de uso
- Procesamiento de correo corporativo: extraer remitentes, destinatarios, empresas y relaciones de contacto a partir de cadenas de correos, aprovechando la identificación de nombres y organizaciones más las relaciones "works at" o "member of".
- Digitalización de recibos y notas personales: detectar comercios, productos y relaciones "bought from" para estructurar registros de compras sin necesidad de GPU.
- Análisis de registros de viajes: identificar ciudades, viajeros y relaciones "travelled to" y "travelled with" en notas o itinerarios.
- Construcción de grafos de conocimiento personal: alimentar una base de datos de entidades y relaciones a partir de notas para consultas posteriores.
- Detección de reuniones en actas: extraer participantes de listas o transcripciones y generar relaciones "met with" entre ellos, dentro de los límites de tamaño de lista documentados.
- Pretratamiento de documentos para recuperación: enriquecer pasajes de texto con spans etiquetados antes de indexarlos en un motor de búsqueda.
- Ejecución en entornos sin GPU: servir el modelo en dispositivos con CPU y onnxruntime para tareas de extracción en tiempo real en aplicaciones ligeras.

## Benchmarks y rendimiento
Los únicos resultados publicados se miden sobre 300 registros sintéticos no usados en entrenamiento, con pesos de tamaño completo recortados a 0.5 y etiquetas generadas por un modelo más fuerte (no por personas).

| Metric | Versión anterior | Esta versión |
|---|---|---|
| F1 en todas las relaciones | 0.568 | 0.613 (p < 0.001) |
| Hechos correctos sobre los declarados | 617 de 949 | 705 de 1.077 |
| "met with" encontrada | 75 de 242 | 100 de 242 |
| "travelled to" encontrada | 214 de 353 | 246 de 353 |
| "travelled with" encontrada | 51 de 107 | 60 de 107 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar; el modelo no es de generación y este tipo de pruebas no aplica directamente.

## Requisitos de hardware
- VRAM estimada: no es necesaria GPU; el modelo int8 cabe en memoria RAM de equipos domésticos. El tamaño del repositorio es de 1,9 GB, aunque parte corresponde a archivos de tokenizer y metadatos.
- GPU recomendadas: no se requieren; el modelo está pensado para CPU con onnxruntime y los operadores com.microsoft.
- Inferencia en consumer GPU: posible, pero no es el escenario previsto.
- Opciones de despliegue: onnxruntime (obligatorio para los operadores com.microsoft), integración como pipeline de token-classification en Hugging Face Hub. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|
| psyche-fact-finder-relex-onnx | GLiNER-Relex, extracción de entidades y relaciones | en | Apache-2.0 | ONNX int8 en CPU |
| knowledgator/gliner-relex-base-v1.0 | GLiNER-Relex, modelo base | en | Apache-2.0 | PyTorch / ONNX |
| Modelos de NER genéricos | Token-classification | multi | variable | variable |

El modelo se diferencia del base por el afinado específico en relaciones de reuniones y viajes y por su cuantización int8. No se dispone de comparativas numéricas con otros modelos de extracción de relaciones en la información proporcionada.

## Limitaciones y advertencias
- El rendimiento se ha evaluado con etiquetas generadas por un modelo, no por anotadores humanos, lo que puede sesgar los resultados.
- Falla en reuniones con listas largas: con 6 personas genera todos los pares, con 12 pocos y con 25 ninguno.
- No reconoce direcciones con formato name@company.com (Name).
- Confunde la jefatura de un equipo listado con la de los miembros subordinados.
- A veces marca "Acme office" cuando la entidad correcta es "Acme".
- Solo se ha probado en inglés; los textos largos deben dividirse en ventanas de 512 tokens.
- El modelo debe tratarse como una señal indicativa y no como una fuente de hechos verificados.
- Los nombres en los datos sintéticos son aleatorios; cualquier coincidencia con personas reales es fortuita.
- Uso comercial permitido por la licencia Apache-2.0, manteniendo las atribuciones correspondientes.

## Enlaces
- Hugging Face: https://huggingface.co/patrickhauswirth/psyche-fact-finder-relex-onnx
- Modelo base: https://huggingface.co/knowledgator/gliner-relex-base-v1.0
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Faker: https://github.com/joke2k/faker
- Qwen3.6-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
