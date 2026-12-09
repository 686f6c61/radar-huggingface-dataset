# Tracykee/model_bert

## Resumen

model_bert es un clasificador de sentimiento binario (positivo/negativo) obtenido mediante fine-tuning de `distilbert-base-uncased`. Lo desarrollan Gumoshabe Sandra y Keeya Tracy en el contexto de un trabajo académico, y se publica en Hugging Face bajo el identificador Tracykee/model_bert. El modelo resuelve una tarea acotada y bien definida: asignar una etiqueta de polaridad a un texto en inglés, principalmente reseñas de películas.

Técnicamente es un transformer encoder de tipo DistilBERT con 66.955.010 parámetros (el recuento real del archivo safetensors), es decir, la arquitectura destilada de BERT con 6 capas y aproximadamente la mitad de parámetros que BERT-base. El entrenamiento se realizó sobre el dataset `stanfordnlp/imdb`, lo que explica su dominio de aplicación restringido a reseñas cinematográficas en inglés.

Su relevancia es limitada pero práctica: con un 90,9 % de accuracy y F1 en el conjunto de test, es un punto de partida razonable para tareas de análisis de sentimiento ligero, con un coste computacional bajo y un tamaño de repositorio de 0,3 GB. No es un modelo generativo ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (DistilBERT-base admite 512 tokens como maximo arquitectonico) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/ONNX en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder con 6 capas, atención multi-cabeza estándar y embeddings de posición aprendidos, obtenido originalmente por destilación de BERT-base. El modelo parte de los pesos de `distilbert-base-uncased` y se ajusta con una cabeza de clasificación de dos etiquetas (positivo/negativo) para la tarea de análisis de sentimiento.

El fine-tuning se realizó sobre el dataset `stanfordnlp/imdb`, compuesto por reseñas de películas en inglés con etiquetas de polaridad. La model card no especifica el número de tokens de entrenamiento, la composición exacta del split, la configuración de hiperparámetros (learning rate, épocas, batch size) ni si se aplicaron técnicas de regularización o calibración. Tampoco se indica si hubo entrenamiento adicional con RLHF/DPO, algo por otra parte esperable en un modelo de clasificación. No se documenta ninguna innovación técnica más allá del propio proceso de destilación heredado de la base.

## Capacidades

- Clasificación de texto binaria: asigna una etiqueta de sentimiento positivo o negativo a una entrada de texto en inglés.
- Análisis de sentimiento sobre reseñas de películas: es el dominio principal de entrenamiento.
- Inferencia ligera: al ser un encoder de 67 M de parámetros, la pasada hacia delante es rápida incluso en CPU.
- Manejo de entradas cortas y medias: frases, párrafos y reseñas de extensión moderada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificación.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: nula más allá del inglés, según la model card y el tag de idioma.

## Casos de uso

- Moderación de reseñas de productos o películas: el modelo puede etiquetar automáticamente comentarios de usuarios como positivos o negativos para priorizar la revisión humana de los negativos, aprovechando que fue entrenado exactamente sobre ese tipo de texto.
- Análisis de opiniones en plataformas de streaming: agregar la polaridad de las reseñas de un catálogo para construir métricas de satisfacción por título, con un coste de inferencia muy bajo.
- Enrutamiento de tickets de soporte: clasificar el tono de un mensaje entrante para derivarlo a un flujo de atención prioritaria cuando la polaridad es negativa.
- Filtrado de feedback en encuestas: procesar respuestas abiertas de encuestas de satisfacción en inglés y agruparlas por sentimiento antes de un análisis cualitativo más profundo.
- Prototipado rápido de pipelines de NLP: servir como baseline de clasificación de sentimiento en un entorno de desarrollo antes de invertir en modelos mayores, dado su tamaño reducido y su despliegue sencillo.
- Extracción de señal en datasets históricos: etiquetar grandes volúmenes de reseñas de cine ya existentes para enriquecer un corpus con polaridad, gracias a su bajo coste por inferencia en CPU o GPU modesta.
- Preprocesado en sistemas de recomendación: incorporar la polaridad de las reseñas como característica adicional en un motor de recomendación de contenido audiovisual.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test del dataset IMDB:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9090 |
| F1 | 0,9090 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (67 M de parámetros, aproximadamente 268 MB de pesos), y alrededor de 70 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere GPU dedicada. Funciona correctamente en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, e incluso en dispositivos de borde.
- Opciones de despliegue: transformers (PyTorch) con `pipeline("text-classification")`, ONNX Runtime tras conversión, o TorchScript. No se han publicado variantes GGUF ni integraciones con vLLM o TGI en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tracykee/model_bert | 66.955.010 | no disponible (512 max. arquitectonico) | Clasificacion de sentimiento binaria | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Clasificacion de sentimiento binaria | Apache 2.0 | Hugging Face |
| roberta-base (fine-tuned en SST-2/IMDB) | ~125 M | 512 tokens | Clasificacion de sentimiento binaria | MIT (base) | Hugging Face |
| bert-base-uncased (fine-tuned en IMDB) | ~110 M | 512 tokens | Clasificacion de sentimiento binaria | Apache 2.0 | Hugging Face |

La comparación con alternativas consolidadas es cualitativa: no se dispone de resultados de benchmarks de este modelo frente a los citados, más allá del 0,9090 de accuracy y F1 reportado por el autor. Los modelos de referencia tienen licencias permisivas explícitas, mientras que la de este modelo no está declarada.

## Limitaciones y advertencias

- Dominio restringido: entrenado únicamente con reseñas de películas en inglés; el rendimiento puede degradarse en otros géneros textuales (tuits, correos, documentación técnica).
- Idioma: solo inglés; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Dificultad con sarcasmo y lenguaje mixto: el propio autor reconoce que el modelo falla ante sarcasmo y textos complejos o con polaridad mezclada.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sesgos: no documentados; al entrenarse sobre reseñas de IMDB, puede heredar sesgos de ese corpus (estilos de escritura, vocabulario y temáticas propias del cine).
- Licencia no declarada: no se especifica la licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Madurez: repositorio con 15 descargas y 0 likes, creado y actualizado en noviembre de 2026; no hay historial de mantenimiento ni issues resueltos.
- Falta de documentación: no se detallan hiperparámetros, splits ni proceso de evaluación, lo que dificulta reproducir los resultados.
- Sin variantes cuantizadas ni formatos alternativos publicados en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tracykee/model_bert
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/stanfordnlp/imdb
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
