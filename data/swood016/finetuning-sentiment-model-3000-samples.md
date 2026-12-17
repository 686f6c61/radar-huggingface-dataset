# swood016/finetuning-sentiment-model-3000-samples

## Resumen

`finetuning-sentiment-model-3000-samples` es un modelo de clasificacion de texto en ingles obtenido mediante ajuste fino (fine-tuning) de `distilbert-base-uncased`, un transformer encoder destilado de BERT. Lo publica el usuario `swood016` en Hugging Face y esta pensado para analisis de sentimiento binario o de polaridad sobre resenas y textos cortos, aunque la model card no especifica el dataset ni las clases exactas.

Se trata de un modelo pequeno (66.955.010 parametros segun los metadatos del Hub) con licencia Apache 2.0, lo que permite uso comercial sin restricciones relevantes. Su interes practico es limitado pero claro: sirve como ejemplo reproducible de un pipeline de ajuste fino con `Trainer` sobre unas 3000 muestras, con una exactitud reportada de 0,8633 y un F1 de 0,8647 en el conjunto de evaluacion.

No es un modelo de proposito general ni compite con LLM generativos: es un clasificador ligero, rapido y facil de desplegar en CPU o GPU modestas, adecuado para tareas de triaje de sentimiento a gran volumen donde no se necesita generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch y ONNX) |
| Idiomas soportados | No disponible (el modelo base es `distilbert-base-uncased`, entrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder de 6 capas y 12 cabezas de atencion obtenido por destilacion de BERT-base, con un vocabulario de tipo WordPiece sin distincion de mayusculas. Sobre esa base se anade una cabeza de clasificacion de secuencia y se ajusta con el `Trainer` de Hugging Face para una tarea de `text-classification` (sentimiento).

Los hiperparametros documentados en la model card son: learning rate de 2e-05, batch de entrenamiento y evaluacion de 16, 2 epocas, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. El entrenamiento se realizo con Transformers 5.27.0, PyTorch 2.15.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de regularizacion adicionales; la model card indica explicitamente "More information needed" en varias secciones.

## Capacidades

- Clasificacion de texto en una o varias etiquetas de sentimiento (el numero exacto de clases no esta documentado).
- Analisis de polaridad sobre frases y resenas cortas en ingles.
- Inferencia rapida en CPU y GPU gracias al tamano reducido del encoder.
- Compatible con la libreria `transformers` (pipeline `text-classification`) y con `text-embeddings-inference` segun los tags del Hub.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes ni vision.
- No se documenta soporte multilingue; el modelo base es en ingles.

## Casos de uso

- Triaje de resenas de producto: clasificar automaticamente miles de resenas como positivas o negativas para priorizar las negativas en atencion al cliente, aprovechando la baja latencia del encoder.
- Monitorizacion de redes sociales: procesar menciones y comentarios en tiempo real para detectar sentimiento negativo y activar alertas de reputacion.
- Analisis de encuestas abiertas: etiquetar respuestas de texto libre en encuestas NPS o de satisfaccion para agregar resultados por segmento.
- Filtrado previo en pipelines de moderacion: usar el clasificador como primera etapa para descartar contenido claramente negativo antes de pasar a un modelo mas costoso.
- Clasificacion de tickets de soporte: asignar prioridad segun el tono del mensaje del usuario en un sistema de helpdesk.
- Base para experimentos de fine-tuning: servir como punto de partida reproducible para investigadores que quieran replicar el pipeline con su propio dataset de sentimiento.
- Clasificacion por lotes en entornos sin GPU: al ser un modelo de ~67M de parametros, puede ejecutarse en CPU para procesar grandes volumenes sin infraestructura especializada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion no especificado):

| Metrica | Valor |
|---|---|
| Loss | 0,3647 |
| Accuracy | 0,8633 |
| F1 | 0,8647 |

El `model-index` del Hub no incluye resultados adicionales. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (67M parametros x 4 bytes), mas activaciones; en fp16 alrededor de 135 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU recomendadas para produccion de alto throughput: T4, L4 o A10G; para entrenamiento o fine-tuning, A100 o H100 si se procesan lotes grandes.
- Opciones de despliegue: `transformers` pipeline, `text-embeddings-inference` (segun tags del Hub), exportacion a ONNX Runtime, TorchScript y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `finetuning-sentiment-model-3000-samples` | 66,9M | No disponible (base: 512) | Apache 2.0 | Fine-tuning de DistilBERT con 3000 muestras; accuracy 0,8633 |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9M | 512 | Apache 2.0 | Clasificador de sentimiento de referencia en el Hub, entrenado en SST-2 |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125M | 512 | No disponible en esta ficha | Clasificador de sentimiento en tweets, basado en RoBERTa |
| `bert-base-uncased` (sin ajustar) | 110M | 512 | Apache 2.0 | Modelo base generico; requiere fine-tuning para sentimiento |

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"); no se documenta el dataset de entrenamiento ni las clases.
- El modelo base es en ingles (`uncased`), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o de dominio distinto al de entrenamiento.
- Sesgos heredados de `distilbert-base-uncased` y del dataset de ajuste, que no se describe.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantias de calidad ni soporte por parte del autor.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que sugiere que no ha sido validado por la comunidad.
- El tamano del repositorio (4,3 GB) es desproporcionado para un modelo de 67M de parametros, lo que puede indicar artefactos de entrenamiento incluidos; conviene revisar antes de descargarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swood016/finetuning-sentiment-model-3000-samples
- Modelo base: https://huggingface.co/distilbert-base-uncased
