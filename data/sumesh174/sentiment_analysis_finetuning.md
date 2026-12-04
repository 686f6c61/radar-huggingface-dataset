# Sumesh174/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) supervisado de distilbert-base-uncased, la versión destilada de BERT desarrollada originalmente por Hugging Face. Lo publica el usuario Sumesh174 en Hugging Face y su propósito declarado es el análisis de sentimiento, aunque la model card no especifica el conjunto de datos de entrenamiento ni las etiquetas exactas del clasificador. El modelo tiene 66.955.010 parámetros y un tamaño de repositorio de 0,6 GB en formato safetensors.

Se trata de un encoder transformer de tipo DistilBERT con 6 capas, resultado de la destilación de BERT-base, por lo que su coste de inferencia es aproximadamente la mitad que el de un BERT-base estándar manteniendo una calidad razonable en tareas de clasificación. El autor reporta en la model card una accuracy de 0,8667 y un F1 de 0,8684 sobre el conjunto de evaluación, con una pérdida de 0,3215, si bien no se detalla la composición de dicho conjunto.

Su relevancia es limitada en el panorama actual: se trata de un experimento de ajuste fino sin documentación sobre datos, etiquetas ni procedencia del corpus, con cero descargas y cero likes en el momento de la consulta. Resulta útil únicamente como referencia de un pipeline de fine-tuning de clasificación con la librería Transformers, no como modelo listo para producción sin una evaluación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización dinámica a int8 vía PyTorch) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el corpus de ajuste no se especifica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT: un transformer encoder de 6 capas con 768 dimensiones ocultas y 12 cabezas de atención, obtenido por destilación de BERT-base y con un total de 66,9 millones de parámetros. Sobre esta base se ha añadido una cabeza de clasificación de secuencias (sequence classification) cuyo número de etiquetas no se documenta en la model card. El vocabulario es el de BERT uncased (WordPiece, 30.522 tokens) y la longitud máxima de entrada es de 512 tokens.

El ajuste fino se realizó con los hiperparámetros declarados por el autor: learning rate de 2e-05, batch size de 16 en entrenamiento y evaluación, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 2 épocas y semilla 42. El autor no especifica el dataset utilizado ("unknown dataset" en la model card), ni el número de ejemplos, ni la composición de clases, ni si hubo validación cruzada. Las versiones de framework declaradas son Transformers 5.23.0, PyTorch 2.14.1+cpu, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta ningún proceso de RLHF, DPO ni innovación técnica adicional.

## Capacidades

- Clasificación de texto: asigna una etiqueta de sentimiento (presumiblemente positivo/negativo, aunque no se confirma) a una secuencia de entrada de hasta 512 tokens.
- Análisis de sentimiento a nivel de documento o de fragmento, según el formato de los datos de entrenamiento (no documentado).
- Inferencia rápida en CPU: al ser un modelo de 67 millones de parámetros, puede ejecutarse sin GPU con latencias bajas.
- Integración con la pipeline `text-classification` de Transformers y con Text Embeddings Inference (el tag `text-embeddings-inference` está presente en el repositorio).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión, audio ni generación de texto libre.
- Capacidades multilingües: no confirmadas; el modelo base es exclusivamente inglés (uncased).

## Casos de uso

- Clasificación por lotes de reseñas de productos en inglés: el modelo puede procesar grandes volúmenes de textos cortos en CPU gracias a sus 67 millones de parámetros, etiquetando cada reseña con un sentimiento binario o multiclase según la cabeza entrenada, siempre que el dominio coincida con el corpus de ajuste (desconocido).
- Filtrado previo en pipelines de moderación de contenido: usar el clasificador como primera etapa para descartar o marcar textos con sentimiento negativo antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Análisis de sentimiento en redes sociales o encuestas: clasificación de comentarios cortos en inglés, con la advertencia de que el modelo no se ha evaluado en dominios distintos al de entrenamiento.
- Prototipado rápido de un servicio de clasificación: al ser un modelo pequeño y con licencia Apache 2.0, sirve para validar una arquitectura de API de clasificación antes de invertir en un modelo mayor o en un ajuste fino propio con datos etiquetados.
- Benchmark de referencia para comparar pipelines de fine-tuning: útil como ejemplo reproducible de un entrenamiento con Trainer (2 épocas, lr 2e-05, batch 16) para quienes quieran replicar el flujo con sus propios datos.
- Extracción de señal de sentimiento en un sistema de monitorización de marca: integrado como componente de un pipeline mayor que agregue las predicciones por fuente y fecha, con la salvedad de que requiere validación previa en el dominio objetivo.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card, sobre un conjunto de evaluación no descrito:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,3215 |
| Accuracy | 0,8667 |
| F1 | 0,8684 |

El model-index del repositorio no contiene resultados adicionales (`results: []`). No se han publicado resultados de benchmarks estándar (GLUE, SST-2, IMDb, etc.) en la información disponible, por lo que no es posible comparar el rendimiento con otros modelos de forma rigurosa.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en int8 (cuantización dinámica de PyTorch): en torno a 70-100 MB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en GTX 1650, RTX 3060, T4, A10G, L4, A100 y H100. No requiere GPU de gama alta.
- Cabe holgadamente en GPU de consumo e incluso en CPU: el autor entrenó y evaluó con PyTorch 2.14.1+cpu, lo que confirma viabilidad en CPU.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (tag presente), TorchServe, FastAPI con PyTorch, ONNX Runtime tras exportación, y cuantización dinámica con `torch.quantization`.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, en CPU se esperan decenas de milisegundos por secuencia corta y en GPU por debajo de 10 ms por lote pequeño, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumesh174/Sentiment_analysis_finetuning | 66,9 M | 512 tokens (estándar DistilBERT) | Accuracy 0,8667 y F1 0,8684 en evaluación propia no descrita | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Métricas publicadas en SST-2 (no comparables directamente aquí) | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 tokens | Métricas publicadas en tweets (no comparables directamente aquí) | MIT | Hugging Face |
| ProsusAI/finbert | 110 M | 512 tokens | Métricas publicadas en datos financieros (no comparables directamente aquí) | Apache 2.0 | Hugging Face |

La comparación es orientativa: los tres alternativos son clasificadores de sentimiento ampliamente utilizados y con documentación de datos de entrenamiento, mientras que este modelo no detalla su corpus. No se dispone de una evaluación común que permita afirmar superioridad o inferioridad.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "unknown dataset", por lo que se desconoce el dominio, el idioma, el número de clases y la distribución de etiquetas. No se puede garantizar su comportamiento fuera del dominio de ajuste.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas sistemáticas si el texto de entrada difiere del estilo del corpus de entrenamiento.
- Sesgos desconocidos: al no documentarse los datos, no es posible evaluar sesgos de género, raza, edad o dominio. El modelo base uncased en inglés puede arrastrar sesgos de BERT.
- Limitación de idioma: el modelo base es exclusivamente inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Límite de contexto de 512 tokens: los textos más largos deben truncarse o segmentarse, lo que puede perder información relevante.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el usuario asume toda la responsabilidad sobre el rendimiento y la legalidad del uso.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Para producción se recomienda reentrenar o al menos evaluar con un conjunto de validación propio y representativo del dominio objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sumesh174/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
