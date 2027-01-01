# TextMiningStories/RobeCzech-Sentiment

## Resumen

RobeCzech-Sentiment es un modelo de clasificacion de sentimiento en checo con tres clases (negativo, neutro, positivo), obtenido mediante fine-tuning del encoder `ufal/robeczech-base` sobre un corpus de 9.753 publicaciones de Facebook anotadas manualmente. Lo publica la organizacion TextMiningStories el 28 de diciembre de 2026 y esta pensado para analisis de textos cortos de redes sociales en checo.

El modelo parte de una arquitectura RoBERTa de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con un total de 125.978.115 parametros (126,0 M segun la model card) y una longitud maxima de secuencia de 512 tokens, aunque las publicaciones observadas rara vez superan los 60 tokens. Sobre el encoder se anade una cabeza de clasificacion compuesta por una capa lineal 768->768 con tanh, dropout de 0,1 y una capa lineal final 768->3.

Su relevancia es acotada pero practica: cubre una tarea de analisis de sentimiento en un idioma con pocos recursos y lo hace con metricas transparentes sobre un conjunto de test reservado (accuracy 0,8043 y macro F1 0,7945). Es un modelo pequeno, desplegable en CPU, compatible con `text-embeddings-inference` y con endpoints del Hub, lo que facilita su integracion en pipelines de mineria de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer), 12 capas, hidden 768, 12 cabezas x 64, FFN 3072 GELU, vocabulario 51.997; cabeza lineal 768->768 + tanh + dropout 0,1 + lineal 768->3 |
| Parametros totales | 125.978.115 (126,0 M segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a 512; textos observados de 60 tokens o menos) |
| Tipos de cuantizacion | No disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | Checo (cs) |
| Licencia | Pesos: Apache 2.0. Modelo base: CC BY-NC-SA 3.0 (solo uso no comercial). Datos de entrenamiento: CC BY-SA 3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder RoBERTa estandar de 12 capas con 768 dimensiones ocultas, 12 cabezas de atencion de 64 dimensiones, feed-forward de 3072 con activacion GELU y un vocabulario BPE de 51.997 tokens. El tokenizador es el BPE de RobeCzech y el truncado se realiza a 512 tokens. La cabeza de clasificacion anade una transformacion 768->768 con tanh, dropout de 0,1 y una proyeccion final 768->3.

