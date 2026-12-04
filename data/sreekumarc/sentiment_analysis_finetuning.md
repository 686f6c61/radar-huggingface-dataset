# SreekumarC/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario SreekumarC en Hugging Face y está pensado para tareas de análisis de sentimiento, es decir, asignar una etiqueta de polaridad (positiva, negativa o similar) a un fragmento de texto. El modelo se ha generado con la librería Transformers y la clase Trainer, tal como indica la etiqueta generated_from_trainer de su model card.

Se trata de un modelo encoder-only de tipo transformer con 66.955.010 parámetros (aproximadamente 67 millones), lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y GPU de consumo. La model card no documenta el conjunto de datos de entrenamiento ni la taxonomía exacta de etiquetas, por lo que la información disponible es limitada y debe tratarse con cautela antes de usarlo en producción.

Su relevancia es práctica: ofrece un punto de partida barato y rápido para clasificación de sentimiento con licencia Apache 2.0, compatible con text-embeddings-inference y endpoints de Hugging Face. No obstante, al no haber documentación sobre el dataset ni validación externa, conviene evaluarlo sobre datos propios antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens de entrada, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés, pero la model card no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder-only de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base. Sobre esa base se ha aplicado un fine-tuning para clasificación de texto con una cabeza de clasificación, dando lugar a los 66.955.010 parámetros finales.

Los hiperparámetros documentados son: learning rate de 2e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW (variante fused de PyTorch) con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación adicionales. El entorno de entrenamiento declarado es Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto para análisis de sentimiento: asigna una etiqueta de polaridad a un texto de entrada.
- Inferencia rápida y ligera gracias a su tamaño de 67 millones de parámetros.
- Compatible con la pipeline text-classification de Transformers.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta tool calling ni function calling: es un modelo encoder-only de clasificación, no generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no documentadas; el modelo base es uncased en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de reseñas de producto: clasificar opiniones de clientes en positivas o negativas para alimentar paneles de satisfacción; el modelo es lo bastante pequeño para procesar lotes grandes en CPU.
- Monitorización de redes sociales: etiquetar menciones de marca en tiempo casi real con un coste de inferencia mínimo.
- Enrutamiento de tickets de soporte: usar la polaridad detectada para priorizar quejas negativas en un sistema de atención al cliente.
- Análisis de encuestas abiertas (NPS): clasificar respuestas de texto libre y agregar resultados por segmento.
- Filtrado de comentarios en comunidades online: detectar automáticamente contenido con sentimiento negativo para revisión humana.
- Preetiquetado para anotación humana: generar etiquetas iniciales en un pipeline de etiquetado activo, reduciendo el esfuerzo manual antes de la revisión.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card sobre el conjunto de evaluación (dataset no especificado):

| Metrica | Valor |
|---|---|
| Loss | 0,3396 |
| Accuracy | 0,87 |
| F1 | 0,8746 |

El model-index oficial no contiene resultados adicionales. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SST-2, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (67 millones de parámetros en fp32 ocupan unos 268 MB); en fp16, aproximadamente 134 MB.
- GPU recomendadas: cualquier GPU moderna sirve; una T4, L4 o RTX 3060 es más que suficiente. No requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 2060, RTX 3050 y superiores) y también funciona en CPU.
- Opciones de despliegue: pipeline de Transformers, text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y TorchScript. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; por su tamaño, se espera un throughput alto en lote, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sentiment_analysis_finetuning | 66,9 M | no disponible | Apache 2.0 | Fine-tuning de DistilBERT sin dataset documentado |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Apache 2.0 | Fine-tuning oficial sobre SST-2, ampliamente validado |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | 512 tokens | MIT | Entrenado sobre datos de Twitter, multilingüe parcial |
| bert-base-uncased (fine-tuning propio) | 109,5 M | 512 tokens | Apache 2.0 | Mayor tamaño y coste, potencialmente más preciso |

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni la taxonomía de etiquetas, lo que impide conocer el dominio y el equilibrio de clases.
- Accuracy y F1 de 0,87 y 0,8746 se han medido sobre un conjunto de evaluación no especificado; no son comparables con benchmarks estándar.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- Idiomas soportados no declarados; el modelo base es uncased en inglés, por lo que el rendimiento en castellano es incierto.
- Longitud máxima de entrada no confirmada en la model card; el modelo base admite 512 tokens.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el dataset de entrenamiento traslada al usuario la responsabilidad de verificar el origen de los datos.
- Solo 2 épocas de entrenamiento y sin información sobre validación cruzada; puede estar infraentrenado o sobreajustado.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SreekumarC/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
