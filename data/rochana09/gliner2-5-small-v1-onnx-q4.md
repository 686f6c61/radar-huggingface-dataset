# Rochana09/gliner2.5-small-v1-onnx-q4

## Resumen

`Rochana09/gliner2.5-small-v1-onnx-q4` es una exportación a ONNX del modelo `fastino/gliner2.5-small-v1` (GLiNER 2.5, variante `BoundaryExtractor`), preparada para ejecutarse en navegador mediante onnxruntime-web y WebGPU. GLiNER es una familia de modelos de extracción de información de tipo zero-shot: permiten definir las etiquetas de entidades y relaciones en tiempo de inferencia, sin reentrenar, lo que los hace utiles para NER, clasificación y extracción de relaciones sobre dominios arbitrarios.

Esta revisión concreta no es un checkpoint de pesos en el sentido habitual: es un paquete de grafos ONNX (encoder, cabezales de relación, asignación de registros y puntuación de spans explícitos) acompañado de un host en JavaScript que implementa la decodificación (beam de JointIE, reglas `implies`/`excludes`, chunking de documentos largos). El modelo base es Apache-2.0 y de tamano "small", con un repo de 0,6 GB.

Su relevancia radica en que demuestra una ruta de despliegue de extracción de información estructurada completamente en cliente (WebGPU), sin servidor, con cuantización q4 en el nombre del repositorio, aunque con límites prácticos de longitud de documento distintos a los de la inferencia en Python/CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (GLiNER 2.5, `BoundaryExtractor`) exportado a grafos ONNX; decodificación en JS |
| Parametros totales | No disponible (variante "small"; no se indica cifra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 palabras en Python (`classify_text`/`extract`, una pasada). En WebGPU: una pasada hasta 4096 palabras en small; en base/multi falla entre 3500 y 3600. API `*_long`: ventanas de 384 palabras con solapamiento de 64 |
| Tipos de cuantizacion | q4 (según el nombre del repo); grafos ONNX con pesos cuantizados |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `heads.onnx`, `records.onnx`, `attrs.onnx`) |

## Arquitectura y entrenamiento

El modelo base es GLiNER 2.5 en su variante `BoundaryExtractor`, un encoder transformer que puntúa spans candidatos para etiquetas definidas en inferencia. La exportación separa el grafo en cuatro piezas: `model.onnx` (288,5 MB) con encoder, ruta de pares de entidades, clasificador y estados `text_states`/`candidate_states`; `heads.onnx` (5,9 MB) con el `SparseRelationScorer`; `records.onnx` (0,60 MB) con el `RecordHead` de asignación (proyecciones inst/field/cand y columna nula); y `attrs.onnx` (5,80 MB) con `score_explicit_spans`, exportado con dynamo y trazado a 512 palabras, 8 consultas de atributo y 16 spans.

La decodificación no vive en los grafos: el host JavaScript implementa el beam de JointIE, la clasificación con reglas `implies`/`excludes`, la asignación de registros y el chunking de documentos largos. Las etiquetas de atributo se empaquetan con las de entidad en un único bloque `[E]` ordenado; los atributos de etiqueta única usan softmax. El grafo ONNX marca `pair_valid` como todo verdadero y el host descarta los slots con `start >= end` antes del solapamiento. No se han publicado en la información disponible datos de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Extracción de entidades zero-shot: NER con etiquetas definidas en tiempo de inferencia.
- Clasificación de texto zero-shot (`classify_text`).
- Extracción de relaciones (`SparseRelationScorer`, JointIE).
- Puntuación de spans explícitos para atributos (`score_explicit_spans`).
- Asignación de registros estructurados (`RecordHead`).
- Procesamiento de documentos largos mediante chunking (ventanas de 384 palabras, solapamiento de 64) con fusión por confianza máxima (clasificación) o solapamiento de spans (NER).
- Ejecución en navegador con onnxruntime-web y WebGPU.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.

## Casos de uso

