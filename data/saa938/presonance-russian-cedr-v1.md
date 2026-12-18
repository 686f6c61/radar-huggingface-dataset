# saa938/presonance-russian-cedr-v1

## Resumen

Presonance Russian emotion reader es un modelo de clasificación multietiqueta de emociones en ruso desarrollado por el usuario saa938. Se construye sobre el encoder ruso BERTA (sergeyzh/BERTA) y añade una cabeza clasificadora de cinco salidas entrenada sobre 6.074 ejemplos del split oficial de entrenamiento del dataset CEDR (Russian Emotion Classification). El paquete se distribuye como un modelo de Sentence Transformers que devuelve cinco probabilidades independientes en el orden de etiquetas de CEDR.

El modelo se presenta como un control de un solo modelo dentro de una comparación con un ensemble de dos lectores de igual peso. En el test oficial de CEDR (1.882 textos y diez muestras de referencia) alcanzó un 75,8395 % de exact-label accuracy; excluyendo los 16 textos de test que coinciden con textos normalizados de entrenamiento, la cifra baja a 75,7610 %. Es relevante como referencia reproducible de clasificación emocional multietiqueta en ruso sobre una base BERTA, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder BERTA de sergeyzh/BERTA) con cabeza clasificadora multietiqueta de 5 salidas |
| Parametros totales | 128.345.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT (BERTA) seguido de una cabeza de clasificación multietiqueta con cinco salidas independientes, correspondientes al orden de etiquetas de CEDR. Se distribuye mediante la librería sentence-transformers y el pipeline de inferencia devuelve cinco probabilidades por texto de entrada, que la evaluación nativa de CEDR convierte en el conjunto completo de emociones estimadas.

El entrenamiento de la cabeza clasificadora se realizó sobre 6.074 ejemplos del split oficial de entrenamiento de CEDR. El encoder base BERTA destila el modelo FRIDA, y la model card advierte de que su exposición subyacente a los textos exactos del test de CEDR no está verificada. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Clasificación multietiqueta de emociones en texto ruso con cinco probabilidades independientes por entrada.
- Generación de embeddings de texto ruso mediante el encoder BERTA subyacente (librería sentence-transformers).
- Evaluación compatible con el protocolo nativo de CEDR para estimar el conjunto completo de emociones.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al ruso según los metadatos del modelo.

## Casos de uso

- Moderación de contenido en foros y redes sociales en ruso: el modelo devuelve cinco probabilidades de emoción por mensaje, lo que permite filtrar o priorizar mensajes con alta carga emocional negativa antes de la revisión humana.
- Análisis de sentimiento y emociones en reseñas de producto: integrado en un pipeline de sentence-transformers, procesa lotes de reseñas en ruso y agrega las probabilidades por emoción para generar informes de satisfacción.
- Monitorización de atención al cliente: clasifica transcripciones o tickets en ruso para detectar frustración o enfado y enrutar conversaciones a agentes especializados.
- Investigación en psicolingüística y ciencias sociales: permite anotar corpus rusos con etiquetas emocionales multietiqueta de forma reproducible, usando el mismo protocolo de evaluación de CEDR.
- Detección temprana de crisis en canales de soporte: las probabilidades de emociones negativas pueden alimentar alertas para equipos de intervención en comunidades online en ruso.
- Benchmarking de modelos de emoción en ruso: sirve como línea base de un solo modelo (control) frente a ensembles o modelos más grandes, con métrica de exact-label accuracy documentada en el test oficial de CEDR.
- Clasificación por lotes en pipelines de datos: al ser un encoder BERT de 128 millones de parámetros con pesos safetensors, puede ejecutarse en CPU o GPU para anotar grandes volúmenes de texto ruso sin requisitos de generación autoregresiva.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| CEDR (test oficial, 1.882 textos, 10 muestras de referencia) | Exact-label accuracy | 75,8395 % |
| CEDR (test sin los 16 textos que coinciden con entrenamiento normalizado) | Exact-label accuracy | 75,7610 % |

La model card indica que el ensemble primario de dos lectores de igual peso obtuvo una puntuación inferior a este control de un solo modelo. La evaluación es una evaluación local de MTEB. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 128.345.088 parámetros en safetensors (repo de 0,5 GB), la inferencia en fp32 requiere aproximadamente 0,5 GB de pesos más activaciones, y en fp16 aproximadamente 0,25 GB.
- GPU recomendadas: no disponible; al tratarse de un encoder BERT de tamaño base, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, por el tamaño del modelo (128 millones de parámetros).
- Opciones de despliegue: sentence-transformers (librería nativa), y potencialmente ONNX o TorchScript si se exporta; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saa938/presonance-russian-cedr-v1 | 128.345.088 | no disponible | Clasificación multietiqueta de emociones en ruso | Apache 2.0 | Hugging Face |
| sergeyzh/BERTA (base) | no disponible | no disponible | Encoder de texto ruso | MIT | Hugging Face |
| FRIDA (modelo destilado por BERTA) | no disponible | no disponible | Modelo de texto ruso | no disponible | no disponible |
| Ensemble de dos lectores (referencia de la model card) | no disponible | no disponible | Clasificación de emociones en ruso | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto y rendimiento con alternativas de la misma categoría más allá de las citadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un clasificador multietiqueta y no un modelo generativo, el riesgo de alucinación textual no aplica; sin embargo, las probabilidades pueden ser poco calibradas en dominios distintos de CEDR.
- Limitaciones de contexto o idioma: el modelo está entrenado únicamente en ruso; la longitud máxima de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; el encoder base BERTA usa licencia MIT y el dataset CEDR Apache 2.0.
- Caveat importante: la model card advierte de que BERTA destila FRIDA y que su exposición subyacente a los textos exactos del test de CEDR no está verificada, por lo que la métrica de test podría estar parcialmente contaminada.
- El modelo se preparó para su publicación después de observar la comparación oficial con el ensemble, lo que introduce un posible sesgo de selección en la métrica reportada.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita su despliegue en entornos que requieran GGUF u otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/saa938/presonance-russian-cedr-v1
- Modelo base BERTA: https://huggingface.co/sergeyzh/BERTA/tree/914c8c8aed14042ed890fc2c662d5e9e66b2faa7
- Dataset CEDR: https://github.com/sag111/CEDR
- Dataset en Hugging Face: https://huggingface.co/datasets/mteb/CEDRClassification
