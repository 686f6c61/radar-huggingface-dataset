# roboco-io/drc-violation-tagging

## Resumen

DRC violation tagging es un modelo de clasificación de texto desarrollado por roboco-io, un fine-tune de `distilbert-base-uncased` especializado en etiquetar hallazgos de verificación de reglas de diseño (DRC, design rule check) en circuitos integrados. El modelo recibe una descripción textual de un hallazgo de layout y la clasifica en una de tres familias de violación: enclosure (recubrimiento), spacing (espaciado) o width (anchura). Está pensado para el dominio de diseño físico de semiconductores, concretamente para el flujo de SKY130 y la capa de metal 1 (m1).

Se trata de un modelo encoder-only de 66,9 millones de parámetros, con una ventana de contexto corta (la model card usa `max_length=128` en el ejemplo), y un tamaño de repositorio de 0,3 GB. Su relevancia es acotada y muy específica: automatiza el triaje de informes DRC generados por herramientas como KLayout, reduciendo el trabajo manual de clasificar y priorizar violaciones en prototipos sintéticos.

El modelo se publicó en diciembre de 2026 bajo licencia Apache-2.0 y cuenta con un volumen de descargas muy bajo (21 descargas, 0 likes en el momento de la consulta), lo que sugiere un uso experimental o de nicho. La evaluación reportada por el autor se realizó sobre un conjunto sintético propio y no sobre diseños de producción reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.779 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de uso aplica `max_length=128` |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; admite cuantización estándar de transformers, no documentada) |
| Idiomas soportados | No disponible (base `distilbert-base-uncased`, entrenado en inglés; el modelo card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `distilbert/distilbert-base-uncased`, un transformer encoder-only de 6 capas y 66,9 millones de parámetros obtenido por destilación de BERT-base. La cabeza de clasificación se reentrena para una tarea de clasificación multiclase con tres etiquetas: enclosure, spacing y width.

Los datos de entrenamiento son rectángulos sintéticos de la capa m1 de SKY130, generados y verificados con KLayout aplicando los umbrales públicos de reglas de m1 de SKY130. Las entradas combinan una descripción del fallo y coordenadas en nanómetros de las capas implicadas (por ejemplo, metal1 y mcon), separadas por el token `[SEP]`. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en un encoder de clasificación). Las fuentes y licencias de los datos se registran en un fichero `release.json` del repositorio.

## Capacidades

- Clasificación de hallazgos DRC en tres familias: enclosure, spacing y width.
- Procesamiento de descripciones textuales estructuradas con coordenadas en nanómetros y capas de layout.
- Inferencia rápida y de bajo coste computacional por su tamaño reducido (66,9 M de parámetros).
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference y endpoints (según los tags del repositorio).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe no documentada; la base es `uncased` en inglés.

## Casos de uso

- Triaje automático de informes DRC en prototipos SKY130: el modelo clasifica cada hallazgo de m1 en enclosure, spacing o width, permitiendo agrupar y priorizar la revisión manual de los informes generados por KLayout.
- Preprocesado en pipelines de verificación física: integrado como paso de etiquetado tras la ejecución de KLayout, asigna una categoría a cada violación antes de enviarla a un sistema de gestión de incidencias o a un dashboard.
- Filtrado y enrutado de violaciones: en un flujo con múltiples familias de reglas, el modelo dirige cada hallazgo al equipo o script de corrección correspondiente según su categoría.
- Análisis de tendencias en lotes de diseño: al clasificar grandes volúmenes de hallazgos sintéticos, permite agregar estadísticas por tipo de violación y detectar patrones recurrentes en una librería de celdas.
- Etiquetado asistido para curación de datasets: el modelo puede pre-etiquetar nuevos hallazgos DRC para que un ingeniero los revise y corrija, acelerando la construcción de conjuntos de datos etiquetados.
- Docencia y experimentación en flujos open source de silicio: sirve como ejemplo práctico de aplicación de NLP a EDA dentro del ecosistema SKY130 y OpenLane, con coste de inferencia mínimo.
- Validación de reglas en CI de layout: en un pipeline que ejecuta DRC sobre cada commit de un diseño, el modelo puede categorizar automáticamente los fallos nuevos y bloquear la integración según la familia de violación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| sky130-m1-synthetic-prototype-heldout-v1 | macro-F1 | 1,000000 |
| Baseline description-keywords-v1 | macro-F1 | 0,533333 |

La evaluación se realizó el 2026-12-01 sobre un split held-out de 72 hallazgos agrupados por prototipo de layout. El resultado perfecto (macro-F1 = 1,0) debe interpretarse con cautela: el conjunto es sintético, con tres familias de reglas, rectángulos generados y plantillas de descripción fijas, por lo que no refleja el rendimiento en diseños de producción ni en informes de otras herramientas DRC.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parámetros, ~268 MB de pesos), y por debajo de 200 MB con cuantización a int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona correctamente en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (TEI), endpoints compatibles, y exportación a ONNX para inferencia optimizada.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roboco-io/drc-violation-tagging | 66,9 M | ~128 tokens (uso documentado) | Clasificación DRC (3 clases) | Apache-2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generalista | Apache-2.0 | Hugging Face |
| Baseline description-keywords-v1 | No disponible | No disponible | Clasificación DRC por palabras clave | No disponible | Referenciado en la model card |

No se dispone de otros modelos públicos comparables especializados en clasificación de violaciones DRC en la información proporcionada.

## Limitaciones y advertencias

- El benchmark se realizó sobre datos sintéticos con tres familias de reglas y plantillas de descripción fijas; el rendimiento en diseños de producción, violaciones mixtas o informes de otras herramientas DRC no se ha evaluado.
- El macro-F1 de 1,0 en el conjunto held-out sugiere posible sobreajuste a las plantillas sintéticas y no garantiza generalización.
- Solo cubre la capa m1 de SKY130; no se documenta soporte para otras capas, tecnologías o nodos.
- La base es `distilbert-base-uncased`, por lo que el modelo está orientado a texto en inglés y no se declaran idiomas soportados.
- Ventana de contexto corta (el ejemplo usa 128 tokens), lo que limita descripciones largas o informes completos.
- Riesgo de alucinación inherente a un clasificador: puede asignar categorías incorrectas con alta confianza en entradas fuera de distribución.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos puede heredar sesgos de las plantillas de generación.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Volumen de adopción muy bajo (21 descargas), sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roboco-io/drc-violation-tagging
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- KLayout (herramienta DRC): https://www.klayout.de/
- SKY130 PDK: https://skywater-pdk.readthedocs.io/
