# Sat-26/wangchanberta-wongnai-stars

## Resumen

WangchanBERTa Wongnai Stars es un modelo de clasificación de texto en tailandés desarrollado por el usuario Sat-26, que predice la puntuación en estrellas (de 1 a 5) de una reseña de restaurante. Se trata de un ajuste fino del modelo base WangchanBERTa (airesearch/wangchanberta-base-att-spm-uncased) sobre 32.000 reseñas del corpus público Wongnai.

La relevancia del modelo reside en su aplicación directa al análisis de sentimiento granular (regresión ordinal disfrazada de clasificación) en tailandés, un idioma con menos recursos que el inglés, y en su distribución dual en formato PyTorch/safetensors y ONNX cuantizado a 8 bits para ejecución en navegador mediante transformers.js. Con 105,2 millones de parámetros, su tamaño permite despliegue en GPU de consumo y en entornos web sin servidor.

El modelo emplea una función de pérdida con pesos de clase para compensar el desbalance natural del corpus, donde las reseñas de 1 y 2 estrellas son escasas. Su contexto efectivo de entrada se trunca a 416 tokens, lo que lo limita a reseñas de longitud media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like, CamemBERT/WangchanBERTa) |
| Parametros totales | 105.248.261 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 416 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | 8-bit ONNX (aproximadamente 100 MB); safetensors en precisión completa |
| Idiomas soportados | Tailandés (th) |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors, ONNX (cuantizado 8-bit), PyTorch |

## Arquitectura y entrenamiento

El modelo es una instancia de WangchanBERTa-base, un transformer encoder derivado de CamemBERT y adaptado al tailandés mediante un tokenizador SentencePiece específico (att-spm-uncased, sin distinción de mayúsculas). La arquitectura sigue el diseño estándar BERT: 12 capas de encoder, representación de 768 dimensiones y 12 cabezas de atención, con una capa de clasificación de 5 clases añadida sobre el token [CLS].

El ajuste fino se realizó sobre 32.000 reseñas del corpus Wongnai, divididas en entrenamiento y un test de 4.000 reseñas. Se aplicó una pérdida ponderada por clase (class-weighted loss) para contrarrestar la escasez de reseñas de 1 y 2 estrellas. El texto se preprocesa de forma específica: minúsculas, colapso de espacios y sustitución de cada espacio por el token especial `<_>`, una convención de WangchanBERTa. La secuencia se trunca a 416 tokens.

## Capacidades

- Clasificación de texto en tailandés: asigna una puntuación de 1 a 5 a reseñas escritas en tailandés.
- Análisis de sentimiento granular ordinal, con la mayoría de los errores a una estrella de distancia.
- Inferencia en navegador mediante transformers.js con el modelo ONNX cuantizado a 8 bits.
- Ejecución en servidor con la librería transformers (pipeline text-classification) y text-embeddings-inference.
- Compatible con endpoints (endpoints_compatible).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Clasificación automática de reseñas de restaurantes: el modelo asigna una puntuación de 1 a 5 a cada reseña nueva, permitiendo agregar valoraciones por local sin revisión manual.
- Monitorización de opinión en plataformas de delivery: procesar en lote reseñas tailandesas para detectar locales con caída de satisfacción mediante la distribución de estrellas predichas.
- Enrutamiento de atención al cliente: priorizar reseñas con predicción de 1 o 2 estrellas para revisión humana inmediata en un flujo de gestión de incidencias.
- Análisis de sentimiento de bajo coste en navegador: usar la versión ONNX 8-bit (aproximadamente 100 MB) para clasificar reseñas localmente en el cliente mediante transformers.js, sin enviar datos a un servidor.
- Enriquecimiento de datasets para investigación: etiquetar automáticamente reseñas no anotadas del corpus Wongnai para ampliar conjuntos de entrenamiento o comparar modelos.
- Análisis de series temporales de satisfacción: calcular la puntuación media predicha por semana o por ciudad a partir de reseñas, usando las predicciones del modelo como variable de resultado.
- Filtrado previo a modelos generativos: descartar o marcar reseñas claramente negativas antes de pasarlas a un sistema de respuesta automática en tailandés.

