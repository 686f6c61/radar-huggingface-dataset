# RemEmber333/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, la versión destilada de BERT desarrollada por Hugging Face. Lo publica el usuario RemEmber333 en Hugging Face y está pensado, por su nombre, para clasificar reseñas de la web Rotten Tomatoes, aunque la model card no documenta el conjunto de datos de entrenamiento ni las etiquetas del clasificador. El modelo tiene 66.955.010 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

Se trata de un modelo pequeño y ligero (repo de 1,3 GB, aunque los pesos reales en safetensors ocupan aproximadamente 268 MB en fp32), adecuado para tareas de inferencia de baja latencia en CPU o GPU modestas. Su relevancia es limitada: es un experimento de fine-tuning sin documentación de evaluación, sin resultados de benchmarks y con solo 47 descargas, por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

La información disponible es escasa: la model card es la plantilla autogenerada por el Trainer de Hugging Face y no incluye descripción, datos de entrenamiento, métricas ni usos previstos. Cualquier evaluación de su calidad requiere probarlo directamente sobre el dataset objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar a int8/fp16 con herramientas de transformers) |
| Idiomas soportados | no disponible (el modelo base es principalmente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base (12 capas, 110 millones de parámetros). DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje con un 40 % menos de parámetros y un 60 % más de velocidad de inferencia. El tokenizador es WordPiece con vocabulario uncased (minúsculas, sin distinción de mayúsculas).

El entrenamiento se realizó con el Trainer de Hugging Face usando los siguientes hiperparámetros: learning rate de 2e-05, batch size de 8 (entrenamiento y evaluación), 2 épocas, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y semilla 42. No se especifica el dataset, el número de tokens de entrenamiento, la composición de los datos ni si hubo técnicas de ajuste adicionales como RLHF o DPO (no aplicables en un clasificador de este tipo). Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3.

No se documenta ninguna innovación técnica destacable más allá de la propia destilación del modelo base.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification; el número y las etiquetas de las clases no están documentados.
- Procesamiento de secuencias de hasta 512 tokens (límite del modelo base).
- Inferencia rápida en CPU gracias a su tamaño reducido (6 capas, 66 M de parámetros).
- Compatible con Text Embeddings Inference (tag text-embeddings-inference) y con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no documentadas; el modelo base está entrenado principalmente en inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas de cine: el modelo parece entrenado para reseñas de Rotten Tomatoes, por lo que puede usarse para etiquetar críticas como positivas o negativas, aunque las etiquetas exactas deben verificarse empíricamente.
- Filtrado de opiniones en pipelines de moderación: al ser un clasificador ligero, puede procesar grandes volúmenes de reseñas en CPU para separar contenido positivo de negativo antes de un análisis más profundo.
- Análisis de opinión a escala en investigación académica: útil para experimentos que requieran clasificar corpus de críticas cinematográficas con un modelo pequeño y rápido, siempre que se valide su precisión en el dominio objetivo.
- Prototipado rápido de clasificadores: sirve como línea base para comparar con clasificadores más grandes o con modelos específicos de sentimiento antes de invertir en fine-tuning propio.
- Enriquecimiento de datasets: etiquetado automático de reseñas para construir conjuntos de datos de entrenamiento de mayor tamaño, con revisión humana posterior.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecutarlo en contenedores pequeños o dispositivos edge con CPU, integrándolo en servicios de clasificación de bajo coste.
- Detección de polaridad en comentarios de usuarios de plataformas de contenido: como paso previo a sistemas de recomendación o de alerta de reputación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (268 MB de pesos) y menos de 0,2 GB en int8; el pico de memoria depende del batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problema en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque para este tamaño la GPU no es imprescindible.
- Cabe en cualquier GPU de consumo actual e incluso en CPU: la inferencia en CPU es viable para lotes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime y cuantización con herramientas estándar. No hay pesos GGUF publicados, por lo que llama.cpp/Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-rotten-tomatoes | 66,9 M | 512 tokens | Clasificación de texto (dominio no documentado) | Apache 2.0 | Hugging Face, 47 descargas |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Análisis de sentimiento (SST-2) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | Modelo base, requiere fine-tuning | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base, requiere fine-tuning | MIT | Hugging Face |

La comparación directa con alternativas es difícil porque no hay métricas publicadas para este modelo. Frente al distilbert fine-tuned en SST-2, que es el estándar de facto para clasificación de sentimiento en inglés, este modelo carece de evaluación documentada. Frente a bert-base y roberta-base, ofrece menor tamaño y mayor velocidad a costa de capacidad, y su fine-tuning específico solo es útil si el dominio coincide con el dataset no documentado de entrenamiento.

## Limitaciones y advertencias

- Model card autogenerada y sin completar: no hay descripción, datos de entrenamiento, etiquetas ni evaluación; el uso en producción requiere validación propia.
- Riesgo alto de alucinación de etiquetas o de comportamiento inesperado fuera del dominio de entrenamiento, que se desconoce.
- Sesgos desconocidos: al derivar de distilbert-base-uncased, hereda los sesgos del corpus original (principalmente inglés y de fuentes web), no documentados para este fine-tuning.
- Limitación de contexto a 512 tokens, insuficiente para documentos largos.
- Idiomas: el modelo base está entrenado principalmente en inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin métricas ni validación: no se puede afirmar que supere a un clasificador trivial o a un modelo de sentimiento estándar.
- Solo 47 descargas y ningún "like": ecosistema mínimo, sin comunidad que reporte problemas o mejoras.
- No apto para tareas generativas, de razonamiento, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RemEmber333/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentación de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
