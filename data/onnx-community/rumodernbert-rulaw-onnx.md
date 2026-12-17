# onnx-community/RuModernBERT-ruLaw-ONNX

## Resumen

RuModernBERT-ruLaw-ONNX es la conversión a formato ONNX del modelo TryDotAtwo/RuModernBERT-ruLaw, un encoder ModernBERT orientado al dominio jurídico en ruso. Lo publica la comunidad onnx-community mediante un proceso automático de conversión, con el objetivo de que el modelo pueda ejecutarse en navegador y en entornos JavaScript mediante Transformers.js, sin necesidad de un stack de Python.

El modelo original parte del encoder deepvk/RuModernBERT-base, sobre el que se realizó preentrenamiento continuado con masked language modeling (MLM) usando el corpus legal irlspbru/RusLawOD. Sobre ese encoder compartido se añaden cuatro cabezas de inferencia: clasificación de tipo de documento, clasificación legal multi-etiqueta, predicción multi-etiqueta de palabras clave y reconocimiento de entidades nombradas (NER) en textos legales.

Su relevancia radica en que cubre una tarea de nicho (procesamiento de documentos jurídicos rusos) con un formato ligero y portable (ONNX), lo que facilita integrarlo en aplicaciones web o pipelines sin GPU dedicada. El repositorio ocupa 1,8 GB e incluye los pesos en varios formatos de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención lineal y RoPE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo incluye variantes ONNX; no se detallan los niveles) |
| Idiomas soportados | ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | ONNX (para Transformers.js); modelo base en safetensors |
| Libreria | transformers.js |
| Tamano del repositorio | 1,8 GB |
| Modelo base | TryDotAtwo/RuModernBERT-ruLaw |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo se construye sobre deepvk/RuModernBERT-base, un encoder de la familia ModernBERT adaptado al ruso. ModernBERT sustituye la atención cuadrática clásica por atención lineal y utiliza codificaciones posicionales rotatorias (RoPE), lo que permite procesar secuencias más largas con menor coste computacional que un BERT estándar.

El entrenamiento consta de dos fases. Primero, preentrenamiento continuado con MLM sobre el corpus jurídico irlspbru/RusLawOD (campo `textIPS`). Después, se entrenan cuatro cabezas sobre el encoder compartido: `doc_type` (clasificación de tipo de documento a partir de `doc_typeIPS`), `classifier` (clasificador legal multi-etiqueta desde `classifierByIPS`), `keywords` (predicción multi-etiqueta de palabras clave desde `keywordsByIPS`) y `ner` (etiquetado de tokens con el dataset TryDotAtwo/russian-legal-ner). Las cabezas de nivel documento usan conjuntamente `headingIPS` y `textIPS` como entrada. La validación externa de MLM se realiza con el benchmark lawful-good-project/sud-resh-benchmark.

## Capacidades

