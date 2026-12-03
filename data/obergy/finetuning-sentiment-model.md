# obergy/finetuning-sentiment-model

## Resumen

`finetuning-sentiment-model` es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de `distilbert-base-uncased`, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario `obergy` en Hugging Face y su propósito declarado es la clasificación de sentimiento, aunque la model card no especifica el conjunto de datos empleado ni las etiquetas concretas del clasificador.

Con 66.955.010 parámetros y un tamaño de repositorio de 0,5 GB, se trata de un modelo compacto de la familia encoder-only, adecuado para tareas de inferencia de baja latencia y bajo coste computacional. La model card declara métricas de evaluación de 0,8989 de accuracy y 0,9000 de F1 sobre un conjunto de evaluación no identificado, con una pérdida de 0,2972.

Su relevancia es limitada en el panorama actual: es un artefacto de demostración generado automáticamente por el `Trainer` de Transformers, con documentación mínima y sin información sobre el dataset de entrenamiento. Resulta útil como ejemplo de pipeline de ajuste fino y como clasificador ligero desplegable en CPU, pero no como modelo de referencia para producción sin una validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización dinámica de PyTorch y ONNX) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una versión destilada de BERT-base que reduce el número de capas de 12 a 6 y elimina el entrenamiento de enmascaramiento de tokens (MLM) en la fase de destilación, conservando aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje con un 40 % menos de parámetros. La cabeza de clasificación se ha reentrenado para la tarea de sentimiento, dando lugar a los 66,9 millones de parámetros reportados.

El ajuste fino se realizó con el `Trainer` de Transformers durante 2 épocas, con learning rate de 2e-05, batch size de 16 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se especifica el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se documenta ninguna innovación técnica adicional más allá de la propia destilación del modelo base.

## Capacidades

- Clasificación de texto binaria o multiclase orientada a análisis de sentimiento (las etiquetas concretas no se detallan en la model card).
- Inferencia rápida en CPU y GPU de gama baja gracias a su tamaño reducido (67 M de parámetros).
- Extracción de representaciones contextuales del texto (embeddings) mediante la torre del encoder.
- Compatibilidad con `text-embeddings-inference` y con `endpoints_compatible`, lo que permite desplegarlo como endpoint de Hugging Face Inference Endpoints.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidades multilingües no garantizadas: el modelo base está entrenado fundamentalmente en inglés y la model card no declara idiomas soportados.

## Casos de uso

- Análisis de sentimiento en reseñas de productos: clasificación por lotes de opiniones de clientes en inglés con un throughput alto gracias al reducido coste por inferencia de un encoder de 67 M de parámetros.
- Moderación de comentarios en foros y redes: filtrado previo de mensajes con polaridad negativa antes de pasarlos a un revisor humano, aprovechando la baja latencia en CPU.
- Enrutamiento de tickets de soporte: etiquetado automático de la tonalidad de las incidencias para priorizar las negativas en un sistema de colas.
- Monitorización de reputación de marca: procesamiento periódico de menciones en redes sociales y prensa para generar series temporales de sentimiento.
- Clasificación de encuestas de satisfacción (NPS): asignación de polaridad a respuestas abiertas antes de agregarlas en informes.
- Prototipado y experimentación educativa: ejemplo reproducible de pipeline de fine-tuning con `Trainer` para aprender el flujo completo de ajuste de un modelo de clasificación.
- Preetiquetado en anotación humana: generación de etiquetas iniciales que los anotadores corrigen, reduciendo el coste de etiquetado manual.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card, sobre un conjunto de evaluación no identificado:

| Metrica | Valor |
|---|---|
| Loss | 0,2972 |
| Accuracy | 0,8989 |
| F1 | 0,9000 |

El `model-index` del repositorio está vacío (`results: []`), por lo que no se han publicado resultados de benchmarks estándar como MMLU, GLUE o SST-2 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (≈268 MB de pesos) y alrededor de 0,5 GB con overhead de activaciones para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en GPUs integradas y en CPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en Raspberry Pi para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Hugging Face Inference Endpoints, `text-embeddings-inference` (según los tags del repositorio), exportación a ONNX Runtime y cuantización dinámica de PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en CPU moderna se espera un throughput de cientos a miles de secuencias por segundo por núcleo para secuencias cortas, aunque no se aporta medición oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| obergy/finetuning-sentiment-model | 66,9 M | 512 tokens (estándar DistilBERT) | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ≈67 M | 512 tokens | apache-2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ≈125 M | 512 tokens | apache-2.0 | Hugging Face |
| bert-base-uncased (fine-tune propio) | ≈110 M | 512 tokens | apache-2.0 | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible: el autor no publica resultados en benchmarks estándar como SST-2, y las métricas declaradas (accuracy 0,8989, F1 0,9000) corresponden a un conjunto de evaluación no identificado, por lo que no son directamente comparables con las de los modelos citados.

## Limitaciones y advertencias

- La model card no identifica el dataset de entrenamiento ni las etiquetas del clasificador, lo que impide conocer el dominio y la distribución sobre la que el modelo es fiable.
- Las métricas declaradas proceden de un conjunto de evaluación no descrito; no deben interpretarse como rendimiento garantizado en producción.
- El modelo base `distilbert-base-uncased` está entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está garantizado y no se declara soporte multilingüe.
- Riesgo de sesgos heredados del corpus de preentrenamiento y del dataset de ajuste fino, que no se documenta ni se audita.
- Riesgo de alucinación bajo en la tarea de clasificación (salida acotada a etiquetas), pero posible sobreconfianza en entradas fuera de distribución.
- Ventana de contexto de 512 tokens: los textos más largos deben truncarse, con la consiguiente pérdida de información.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- El repositorio se generó automáticamente con `Trainer`; la documentación está incompleta y el modelo no ha pasado por una revisión de calidad independiente.
- El `model-index` está vacío, por lo que no hay resultados reproducibles publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obergy/finetuning-sentiment-model
- Modelo base DistilBERT: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
