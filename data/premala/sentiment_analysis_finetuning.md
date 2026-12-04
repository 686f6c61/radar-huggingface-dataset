# Premala/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificacion de texto obtenido mediante ajuste fino supervisado de distilbert-base-uncased, la variante destilada de BERT desarrollada originalmente por Hugging Face. Lo publica el usuario Premala en Hugging Face y su proposito declarado es el analisis de sentimiento, aunque la model card no documenta el conjunto de datos utilizado ni las etiquetas concretas del clasificador.

Arquitectura y tamano: se trata de un transformer encoder de tipo DistilBERT con 66.955.010 parametros totales (seis capas, atencion multi-cabeza, tokenizador WordPiece sin distincion de mayusculas). El modelo se distribuye en formato safetensors dentro de un repositorio de 1,1 GB y es compatible con la libreria transformers, ademas de estar etiquetado para text-embeddings-inference y endpoints_compatible.

Relevancia: es un ejemplo tipico de ajuste fino ligero (dos epocas, learning rate 2e-05, batch de 16) sobre una base destilada, pensado para tareas de clasificacion binaria o multiclase de sentimiento con bajo coste de inferencia. Al no existir documentacion sobre el dataset ni sobre las etiquetas, su uso en produccion exige una validacion previa contra datos propios. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base DistilBERT admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion dinamica via PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | no disponible (la base distilbert-base-uncased esta entrenada principalmente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas y 66 millones de parametros obtenido por destilacion de BERT-base, con un tokenizador WordPiece en minusculas y un vocabulario de aproximadamente 30.000 tokens. Sobre esa base se anade una cabeza de clasificacion (text-classification) y se ajusta de forma supervisada.

Los hiperparametros declarados en la model card son: learning rate 2e-05, train_batch_size 16, eval_batch_size 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 epocas de entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Las versiones de framework indicadas son Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de sentimiento a una secuencia de entrada; el numero y nombre de etiquetas no esta documentado.
- Generacion de embeddings de frase: al ser un encoder BERT, puede usarse para representaciones contextuales, aunque no esta optimizado para ello.
- Razonamiento y generacion de texto libre: no soportado (modelo discriminativo, no generativo).
- Codigo y matematicas: no soportado como tarea especifica.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no documentadas; la base esta orientada al ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Analisis de resenas de producto: clasificar resenas de comercio electronico en positivas o negativas para alimentar dashboards de satisfaccion; el modelo es ligero y permite procesar lotes grandes en CPU.
- Monitorizacion de redes sociales: etiquetar menciones de marca en tiempo real con baja latencia gracias a sus 66 millones de parametros y seis capas.
- Triaje de tickets de soporte: preclasificar el tono de los mensajes entrantes para priorizar casos negativos antes de la revision humana.
- Enrutamiento de encuestas NPS: procesar respuestas abiertas de clientes y agruparlas por polaridad para analisis agregado.
- Filtrado de comentarios en comunidades: detectar automaticamente comentarios hostiles o negativos en foros y moderar antes de su publicacion.
- Pipeline de enriquecimiento de datos: generar etiquetas de sentimiento sobre corpus no anotados para entrenar modelos posteriores o construir datasets de evaluacion.

## Benchmarks y rendimiento

Los unicos resultados declarados por el autor en la model card son los del conjunto de evaluacion interno, sin especificar el dataset:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,3612 |
| Accuracy | 0,8667 |
| F1 | 0,8726 |

El model-index oficial no incluye resultados adicionales (lista vacia). No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SST-2, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (66,9 M de parametros x 4 bytes); en fp16 unos 135 MB; con cuantizacion dinamica int8, alrededor de 70 MB.
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en una T4, RTX 3060, RTX 4090, A100 o H100, aunque su tamano hace que la GPU no sea imprescindible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (etiqueta text-embeddings-inference), endpoints compatibles de Hugging Face, ONNX Runtime y TorchScript. No se documenta soporte especifico de vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Premala/Sentiment_analysis_finetuning | 66,9 M | no disponible (base 512) | apache-2.0 | Accuracy 0,8667 en evaluacion interna no documentada |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | apache-2.0 | Ajuste fino sobre SST-2, benchmark publico y ampliamente validado |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 tokens | MIT | Basado en RoBERTa, entrenado sobre datos de Twitter, tres clases |
| TextBlob / VADER (baseline lexico) | no aplica | no aplica | MIT / libre | Sin entrenamiento neuronal, menor precision en dominios especificos |

La comparativa se limita a alternativas de la misma categoria (clasificacion de sentimiento en ingles); este modelo carece de benchmark publico, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el dominio, el idioma y el numero de clases, lo que impide garantizar su comportamiento fuera del conjunto original.
- Sesgos desconocidos: al no documentarse los datos, no se pueden identificar sesgos de genero, raza o dominio.
- Riesgo de alucinacion: bajo en sentido estricto (modelo discriminativo), pero puede producir clasificaciones erroneas con alta confianza en textos fuera de distribucion.
- Limitacion de contexto: la base DistilBERT admite como maximo 512 tokens; textos mas largos requieren truncamiento o segmentacion.
- Limitacion de idioma: la base esta orientada al ingles y no hay evidencia de rendimiento en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat de produccion: los resultados de evaluacion (accuracy 0,8667, F1 0,8726) proceden de un conjunto no especificado; es imprescindible validar el modelo contra datos propios antes de desplegarlo.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Premala/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
