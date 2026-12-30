# Vaibhavi466/inteldoc-distilbert

## Resumen

IntelDoc document classifier es un modelo de clasificación de texto basado en DistilBERT, un transformer encoder derivado de BERT mediante destilación, afinado por el usuario Vaibhavi466 para clasificar el texto OCR de documentos escaneados en seis categorías: correo electrónico, formulario, factura, carta, artículo de prensa y currículum.

El problema que resuelve es la clasificación automática de documentos tras la fase de OCR, un paso habitual en pipelines de gestión documental, digitalización de archivos y automatización de procesos de negocio. Al estar construido sobre DistilBERT, el modelo tiene un coste computacional muy reducido (aproximadamente 67 millones de parámetros y un repositorio de 0,3 GB), lo que permite desplegarlo en CPU o en GPUs de consumo con baja latencia.

Es relevante porque ofrece un punto de partida ligero y desplegable con infraestructura de Transformers y de Text Embeddings Inference, sin dependencias de modelos generativos. No obstante, se trata de un modelo de autor individual, con cero descargas y sin licencia declarada explícitamente en los metadatos del Hub, por lo que su adopción en producción requiere verificar la licencia y la trazabilidad del conjunto de datos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base) |
| Parametros totales | 66.958.086 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (DistilBERT base usa habitualmente 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización derivada no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas con aproximadamente 66,9 millones de parámetros obtenido mediante destilación del conocimiento de BERT base. La tarea de cabecera es clasificación de texto con seis clases de documento: email, form, invoice, letter, news_article y resume.

La model card indica que fue entrenado sobre documentos empresariales escaneados antiguos y que reporta una precisión (accuracy) de 0,907 y un macro F1 de 0,907 sobre un conjunto de test reservado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, el uso de técnicas de RLHF/DPO (poco habituales en un encoder de clasificación) ni el proceso de congelado de capas. El código y la evaluación se publican en el repositorio indicado en la tarjeta.

## Capacidades

- Clasificación de texto en seis clases de documento (email, form, invoice, letter, news_article, resume) a partir del texto OCR.
- Inferencia rápida y ligera orientada a pipelines de producción de bajo coste.
- Compatibilidad con la librería Transformers y con Text Embeddings Inference (endpoints compatibles según tags del Hub).
- Soporte monolingüe en inglés: está destinado a texto OCR en inglés.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de pensamiento. Es un clasificador discriminativo, no un modelo generativo.

## Casos de uso

- Clasificación de documentos digitalizados en archivos y gestorías: tras aplicar OCR a un lote de escaneos, el modelo etiqueta cada documento como factura, formulario, carta, etc., para enrutarlo al flujo de trabajo adecuado.
- Automatización de procesos en cuentas por pagar: detectar facturas en grandes volúmenes de correo y documentación escaneada antes de extraer importes y fechas.
- Gestión de expedientes en recursos humanos: separar currículums de cartas y formularios en procesos de selección a partir del texto OCR.
- Enrutado de correspondencia empresarial: distinguir cartas de correos electrónicos y artículos de prensa en un sistema de atención documental.
- Etiquetado y enriquecimiento de corpus para entrenamiento: usar el clasificador como anotador débil para preclasificar documentos antes de una revisión humana.
- Filtrado previo en pipelines de extracción de información: reducir el número de documentos que llegan a un extractor más costoso descartando o separando por tipo con un modelo de 67 millones de parámetros.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Accuracy (test reservado) | 0,907 |
| Macro F1 (test reservado) | 0,907 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 268 MB de pesos (67 M de parámetros), con picos de memoria adicionales por activaciones que dependen de la longitud de secuencia y del tamaño de lote.
- Cabe holgadamente en GPU de consumo como GTX 1660, RTX 3060, RTX 4060 o RTX 4090, y también en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers (PyTorch), Text Embeddings Inference, y conversión a ONNX o cuantización a int8 para CPU.
- No se dispone de datos de latencia y throughput en la información proporcionada. Tamaño del repositorio: 0,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntelDoc document classifier | 66,9 M | No disponible | Clasificación de 6 clases de documento | No disponible | Hugging Face (Vaibhavi466/inteldoc-distilbert) |
| distilbert-base-uncased (modelo base) | 66,9 M | 512 tokens (uso habitual del base) | Clasificación general, punto de partida para fine-tuning | Apache 2.0 según la ficha pública del base | Hugging Face (distilbert/distilbert-base-uncased) |
| BERT base uncased | 110 M | 512 tokens (uso habitual) | Clasificación general | Apache 2.0 según la ficha pública de BERT | Hugging Face (google-bert/bert-base-uncased) |

La comparativa con modelos de clasificación de documentos específicos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre documentos empresariales escaneados antiguos; la propia model card advierte de que los resultados en documentos modernos pueden diferir.
- Sólo soporta inglés; el texto OCR en otros idiomas no está cubierto.
- Licencia no declarada en los metadatos del Hub: antes de usarlo en producción o con fines comerciales hay que verificar los términos en el repositorio o contactar con el autor.
- Modelo de autor individual con cero descargas y cero likes: fiabilidad y mantenimiento no contrastados por la comunidad.
- El conjunto de evaluación y los benchmarks detallados no están publicados en la información disponible; accuracy y macro F1 provienen únicamente del autor.
- Depende de la calidad del texto OCR previo: errores de reconocimiento degradan la clasificación.
- Es un clasificador discriminativo: no genera texto ni soporta tool calling, agentes ni visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vaibhavi466/inteldoc-distilbert
- Repositorio de código, evaluación y limitaciones: https://github.com/vaibhavi466/IntelDoc-AI
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