- Extracción de entidades en contratos y documentos legales en el navegador: usando `extract_entities_long` con ventanas de 384 palabras y solapamiento de 64, un documento de 4096 palabras se procesa en 13 ventanas; en un M2 Max se midieron 2,75 s para base y 4,3 s para multi. Adecuado porque evita enviar documentos sensibles a un servidor.
- Clasificación zero-shot de tickets o correos en una aplicación web: `classify_text_long` permite etiquetar texto con categorías definidas por el usuario sin reentrenar, con fusión por confianza máxima entre ventanas.
- Extracción de relaciones en informes financieros: el `SparseRelationScorer` puntúa pares de entidades para construir grafos de relaciones (por ejemplo, empresa-directivo-cargo) definidos en inferencia.
- Anonimización previa en formularios web: detectar nombres, direcciones y documentos antes de enviar datos a un backend, ejecutando el modelo en cliente con WebGPU.
- Procesamiento de registros estructurados: `records.onnx` asigna instancias, campos y candidatos con columna nula, útil para convertir texto libre en filas de tabla.
- Búsqueda y resaltado de atributos: `attrs.onnx` puntúa spans explícitos en una ventana de 512 palabras alrededor de una mención, con RMSE frente a torch de ~1e-6 (small) y ~2e-6 (base, multi), para resaltar valores asociados a una entidad.
- Filtrado de contenido en el borde: clasificación de textos cortos en el cliente con una sola pasada, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Datos de rendimiento de ejecución recogidos en la model card (M2 Max, onnxruntime-web):

| Llamada | Palabras por ejecución GPU | Medición |
|---|---|---|
| `classify_text` / `extract` | Cadena completa (tope 4096) | small completó 4096 palabras; base y multi fallaron entre 3500 y 3600 (`createCommandEncoder` / `std::bad_alloc`) |
| `classify_text_long` / `extract_entities_long` | 384, solapamiento 64 | Documentos de 4096 palabras: 13 ventanas; base 2,75 s, multi 4,3 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB y el grafo principal `model.onnx` pesa 288,5 MB, por lo que la huella en memoria es del orden de cientos de MB en q4.
- GPU recomendadas: el destino declarado es WebGPU (navegador); las mediciones se hicieron en Apple M2 Max con onnxruntime-web.
- GPU de consumo: al ser un modelo small cuantizado a q4, es apto para GPU integradas y de consumo con soporte WebGPU; no se detallan modelos concretos.
- Despliegue: onnxruntime-web con WebGPU (host JavaScript `Pastel-Org/gliner2.5-onnx-webgpu`); en Python, el modelo base `fastino/gliner2.5-small-v1` con `classify_text`/`extract` en CUDA/CPU.
- Latencia y throughput: base 2,75 s y multi 4,3 s para 4096 palabras en 13 ventanas sobre M2 Max; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rochana09/gliner2.5-small-v1-onnx-q4 | No disponible (small) | 4096 palabras (Python); ventanas de 384 en WebGPU | Sin benchmarks publicados; 2,75 s/4,3 s por 4096 palabras (base/multi, M2 Max) | Apache-2.0 | Hugging Face, ONNX |
| fastino/gliner2.5-small-v1 | No disponible (small) | 4096 palabras en una pasada | Sin datos en la información disponible | Apache-2.0 | Hugging Face |
| fastino/gliner2.5-base-v1 | No disponible (base) | 4096 palabras en una pasada | Falla en WebGPU entre 3500 y 3600 palabras en una pasada | Apache-2.0 | Hugging Face |
| fastino/gliner2.5-multi-v1 | No disponible (multi) | 4096 palabras en una pasada | Falla en WebGPU entre 3500 y 3600 palabras en una pasada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El AST completo de clasificación Kleene no está portado a ONNX; las reglas `implies`/`excludes` del README se implementan como beam en JavaScript.
- Los registros latentes o sin ancla no están exportados.
- En WebGPU, base y multi fallan con documentos de más de ~3500 palabras en una sola pasada; hay que usar las API `*_long` con ventanas de 384 palabras.
- El pad de 512 palabras de `attrs.onnx` es una ventana de recorte alrededor de la mención, no un límite de longitud del documento.
- `pair_valid` en ONNX es todo verdadero; el host debe descartar slots con `start >= end` antes del solapamiento.
- La decodificación depende del host JavaScript: sin él, los grafos ONNX no producen resultados completos.
- No se declaran idiomas soportados; no asumir cobertura multilingüe sin verificar.
- Riesgo de alucinación en etiquetas definidas por el usuario: al ser zero-shot, etiquetas ambiguas o solapadas pueden producir asignaciones incorrectas; las reglas `implies`/`excludes` ayudan pero no lo eliminan.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los checkpoints base de Fastino y del host de Pastel-Cloud OÜ.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación reciente (creada el 2026-11-26) sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Rochana09/gliner2.5-small-v1-onnx-q4
- Modelo base: https://huggingface.co/fastino/gliner2.5-small-v1
- Host JavaScript: https://github.com/Pastel-Org/gliner2.5-onnx-webgpu
- Demo en vivo: https://gliner25-onnx-webgpu.pages.dev
- Fastino: https://fastino.ai
- Pastel-Cloud OÜ: https://github.com/Pastel-Org
