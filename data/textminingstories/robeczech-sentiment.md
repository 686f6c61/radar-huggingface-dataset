# TextMiningStories/RobeCzech-Sentiment

## Resumen

RobeCzech-Sentiment es un modelo de clasificacion de sentimiento en checo con tres clases (negativo, neutro y positivo), obtenido mediante ajuste fino del encoder `ufal/robeczech-base` (RoBERTa de 12 capas, hidden size 768, 12 cabezas de atencion y vocabulario BPE de 51.997 tokens). El modelo lo publica el usuario de Hugging Face TextMiningStories y esta pensado para textos cortos de redes sociales en checo, concretamente publicaciones y comentarios de estilo Facebook.

Con 126.0M de parametros (125.978.115 segun los metadatos del Hub) y una longitud maxima de 512 tokens, el modelo resuelve una tarea acotada pero frecuente en analisis de opinion: etiquetar de forma automatica textos checos en una de tres polaridades. Es relevante porque el checo dispone de pocos clasificadores de sentimiento publicos y este se apoya en un encoder preentrenado especifico del idioma, lo que evita depender de modelos multilingues genericos.

El ajuste se realizo sobre 9.753 publicaciones de Facebook etiquetadas manualmente, con una division 80/10/10, y alcanza una precision (accuracy) de 0.8043 y un macro F1 de 0.7945 en el conjunto de test reservado de 976 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) con cabeza de clasificacion secuencial |
| Parametros totales | 126.0M (125.978.115 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado; los posts observados tienen 60 tokens o menos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | checo (cs) |
| Licencia | other (la model card indica Apache 2.0; el campo de metadatos figura como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de RobeCzech-base, un encoder RoBERTa con 12 capas, dimension oculta de 768, 12 cabezas de atencion de 64 dimensiones, red feed-forward de 3072 con activacion GELU y un tokenizador BPE con 51.997 entradas. Sobre el encoder se anade una cabeza de clasificacion compuesta por una capa lineal 768->768 con activacion tanh, dropout de 0.1 y una capa lineal final 768->3 que produce las tres clases de sentimiento.

El entrenamiento utilizo 9.753 publicaciones de Facebook en checo etiquetadas manualmente, divididas en 7.802 de entrenamiento, 975 de validacion y 976 de test. La distribucion por clase es desequilibrada: en entrenamiento hay 1.606 negativas, 4.125 neutras y 2.071 positivas. Para compensarlo se aplico entropia cruzada con pesos por clase (1,62 para negativa, 0,63 para neutra y 1,26 para positiva), optimizador AdamW con tasa de aprendizaje 2e-5 y weight decay 0.01, tamano de lote 16 y hasta 8 epocas. La seleccion del checkpoint se hizo por macro F1 de validacion, con parada temprana tras 3 epocas consecutivas de descenso. No se menciona uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion de sentimiento en tres clases (negative, neutral, positive) para texto checo.
- Devuelve probabilidades por clase, lo que permite filtrar predicciones de baja confianza.
- Integracion directa con la libreria transformers mediante `pipeline("text-classification")` o `AutoModelForSequenceClassification` + `AutoTokenizer`.
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face (tags `text-embeddings-inference` y `endpoints_compatible`).
- Procesamiento de textos de hasta 512 tokens, aunque el autor indica que las publicaciones observadas rara vez superan los 60 tokens.
- No dispone de generacion de texto, tool calling ni capacidades de agente: es un clasificador discriminativo.

## Casos de uso

- Monitorizacion de marca en redes sociales en checo: el modelo clasifica comentarios y publicaciones de usuarios en tres polaridades, permitiendo agregar metricas diarias de sentimiento sin revision manual.
- Analisis de opinion sobre productos o servicios: se pueden procesar resenas cortas y comentarios de Facebook para obtener proporciones de queja y satisfaccion por lotes de hasta varios miles de textos por minuto en GPU consumer.
- Moderacion de comunidades: detectar rapidamente mensajes negativos o criticos en foros y grupos checos para priorizar la revision humana, aprovechando la salida de probabilidades.
- Investigacion social y de opinion publica: etiquetar corpus de comentarios checos con un clasificador supervisado y reproducible, con licencia permisiva y pesos abiertos para replicas.
- Segmentacion de encuestas abiertas: clasificar respuestas textuales cortas en formularios y encuestas para complementar datos cuantitativos.
- Sistemas de alerta temprana en atencion al cliente: flujo donde los mensajes negativos con confianza alta se enrutan a un operador y los neutros a respuestas automaticas.
- Enriquecimiento de datasets para entrenar otros modelos: generar etiquetas debiles automaticas sobre grandes volumenes de texto checo y depurarlas manualmente despues.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test reservado (976 publicaciones no vistas en entrenamiento):

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| negative | 0.6711 | 0.7612 | 0.7133 | 201 |
| neutral | 0.8482 | 0.7907 | 0.8185 | 516 |
| positive | 0.8390 | 0.8649 | 0.8517 | 259 |
| macro avg | 0.7861 | 0.8056 | 0.7945 | 976 |
| weighted avg | 0.8093 | 0.8043 | 0.8056 | 976 |

Metricas globales: accuracy 0.8043 y macro F1 0.7945.

Matriz de confusion (filas = verdadero, columnas = predicho; orden negative / neutral / positive):

```
[[153  44   4]
 [ 69 408  39]
 [  6  29 224]]
```

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en float32 (en torno a 504 MB de pesos) se necesitan aproximadamente 1-2 GB de VRAM incluyendo activaciones y batch moderado; en float16 o bfloat16 baja a menos de 1 GB.
- Cabe sin problemas en cualquier GPU consumer con 4 GB o mas, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4090 y similares; tambien es viable en CPU para lotes pequenos.
- El repo ocupa 0.5 GB, por lo que el almacenamiento necesario es minimo.
- Opciones de despliegue: transformers (pipeline), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face, y exportacion a ONNX o cuantizacion dinamica para CPU si se necesita.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con un encoder de 126M el throughput en GPU consumer suele estar en el orden de miles de textos cortos por segundo, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento (macro F1) |
|---|---|---|---|---|---|
| RobeCzech-Sentiment (3-class) | 126.0M | 512 tokens | Sentimiento checo 3 clases | Other / Apache 2.0 segun model card | 0.7945 |
| ufal/robeczech-base | 126.0M | 512 tokens | Encoder base checo, sin cabeza de sentimiento | no disponible aqui | no aplica |
| Alternativas multilingues (XLM-R base fine-tuned) | ~278M | 512 tokens | Sentimiento multilingue | MIT / Apache 2.0 segun version | no disponible |
| Modelos de sentimiento checos especificos | no disponible | no disponible | Sentimiento checo | no disponible | no disponible |

No se dispone de datos comparativos publicados por el autor frente a otros clasificadores checos de sentimiento.

## Limitaciones y advertencias

- La clase neutra es la mas dificil: la matriz de confusion muestra 69 publicaciones neutras clasificadas como negativas y 39 como positivas; tambien hay 44 negativas predichas como neutras.
- El autor recomienda tratar con cautela las predicciones con confianza inferior a 0.6, ya que pueden ser erroneas.
- El modelo se entreno solo con publicaciones de Facebook en checo; el rendimiento puede caer en otros dominios (noticias, resenas tecnicas, documentos legales) o en textos mas largos de 512 tokens.
- No esta pensado para sarcasmo, ironia marcada ni sentimiento mixto, segun la propia model card.
- Solo soporta checo; no hay garantias en textos multilingues o en mezclas de idiomas.
- La licencia aparece como "other" en los metadatos y como Apache 2.0 en la model card: hay que verificar el fichero LICENSE del repositorio antes de uso comercial. Ademas, el modelo base `ufal/robeczech-base` y los datos de entrenamiento tienen sus propias licencias que deben revisarse.
- Riesgo de alucinacion bajo en sentido estricto al ser un clasificador, pero las etiquetas pueden ser incorrectas en textos ambiguos o fuera de dominio.
- Los metadatos muestran 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad y la validacion externa son limitadas.
- Posible desajuste entre el identificador del repositorio (`TextMiningStories/RobeCzech-Sentiment`) y el nombre usado en el ejemplo de la model card (`TextMiningStories/robeczech-sentiment-3class`); conviene verificar el identificador exacto antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TextMiningStories/RobeCzech-Sentiment
- Modelo base RobeCzech: https://huggingface.co/ufal/robeczech-base
- Galeria de arquitecturas de LLM de Sebastian Raschka (referencia de diseno del diagrama): https://sebastianraschka.com/llm-architecture-gallery/
