# obergy/finetuning-sentiment-model-3000-sample-3-epochs

## Resumen

`finetuning-sentiment-model-3000-sample-3-epochs` es un modelo de clasificación de texto (análisis de sentimiento binario o multiclase, no especificado) obtenido mediante fine-tuning supervisado de `distilbert-base-uncased` sobre un conjunto de datos de 3000 muestras del que el autor no aporta detalles. Lo publica el usuario de Hugging Face `obergy` bajo licencia Apache 2.0 y está pensado como experimento de ajuste fino más que como modelo de producción.

Se trata de un DistilBERT estándar: un transformer encoder de 6 capas y 66.955.010 parámetros (~67 M), la versión destilada de BERT-base que reduce el tamaño en un 40 % y conserva aproximadamente el 97 % del rendimiento del original en tareas de comprensión del lenguaje. El modelo se ha entrenado durante 3 épocas con un learning rate de 2e-5, batch size de 16 y el optimizador AdamW fused, y alcanza un accuracy de 0,8567 y un F1 de 0,8401 en el conjunto de evaluación.

Su relevancia es limitada: es un artefacto de aprendizaje con solo 34 descargas y sin model card completada (el autor deja secciones como "More information needed"). Resulta útil como referencia de un pipeline de fine-tuning reproducible con `Trainer` de Transformers, pero no como base para aplicaciones reales sin una validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion dinamica de PyTorch y ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es solo ingles, `uncased`; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT: un transformer encoder de 6 capas, 12 cabezas de atención, dimensión oculta de 768 y 66 M de parámetros, con una cabeza de clasificación lineal sobre el token `[CLS]`. El modelo base `distilbert-base-uncased` fue entrenado por destilación de BERT-base con un objetivo combinado de destilación, masked language modeling y similitud coseno entre estados ocultos, y tokeniza en minúsculas con un vocabulario WordPiece de 30.522 entradas.

El fine-tuning se realizó con el `Trainer` de Transformers 5.22.1 y PyTorch 2.14.1, con los siguientes hiperparámetros: learning rate 2e-5, batch size 16 (entrenamiento y evaluación), 3 épocas, scheduler lineal, semilla 42 y AdamW fused con betas (0,9; 0,999) y epsilon 1e-8. No hay información sobre el dataset de entrenamiento (composición, número de tokens, balance de clases), sobre si hubo aumento de datos o sobre técnicas de regularización. Tampoco se documenta ningún proceso de RLHF, DPO o ajuste por preferencias, algo esperable en un modelo de clasificación de este tamaño.

## Capacidades

- Clasificación de texto: salida de etiquetas de sentimiento (probablemente positivo/negativo, no confirmado por el autor) con probabilidades por clase.
- Análisis de sentimiento sobre textos cortos en inglés (el modelo base solo maneja inglés y no distingue mayúsculas).
- Inferencia rápida en CPU y GPU de gama baja gracias a sus 67 M de parámetros.
- Compatible con la librería `transformers` (`AutoModelForSequenceClassification`), con `text-embeddings-inference` y con endpoints compatibles según los tags del repo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades multilingües declaradas ni visión, audio o modo thinking.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo puede etiquetar reseñas cortas como positivas o negativas con un F1 de 0,84 en el conjunto de evaluación, adecuado para triaje automático de feedback de clientes.
- Moderación de comentarios en foros: filtrado previo de mensajes con tono negativo para revisión humana, usando la probabilidad de la clase negativa como señal de prioridad.
- Análisis de sentimiento en encuestas de satisfacción (NPS): procesamiento por lotes de respuestas abiertas cortas en inglés con un coste computacional mínimo.
- Clasificación de tickets de soporte: etiquetado automático de quejas frente a consultas neutras para enrutar al equipo adecuado.
- Monitorización de menciones en redes sociales: pipeline de ingesta que clasifica tuits o comentarios en inglés y agrega la polaridad por periodo.
- Baseline para experimentos de fine-tuning: sirve como referencia reproducible (hiperparámetros y semilla documentados) para comparar con otros ajustes sobre el mismo corpus.
- Filtrado de datasets: uso del clasificador para descartar ejemplos con sentimiento no deseado antes de entrenar un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (no hay comparación con otros modelos en la model card):

| Metrica | Valor |
|---|---|
| Loss | 0,4312 |
| Accuracy | 0,8567 |
| Precision | 0,8626 |
| Recall | 0,8188 |
| F1 | 0,8401 |

No se han publicado resultados de benchmarks estándar (GLUE, SST-2, etc.) en la información disponible. El `model-index` del repo declara una lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~270 MB de pesos; en fp16: ~135 MB; con cuantizacion int8: ~70 MB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- GPU recomendadas para throughput alto: T4, L4, A10G o A100 para procesamiento por lotes a gran escala; para uso individual, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (según tags), ONNX Runtime, TorchScript y despliegue en endpoints de Hugging Face Inference.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| obergy/finetuning-sentiment-model-3000-sample-3-epochs | 67 M | 512 | Apache 2.0 | Fine-tuning específico, sin dataset documentado, F1 0,84 en su eval |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 | Apache 2.0 | Clasificador de sentimiento de referencia en Hugging Face, entrenado sobre SST-2 |
| roberta-base | 125 M | 514 | MIT | Encoder más grande, habitualmente mejor en GLUE, mayor coste de inferencia |
| bert-base-uncased | 110 M | 512 | Apache 2.0 | Modelo original del que se destila DistilBERT, más lento y pesado |

La comparación cuantitativa con estos modelos no está disponible en la información proporcionada; los datos de los alternativos son de conocimiento general y no se han verificado en esta ficha.

## Limitaciones y advertencias

- El autor no documenta el dataset de entrenamiento, por lo que se desconoce el dominio, el balance de clases y los posibles sesgos heredados del corpus.
- Riesgo de alucinación bajo en tanto que clasificador, pero riesgo de clasificaciones erróneas en textos fuera de dominio o con sarcasmo, ironía o negaciones complejas.
- Solo inglés y sin distinción de mayúsculas (`uncased`); no apto para castellano ni otros idiomas sin reentrenamiento.
- Ventana de contexto de 512 tokens: los textos más largos se truncan y pueden perder la información relevante para la clasificación.
- El modelo base DistilBERT puede reproducir sesgos de género, raza o edad presentes en los corpus web con los que se entrenó originalmente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de calidad; conviene validar en un conjunto propio antes de producción.
- Modelo con 34 descargas y sin mantenimiento aparente; no hay issues, demos ni papers asociados.
- El tag `generated_from_trainer` indica que la model card es automática y no ha sido revisada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/obergy/finetuning-sentiment-model-3000-sample-3-epochs
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