- Clasificación de tipo de documento jurídico ruso (cabeza `doc_type`).
- Clasificación legal multi-etiqueta de documentos (cabeza `classifier`).
- Predicción multi-etiqueta de palabras clave legales (cabeza `keywords`).
- Reconocimiento de entidades nombradas en textos legales (cabeza `ner`).
- Rellenado de máscaras (masked language modeling) sobre texto jurídico en ruso.
- Procesamiento de documento completo combinando encabezado (`headingIPS`) y cuerpo (`textIPS`).
- Ejecución en navegador y entornos JavaScript mediante Transformers.js (pipeline `text-classification`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Clasificación automática de expedientes en un gestor documental legal: la cabeza `doc_type` permite etiquetar cada documento entrante (contrato, sentencia, demanda, etc.) al subirlo, usando el par encabezado+cuerpo como entrada.
- Etiquetado temático de contratos y resoluciones: la cabeza `classifier` asigna múltiples categorías legales a cada documento, útil para triaje y enrutado a departamentos especializados.
- Extracción de palabras clave para indexación y búsqueda: la cabeza `keywords` genera términos clave que alimentan un motor de búsqueda interno o un sistema de recomendación de jurisprudencia.
- Reconocimiento de entidades en textos legales: la cabeza `ner` detecta nombres de partes, órganos, fechas o referencias normativas, lo que sirve para poblar bases de datos estructuradas a partir de documentos no estructurados.
- Anonimización previa a publicación: combinando NER con reglas se pueden localizar entidades sensibles antes de exponer documentos en un portal público.
- Aplicación web cliente sin backend: al estar en ONNX y ser compatible con Transformers.js, el modelo puede ejecutarse en el navegador para clasificar documentos localmente, evitando enviar textos legales confidenciales a un servidor.
- Validación de calidad de corpus jurídicos: el modelo puede puntuar la coherencia lingüística de textos legales mediante MLM, útil para filtrar datasets antes de entrenar otros modelos.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| RusLawOD MLM validation | eval loss | 0,1337 |
| RusLawOD MLM validation | train loss | 0,1537 |
| Sud-resh MLM benchmark (este modelo) | eval loss | 0,4473 |
| Sud-resh MLM benchmark (deepvk/RuModernBERT-base) | eval loss | 0,5172 |
| Sud-resh MLM benchmark | mejora de perplejidad vs base | ~6,8 % |
| NER test | precision | 0,9970 |
| NER test | recall | 0,9884 |
| NER test | F1 | 0,9927 |
| NER test | loss | 0,00133 |
| Multitask document heads | final train loss | 0,0193 |

Los resultados provienen de ejecuciones internas de entrenamiento y evaluación del autor. La model card advierte explícitamente de que la calidad de las cabezas de documento debe validarse en tareas legales downstream con conjuntos de retención antes de usarlas en producción.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ONNX ocupa 1,8 GB, por lo que la inferencia con una de las variantes cuantizadas debería caber en GPU de consumo; el tamaño exacto por variante no se detalla.
- GPU recomendadas: no disponible. El modelo base requiere un runtime compatible con FlashAttention 2 para el pipeline de Python original (`legal_modernbert`); la versión ONNX/Transformers.js no tiene ese requisito.
- GPU de consumo: al ser un encoder ModernBERT con variantes ONNX, es plausible su ejecución en GPUs de gama media y en CPU, aunque no se publican cifras concretas.
- Opciones de despliegue: Transformers.js (navegador/Node.js), runtime ONNX (onnxruntime). Para el modelo original en Python, el pipeline `legal_modernbert` con FlashAttention 2.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| RuModernBERT-ruLaw-ONNX | ModernBERT (encoder) | no disponible | no disponible | ruso | no disponible | ONNX |
| deepvk/RuModernBERT-base | ModernBERT (encoder) | no disponible | no disponible | ruso | no disponible | safetensors |
| TryDotAtwo/RuModernBERT-ruLaw | ModernBERT (encoder) + 4 cabezas | no disponible | no disponible | ruso | no disponible | safetensors |

La diferencia principal frente a deepvk/RuModernBERT-base es el preentrenamiento continuado en dominio jurídico (mejora de ~6,8 % de perplejidad en Sud-resh) y la incorporación de cabezas especializadas. Frente al modelo original TryDotAtwo/RuModernBERT-ruLaw, la versión ONNX añade portabilidad a Transformers.js a cambio de perder el pipeline Python con FlashAttention 2.

## Limitaciones y advertencias

- Solo soporta ruso; no está entrenado ni validado para otros idiomas.
- Es un encoder de clasificación/MLM, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Los benchmarks publicados son ejecuciones internas del autor; la calidad de las cabezas de documento no está validada en tareas downstream independientes.
- La licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio original.
- El pipeline original en Python exige un runtime compatible con FlashAttention 2; la versión ONNX elimina ese requisito pero no se documentan métricas de rendimiento en ese formato.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en documentos atípicos o fuera de la distribución del corpus RusLawOD.
- La conversión ONNX es automática y no se detallan verificaciones de equivalencia numérica frente al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (versión ONNX): https://huggingface.co/onnx-community/RuModernBERT-ruLaw-ONNX
- Modelo base original: https://huggingface.co/TryDotAtwo/RuModernBERT-ruLaw
- Encoder base: https://huggingface.co/deepvk/RuModernBERT-base
- Dataset RusLawOD: https://huggingface.co/datasets/irlspbru/RusLawOD
- Dataset NER legal ruso: https://huggingface.co/datasets/TryDotAtwo/russian-legal-ner
- Benchmark Sud-resh: https://huggingface.co/datasets/lawful-good-project/sud-resh-benchmark
- Space de conversión a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentación de Transformers.js (text-classification): https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.TextClassificationPipeline
