# satish1231/ASPECTIQ_ASC

## Resumen

ASPECTIQ_ASC es un modelo de clasificacion de sentimiento por aspectos (aspect-based sentiment analysis) especializado en resenas de restaurantes en ingles. Lo publica el usuario satish1231 en Hugging Face y deriva de distilbert/distilbert-base-uncased, sobre el que se ha realizado un ajuste fino supervisado para predecir si un aspecto concreto de una resena (por ejemplo, "service" o "food") es negativo, neutro o positivo.

El modelo resuelve un problema acotado pero muy util en analitica de opinion: dado un par (resena, termino de aspecto), devuelve una etiqueta de sentimiento y una puntuacion sin calibrar. Se entrena con el conjunto SemEval-2014 Task 4 de restaurantes (excluyendo los ejemplos `conflict`), con 3248 ejemplos de entrenamiento, 354 de validacion y 1120 de test.

Es relevante ahora porque forma parte de una tuberia mayor denominada AspectIQ, que combina este clasificador con un modelo separado de extraccion de terminos de aspecto. Su tamano reducido (unos 67 millones de parametros) permite desplegarlo en CPU o en GPU de consumo con un coste minimo, si bien su licencia "other" y el origen del dataset condicionan su uso a fines academicos y no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base) |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base DistilBERT admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se listan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (uso academico y no comercial segun la model card) |
| Formato de pesos | safetensors (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

ASPECTIQ_ASC se construye sobre DistilBERT base uncased, un encoder transformer de 6 capas y 66 millones de parametros aproximadamente, obtenido por destilacion de BERT base. La tarea es de clasificacion de secuencias con entrada de par de textos: el primero es la resena completa y el segundo es el termino de aspecto objetivo. La salida es una distribucion sobre tres clases (negative, neutral, positive).

El ajuste fino se realizo sobre el split de restaurantes de SemEval-2014 Task 4, excluyendo los ejemplos marcados como `conflict`. Los hiperparametros documentados son learning rate 2e-5, batch size 16 y seleccion de la mejor epoca (epoca 2) por macro-F1 de validacion. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal, ni datos de preentrenamiento propios. El dataset no se incluye en el repositorio.

## Capacidades

- Clasificacion de sentimiento por aspectos en resenas de restaurantes en ingles, con etiquetas negative, neutral y positive.
- Entrada en formato par de textos (resena, termino de aspecto) mediante `transformers` pipeline con `text` y `text_pair`.
- Devuelve etiqueta y puntuacion sin calibrar.
- Integracion con la tuberia AspectIQ, que usa un modelo separado para la extraccion de terminos de aspecto.
- Compatible con text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision ni audio.
- Soporte multilingue: limitado al ingles.

## Casos de uso

- Analitica de opiniones en resenas de restaurantes: dado un lote de resenas, se extraen primero los terminos de aspecto y luego se clasifica cada uno con ASPECTIQ_ASC para construir informes por aspecto (comida, servicio, precio, ambiente). Su tamano reducido permite procesar volumenes grandes en CPU.
- Monitorizacion de reputacion en plataformas de entrega: clasificar en tiempo casi real los comentarios de clientes por aspecto para detectar caidas de sentimiento en el servicio o en la comida antes de que se reflejen en la puntuacion global.
- Sistemas de alertas para cadenas de restauracion: agregar los sentimientos por aspecto y localizacion para generar alertas cuando la proporcion de aspectos negativos supera un umbral.
- Investigacion academica en ABSA: reproducir y comparar la linea base con DistilBERT frente a otros modelos en el conjunto SemEval-2014 Task 4 Restaurants, aprovechando los resultados publicados por el autor.
- Anotacion asistida de datos: preetiquetar pares (resena, aspecto) para acelerar la revision humana en la construccion de nuevos conjuntos de entrenamiento.
- Componente de un chatbot o asistente de atencion al cliente: analizar el motivo concreto de una queja (por ejemplo, "service") en los comentarios recibidos y enrutar el ticket al departamento adecuado.
- Cuadros de mando para analistas de producto: enriquecer los datos de resenas con etiquetas por aspecto para segmentar el feedback y priorizar mejoras.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test con terminos de aspecto gold (1120 ejemplos):

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Negative | 0.784 | 0.684 | 0.730 |
| Neutral | 0.603 | 0.582 | 0.592 |
| Positive | 0.891 | 0.930 | 0.910 |

Metricas globales: accuracy 0,826 y macro-F1 0,744. No se proporcionan comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 0,27 GB de pesos, mas memoria de activaciones y batch; en la practica cabe con holgura en cualquier GPU con 4 GB o mas.
- En cuantizacion de 8 bits o 16 bits (FP16) el modelo ocupa aproximadamente 0,13-0,14 GB, aunque no se distribuyen variantes cuantizadas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer como RTX 3050, RTX 4060 o superiores. En entornos cloud puede ejecutarse en T4, L4 o A10 sin problemas.
- Cabe en GPU de consumo (si y en practicamente todas las disponibles en el mercado actual) y en CPU con latencias aceptables para volumenes moderados.
- Opciones de despliegue: `transformers` pipeline, text-embeddings-inference segun las etiquetas del Hub, y exportacion a otros formatos no documentada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASPECTIQ_ASC (DistilBERT finetuned) | 66,9 M | no disponible (base 512 tokens) | ABSA en resenas de restaurantes en ingles | other (uso no comercial) | Hub de Hugging Face, 0 descargas, 1 like |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base enmascarado, sin clasificacion de sentimiento por aspectos | Apache 2.0 | Ampliamente disponible |
| BERT base uncased finetuned en SemEval-2014 Task 4 | ~110 M | 512 tokens | ABSA en resenas en ingles | Apache 2.0 (base), segun ajuste | Depende del repositorio concreto |
| Modelos de sentimiento general (por ejemplo, pipelines de analisis de sentimiento de `transformers`) | Variable | Variable | Sentimiento global, no por aspecto | Variable | Ampliamente disponibles |

No se han publicado comparativas sistematicas con estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con resenas de restaurantes en ingles, por lo que el rendimiento fuera de ese dominio o idioma no esta garantizado.
- La clase neutral es la mas debil (F1 0,592), lo que puede provocar confusiones con los sentimientos polares.
- Si un termino de aspecto aparece dos veces en la misma resena, el modelo no puede distinguir entre ambas apariciones.
- Las puntuaciones de salida no estan calibradas, por lo que no deben interpretarse como probabilidades fiables sin posprocesado.
- La licencia es "other" y el propio autor indica uso academico y no comercial, condicionado por el dataset SemEval-2014; verificar el texto exacto de la licencia antes de cualquier despliegue comercial.
- El dataset no se distribuye en el repositorio, lo que dificulta la reproduccion completa.
- Modelo con 0 descargas y 1 like en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.
- Procede de un repositorio personal (satish1231) sin informacion adicional de soporte o mantenimiento.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/satish1231/ASPECTIQ_ASC
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/alexcadillon/SemEval2014Task4
- Repositorio GitHub del proyecto AspectIQ (mencionado en la model card, sin URL concreta): no disponible
