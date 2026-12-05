# sidharthjatt/reasonable-doubt-deberta-ledgar

## Resumen

`reasonable-doubt-deberta-ledgar` es un modelo de clasificación de texto en inglés desarrollado por el usuario sidharthjatt, consistente en un fine-tuning de `microsoft/deberta-v3-base` sobre la tarea LEDGAR del benchmark LexGLUE. Su función es asignar a una cláusula contractual una de 100 categorías de tipo de provisión legal (por ejemplo, indemnización, terminación, ley aplicable). El modelo se distribuye exclusivamente en formato ONNX FP32 y es el artefacto que sirve la demo del proyecto "cost-aware-contract-intelligence".

La relevancia práctica del modelo reside en dos decisiones de diseño: por un lado, se publican los mismos ficheros que usa la demo en producción, con hashes SHA-256 verificables; por otro, incorpora un mecanismo de abstención calibrado (`router_threshold_fp32.json`) que marca aproximadamente el 4 % de las entradas con menor confianza como `needs_review`, en lugar de forzar una predicción. Sobre esas filas la precisión cae a ~0,35 frente a ~0,87 global, lo que hace el flag informativo y honesto.

El modelo tiene 100 clases de salida (99 predichas sobre la muestra de test), una ventana de 512 tokens y está entrenado sobre filings del SEC EDGAR estadounidense de 2016-2017, evaluado sobre 2019. Es un modelo de investigación, no asesoramiento legal, y su licencia es CC-BY-4.0 para arrastrar la del dataset de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, attention disentangled, variante base) |
| Parámetros totales | no disponible (modelo base `microsoft/deberta-v3-base`, ~86M habituales en DeBERTa-v3-base; no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (cláusulas más largas se truncan) |
| Tipos de cuantización | FP32 servido; INT8 no servido (falla en CPUs sin AVX-512 VNNI) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`model.onnx`), tokenizer SentencePiece (`spm.model`, `tokenizer.json`) |
| Tarea | Clasificación de texto multi-clase (100 etiquetas) |
| Dataset de entrenamiento | `coastalcph/lex_glue` (LEDGAR) |
| Tamaño del repo | 0,7 GB |
| Librería | onnx |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base fine-tuneado para clasificación de secuencias. DeBERTa-v3 introduce atención disentangled (contenido y posición separados en dos vectores) y sustituye el enmascaramiento MLM de BERT por Replaced Token Detection, con embeddings de posición relativos. El fine-tuning añade una cabeza de clasificación sobre el token `[CLS]` con 100 salidas correspondientes a los tipos de provisión de LEDGAR.

Los datos provienen del split LEDGAR de LexGLUE, con partición cronológica (train 2016-2017, dev 2018, test 2019) en lugar de aleatoria. La evaluación reportada se realizó sobre `test_3000`, una muestra fija de 3.000 filas del split de test, con un único seed de entrenamiento (sin estimación de varianza). El autor documenta además un experimento de escalado: enviar las filas marcadas como dudosas a un LLM grande no mejoró el macro-F1 (+0,0008, IC 95 % [-0,0060, +0,0072]), lo que motivó la estrategia de abstención en lugar de un segundo modelo. No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO (no aplicable a un encoder de clasificación).

## Capacidades

- Clasificación de cláusulas contractuales en 100 tipos de provisión legal (LEDGAR).
- Salida de etiqueta única por cláusula (single-label sobre 100 clases).
- Mecanismo de abstención: flag `needs_review` cuando el margen entre las dos clases top cae por debajo de un umbral calibrado en dev (nunca en test), que marca ~4 % de entradas.
- Inferencia ONNX FP32 portable (probada en arm64 / Apple Silicon con onnxruntime 1.29.0).
- Compatible con Text Embeddings Inference y endpoints (según tags del repo).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador.
- Capacidad multilingüe: no; solo inglés.
- Capacidad especial: umbral de confianza calibrado publicado junto a los pesos.

## Casos de uso

