# Rachiifal/umberto-AMI-misoginia-2

## Resumen

umberto-AMI-misoginia-2 es un modelo de clasificacion de texto en castellano obtenido mediante fine-tuning de Musixmatch/umberto-commoncrawl-cased-v1, un encoder basado en la arquitectura RoBERTa/CamemBERT. Lo publica el usuario Rachiifal en Hugging Face y su nombre sugiere que esta especializado en la deteccion de misoginia, aunque la model card no documenta explicitamente la tarea ni el dataset de entrenamiento ("More information needed" en todas las secciones descriptivas).

El modelo cuenta con 110.623.490 parametros y se distribuye en formato safetensors dentro de un repositorio de 5,3 GB. Segun los resultados declarados por el autor, alcanza una exactitud de 0,9243 y un F1 de 0,9149 en el conjunto de evaluacion tras 3 epocas de entrenamiento, lo que lo hace util como clasificador binario o multiclase de contenido toxico en espanol.

Su relevancia practica reside en que ofrece un punto de partida rapido para tareas de moderacion de contenido en castellano con un coste computacional bajo (encoder de ~110M de parametros), aunque la ausencia de documentacion sobre el dataset, la licencia y las limitaciones exige precaucion antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia RoBERTa/CamemBERT, base_model Musixmatch/umberto-commoncrawl-cased-v1) |
| Parametros totales | 110.623.490 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base esta entrenado en castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Musixmatch/umberto-commoncrawl-cased-v1, un encoder de tipo RoBERTa con tokenizer CamemBERT, preentrenado sobre Common Crawl en castellano con casing sensible a mayusculas. Sobre esa base se ha realizado un fine-tuning de clasificacion de secuencias con la libreria Transformers (version 5.24.1), PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

Los hiperparametros declarados son: learning rate 2e-05, train_batch_size 16, eval_batch_size 32, semilla 42, optimizador AdamW fused con betas (0,9 / 0,999) y epsilon 1e-08, scheduler lineal con 74 pasos de warmup y 3 epocas. El autor no documenta el dataset de entrenamiento ni si hubo tecnicas adicionales como data augmentation o balanceo de clases. La evolucion por epoca registrada es: epoca 1 (step 248) con validation loss 0,2368, accuracy 0,91 y F1 0,8998; epoca 2 (step 496) con loss 0,2056, accuracy 0,9243 y F1 0,9149; epoca 3 (step 744) con training loss 0,3280, validation loss 0,2472, accuracy 0,9171 y F1 0,9088. El mejor checkpoint corresponde a la epoca 2.

## Capacidades

- Clasificacion de texto en castellano (pipeline text-classification de transformers).
- Deteccion de discurso toxico y, por el nombre del modelo, especificamente misoginia; no obstante, la model card no confirma la taxonomia de etiquetas.
- Compatible con text-embeddings-inference y endpoints compatibles (tags del Hub), lo que permite servir el modelo via API.
- Inferencia en CPU y GPU por su tamano reducido (~110M de parametros).
- No se documentan capacidades de generacion, razonamiento multi-paso, tool calling ni vision.

## Casos de uso

- Moderacion de comentarios en redes sociales y foros en castellano: el modelo se integraria como clasificador en un pipeline de premoderacion, marcando mensajes potencialmente misoginos para revision humana; encaja por su bajo coste y su exactitud declarada de 0,9243.
- Filtrado de resenas de productos o servicios con lenguaje ofensivo: clasificacion por lotes (eval_batch_size 32) sobre grandes volumenes de texto en castellano.
- Analisis de discurso en investigacion social: etiquetado masivo de corpus de noticias, tuits o transcripciones para estudios sobre odio y genero en espanol.
- Sistemas de alerta temprana en plataformas educativas o comunicaciones internas: deteccion de mensajes hostiles en foros moderados.
- Enriquecimiento de datasets de entrenamiento: preetiquetado automatico de corpora para reducir el coste del etiquetado manual antes de revision humana.
- Endpoint de inferencia REST: gracias al soporte de text-embeddings-inference y endpoints compatibles, se puede desplegar como servicio HTTP para consumo desde aplicaciones web o moviles.

## Benchmarks y rendimiento

Los resultados del model-index estan vacios; los unicos datos disponibles son los declarados por el autor en la model card durante la evaluacion:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Validation loss | 0,2368 | 0,2056 | 0,2472 |
| Accuracy | 0,91 | 0,9243 | 0,9171 |
| F1 | 0,8998 | 0,9149 | 0,9088 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K) ni referencia a modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,45 GB de pesos; en int8 o half: ~0,22 GB, mas overhead de activaciones. Es un modelo que cabe con holgura en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en CPU, o en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin limitacion de VRAM significativa.
- Cabe en GPU consumer y en entornos sin GPU (portatil o servidor CPU).
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference, servidores compatibles con endpoints; no se reporta soporte explicito de vLLM, llama.cpp ni Ollama por no haberse convertido a GGUF.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables. Se indica como referencia que el modelo base Musixmatch/umberto-commoncrawl-cased-v1 es el unico elemento de comparacion explicito; los datos de los modelos clasificadores de toxicidad en espanol no estan disponibles en esta ficha.

## Limitaciones y advertencias

- La model card esta incompleta (varias secciones dicen "More information needed"): no se especifica el dataset, las etiquetas ni el dominio de aplicacion, por lo que el rendimiento fuera del conjunto de evaluacion es incierto.
- No hay licencia declarada; **no debe utilizarse en produccion comercial** hasta aclarar la licencia con el autor o con el modelo base.
- No se documentan sesgos; al tratarse de un modelo de deteccion de misoginia en castellano es esperable riesgo de falsos positivos en usos informativos o citas.
- El modelo es un encoder de clasificacion, no un generador: no produce texto ni mantiene dialogos.
- No se indican los idiomas oficialmente; aunque el modelo base es en castellano, podria no generalizar a variantes regionales ni a otros idiomas.
- Riesgo de alucinacion: no aplica como generador, pero las etiquetas pueden ser incorrectas en casos límite.
- El autor solo reporta metricas en un conjunto de evaluacion propio; no hay evaluacion en datasets publicos externos.

## Enlaces

- Hugging Face: https://huggingface.co/Rachiifal/umberto-AMI-misoginia-2
- Modelo base: https://huggingface.co/Musixmatch/umberto-commoncrawl-cased-v1