## Benchmarks y rendimiento

Resultados reportados en el split de test de 4.000 reseñas:

| Modelo | Accuracy | Macro F1 | MAE (estrellas) |
|---|---|---|---|
| Este modelo (precisión completa) | 0,552 | 0,546 | 0,482 |
| Este modelo, ONNX 8-bit (navegador) | 0,543 | 0,544 | 0,495 |
| Baseline TF-IDF + regresión logística | 0,528 | 0,461 | 0,529 |

El modelo supera al baseline TF-IDF en Accuracy (+0,024), Macro F1 (+0,085) y MAE (-0,047). La versión cuantizada a 8 bits pierde 0,009 de Accuracy respecto a la versión completa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en precisión completa: modelo de aproximadamente 420 MB (105 M parámetros en float32); cabe en GPU con 2 GB de VRAM o más.
- Inferencia con ONNX 8-bit: aproximadamente 100 MB, ejecutable en CPU y en navegador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Cabe en GPU de consumo sin problemas.
- Despliegue: transformers (pipeline text-classification), text-embeddings-inference, transformers.js en cliente, llama.cpp no aplica (no hay GGUF).
- Latencia y throughput: no disponibles. La clasificación de una reseña de hasta 416 tokens en GPU de consumo es del orden de milisegundos, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Sat-26/wangchanberta-wongnai-stars) | 105,2 M | 416 tokens | Accuracy 0,552; Macro F1 0,546 en test Wongnai | LGPL-3.0 | Hugging Face, ONNX 8-bit para transformers.js |
| airesearch/wangchanberta-base-att-spm-uncased | 105 M | 512 tokens (por defecto) | Modelo base sin ajuste a estrellas | MIT (según el repositorio de AIResearch) | Hugging Face |
| Baseline TF-IDF + regresión logística | no aplica | no aplica | Accuracy 0,528; Macro F1 0,461 | no disponible | Repositorio del autor |
| Modelos de sentimiento en tailandés de la comparativa Wongnai | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El preprocesado es obligatorio: lowercase, colapso de espacios y sustitución de cada espacio por `<_>`. Omitirlo degrada gravemente las predicciones.
- Los pesos de clase hacen que el modelo prediga 5 estrellas con más frecuencia de la real; es un sesgo sistemático relevante en producción.
- Accuracy moderada (0,552) y Macro F1 de 0,546: el modelo no es fiable para decisiones críticas sin revisión humana.
- Riesgo de alucinación no aplica (tarea de clasificación), pero sí riesgo de etiquetas incorrectas con más de una estrella de desviación.
- Limitado a tailandés; no soporta otros idiomas.
- Contexto truncado a 416 tokens; reseñas más largas pierden información.
- Licencia LGPL-3.0: requiere cumplir obligaciones copyleft (distribución de la licencia y del código fuente modificado del modelo si se redistribuye); puede ser un obstáculo para uso comercial cerrado, conviene revisar las implicaciones legales.
- La cuantización a 8-bit reduce ligeramente la precisión (Accuracy 0,543 frente a 0,552).
- Modelo recién publicado (creado el 24 de diciembre de 2026) con 0 descargas y 0 likes: validación externa nula y riesgo de que los artefactos cambien sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sat-26/wangchanberta-wongnai-stars
- Modelo base: https://huggingface.co/airesearch/wangchanberta-base-att-spm-uncased
- Demo en Spaces: https://huggingface.co/spaces/Sat-26/thai-review-analyzer
- Código, split y análisis de errores: https://github.com/Satwik-26/thai-review-analyzer
- Corpus Wongnai: https://github.com/wongnai/wongnai-corpus