- Triaje de contratos en un pipeline de revisión legal: el modelo etiqueta cada cláusula con su tipo de provisión y el flag `needs_review` permite derivar solo el ~4 % dudoso a revisión humana, reduciendo coste de revisión manual.
- Enrutamiento documental: clasificar cláusulas por tipo para alimentar un índice o un sistema de extracción posterior (por ejemplo, separar indemnizaciones de terminaciones antes de aplicar reglas específicas).
- Detección de cláusulas ausentes o inesperadas: comparar la distribución de tipos predichos de un contrato contra una plantilla de referencia para señalar provisiones faltantes.
- Preprocesado para LLMs: usar las etiquetas como metadatos que permitan consultas filtradas ("muéstrame todas las cláusulas de ley aplicable") sin enviar el contrato completo a un modelo generativo.
- Análisis de carteras de contratos SEC EDGAR Exhibit-10: agregar estadísticas de tipos de provisión por empresa o por año, aprovechando que el modelo está entrenado sobre ese dominio concreto.
- Control de calidad en pipelines de extracción: usar la confianza del clasificador como señal para descartar o marcar segmentos mal extraídos antes de procesarlos con modelos más caros.
- Despliegue en edge o CPU: al ser ONNX FP32 y ligero, puede ejecutarse en portátiles o servidores sin GPU para clasificación por lotes de contratos.

## Benchmarks y rendimiento

Datos reportados por el autor sobre `test_3000` (muestra fija de 3.000 filas del split de test LEDGAR, filings de 2019), medidos en ONNX FP32 sobre arm64 (Apple Silicon) con onnxruntime 1.29.0:

| Métrica | Valor |
|---|---|
| Macro-F1 (`test_3000`) | 0,8091 |
| Accuracy (`test_3000`) | 0,8733 |
| Clases | 100 (99 predichas en `test_3000`) |
| Seeds | uno |
| Accuracy en filas `needs_review` | ~0,35 |
| Accuracy global | ~0,87 |
| Mejora al escalar a LLM grande | +0,0008 macro-F1, IC 95 % [-0,0060, +0,0072] |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 0,7 GB en FP32, por lo que la inferencia cabe holgadamente en GPUs consumer (menos de 2 GB de pesos).
- GPU recomendadas: cualquier GPU con suficiente memoria para un encoder base (~86M parámetros); no se especifican modelos concretos.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060, RTX 4090, etc.).
- CPU: viable en FP32; el autor advierte que la versión INT8 falla silenciosamente en CPUs sin AVX-512 VNNI, por lo que recomienda servir FP32.
- Opciones de despliegue: ONNX Runtime (probado 1.29.0 en arm64), Text Embeddings Inference (según tags), endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `reasonable-doubt-deberta-ledgar` | no disponible (base DeBERTa-v3-base) | 512 | Clasificación LEDGAR (100 clases) | cc-by-4.0 | Hugging Face, ONNX |
| `microsoft/deberta-v3-base` | ~86M (no confirmado) | 512 | Modelo base (MLM/RTD) | MIT | Hugging Face |
| Otros fine-tunes LEDGAR de la comunidad | no disponible | 512 | Clasificación LEDGAR | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Un solo seed: las métricas no tienen estimación de varianza; no se puede evaluar la estabilidad del entrenamiento.
- `needs_review` indica baja confianza, no una segunda opinión: en esas filas la accuracy es ~0,35 frente a ~0,87 global.
- Dominio restringido a filings SEC EDGAR Exhibit-10 de EE. UU.; otras jurisdicciones, tipos de contrato e idiomas no han sido probados.
- Deriva temporal: entrenado en 2016-2017 y evaluado en 2019; los filings posteriores no están medidos.
- Cláusulas de más de 512 tokens se truncan, lo que puede perder información relevante.
- Las clases raras obtienen puntuaciones muy por debajo de la media global.
- INT8 no se sirve: en CPUs sin AVX-512 VNNI la versión INT8 cae a accuracy de azar sin lanzar error.
- Licencia: CC-BY-4.0 arrastrada del dataset; la propia model card advierte que la sección de licencia en prosa de `coastalcph/lex_glue` está sin rellenar (`[More Information Needed]`), por lo que conviene confirmar términos con los autores de LexGLUE si la distinción importa.
- No es asesoramiento legal ni sustituye la lectura del contrato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sidharthjatt/reasonable-doubt-deberta-ledgar
- Repositorio del proyecto (código, scripts y evaluación): https://github.com/sidharthjatt/cost-aware-contract-intelligence
- Paper LexGLUE (arXiv): https://arxiv.org/abs/2110.00976
- Paper DeBERTa (arXiv): https://arxiv.org/abs/2006.03654
- Paper DeBERTaV3 (arXiv): https://arxiv.org/abs/2111.09543
- Paper LEDGAR (LREC 2020): https://aclanthology.org/2020.lrec-1.155/
- Dataset LexGLUE en Hugging Face: https://huggingface.co/datasets/coastalcph/lex_glue
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