El fine-tuning se realizo sobre el corpus Facebook Data for Sentiment Analysis (10.000 publicaciones en checo anotadas manualmente por Habernal, Ptacek y Steinberger en 2013). Tras eliminar publicaciones bipolares, ambiguas y duplicados quedaron 9.753 ejemplos, divididos 80/10/10: entrenamiento con 7.802 (1.606 negativas, 4.125 neutras, 2.071 positivas), validacion con 975 y test con 976. La perdida es entropia cruzada ponderada por clase con pesos 1,62 / 0,63 / 1,26 para negativo / neutro / positivo, con AdamW, learning rate 2e-5, weight decay 0,01 y batch size 16 durante un maximo de 8 epocas. La seleccion de checkpoint se hizo por macro F1 de validacion, con parada temprana tras 3 epocas consecutivas de descenso. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en checo.
- Analisis de textos cortos de redes sociales, en particular publicaciones y comentarios de estilo Facebook.
- Devuelve probabilidades por clase mediante `pipeline("text-classification", top_k=None)`.
- Uso directo con `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatible con `text-embeddings-inference` y con los endpoints del Hub.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un clasificador de secuencia.

## Casos de uso

- Monitorizacion de marca en redes sociales: clasificar menciones y comentarios en checo para alimentar un cuadro de mando de sentimiento con etiquetas negativas, neutras y positivas. El formato de entrada corto (60 tokens o menos) encaja con publicaciones tipicas de Facebook.
- Moderacion y priorizacion de quejas: filtrar publicaciones negativas con alta confianza (la clase negativa alcanza un recall de 0,7612) para escalarlas a atencion al cliente o a un equipo de soporte.
- Analisis de opinion post-evento: procesar lotes de comentarios recogidos tras una campana o un lanzamiento y obtener distribuciones de sentimiento por clase para informes cuantitativos.
- Investigacion en procesamiento de lenguaje natural en checo: servir como linea base reproducible sobre el corpus de Facebook Data for Sentiment Analysis, con divisiones train/val/test y metricas publicadas.
- Enriquecimiento de pipelines de mineria de texto: etiquetar documentos ya segmentados en frases o parrafos cortos en checo, integrarodolo como etapa previa a clustering o topic modeling.
- Filtrado de reseñas o feedback de producto en checo: procesar textos breves de usuarios en batches mediante el pipeline de transformers en CPU, sin requerir GPU.

## Benchmarks y rendimiento

Conjunto de test reservado del corpus Facebook Data for Sentiment Analysis (976 publicaciones):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| negative | 0,6711 | 0,7612 | 0,7133 | 201 |
| neutral | 0,8482 | 0,7907 | 0,8185 | 516 |
| positive | 0,8390 | 0,8649 | 0,8517 | 259 |
| macro avg | 0,7861 | 0,8056 | 0,7945 | 976 |
| weighted avg | 0,8093 | 0,8043 | 0,8056 | 976 |

Metricas globales: accuracy 0,8043 y macro F1 0,7945.

Matriz de confusion (filas = real, columnas = predicho; orden negativo / neutro / positivo):

| | pred. negative | pred. neutral | pred. positive |
|---|---|---|---|
| real negative | 153 | 44 | 4 |
| real neutral | 69 | 408 | 39 |
| real positive | 6 | 29 | 224 |

No hay datos de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (126 M parametros), mas memoria de activaciones para secuencias de hasta 512 tokens; en la practica, menos de 1 GB.
- VRAM estimada en fp16/bf16 o int8: por debajo de 0,3-0,5 GB, viable tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU consumer (RTX 3060, RTX 4090) y tambien en CPU. Para inferencia en lote, A100, H100 o T4 no aportan ventaja significativa frente a GPU consumer por el tamano del modelo.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline y AutoModel), `text-embeddings-inference`, endpoints del Hub; llama.cpp, Ollama o TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RobeCzech-Sentiment | 126,0 M | 512 tokens | Clasificacion de sentimiento en checo (3 clases) | Pesos Apache 2.0; base CC BY-NC-SA 3.0; datos CC BY-SA 3.0 | Hugging Face (TextMiningStories) |
| `ufal/robeczech-base` | no disponible en la informacion | no disponible en la informacion | Encoder base en checo, sin cabeza de clasificacion | CC BY-NC-SA 3.0 | Hugging Face (UFAL) |
| Alternativas especificas de sentimiento en checo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de clasificacion de sentimiento en checo en la informacion proporcionada.

## Limitaciones y advertencias

- La clase neutra y los textos con sentimiento mixto son los mas dificiles: en la matriz de confusion, las publicaciones neutras se confunden a menudo con negativas (69 casos) y positivas (39 casos).
- Advertencia del autor: tratar con cautela las predicciones de baja confianza (score inferior a 0,6).
- La clase negativa tiene la precision mas baja (0,6711) y la tasa de falsos positivos negativos y negativos mal clasificados como neutros es apreciable (44 negativos predichos como neutros).
- Entrenado sobre publicaciones de Facebook: el rendimiento puede degradarse en otros dominios (prensa, literatura tecnica, correo) y en textos mas largos.
- Fuera de alcance segun el autor: documentos largos de mas de 512 tokens, idiomas distintos del checo, dominios alejados de la discusion en redes sociales y textos con abundante sarcasmo.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre, pero las etiquetas pueden ser erroneas en textos ambiguos o ironicos, dado que el modelo solo produce etiquetas y probabilidades.
- Advertencia de licencia importante: aunque los pesos se publican bajo Apache 2.0, el modelo base `ufal/robeczech-base` esta bajo CC BY-NC-SA 3.0, lo que restringe el uso comercial del modelo derivado. Los datos de entrenamiento estan bajo CC BY-SA 3.0, con obligacion de atribucion y share-alike. Conviene revisar la compatibilidad de licencias antes de un despliegue en produccion con fines comerciales.
- El modelo tiene 136 descargas y 1 like en el momento de la consulta, con una publicacion muy reciente (28 de diciembre de 2026): la validacion externa por la comunidad es todavia escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TextMiningStories/RobeCzech-Sentiment
- Modelo base: https://huggingface.co/ufal/robeczech-base
- Dataset (CLARIN): https://www.clarin.eu/resource-families/facebook-data-sentiment-analysis
- Dataset (LINDAT/CLARIAH-CZ): http://hdl.handle.net/11858/00-097C-0000-0022-FE82-7
- Licencia del dataset: http://creativecommons.org/licenses/by-sa/3.0/
- Galeria de arquitecturas de LLM (inspiracion del diagrama): https://sebastianraschka.com/llm-architecture-gallery/
