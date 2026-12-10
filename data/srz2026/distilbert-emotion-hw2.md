# srz2026/distilbert-emotion-hw2

## Resumen

distilbert-emotion-hw2 es un checkpoint de DistilBERT afinado para clasificación de emociones en ingles con seis clases: sadness, joy, love, anger, fear y surprise. Lo publica el usuario srz2026 como parte de la asignacion 2 del curso Foundations of Artificial Intelligence (人工智能基础), por lo que se trata de un modelo academico y no de un producto mantenido por un laboratorio. El modelo base es distilbert-base-uncased, una version destilada de BERT con 66.958.086 parametros.

El problema que resuelve es acotado y bien definido: dado un mensaje corto en ingles, asignarle una de seis etiquetas emocionales. Se entrena sobre el dataset Emotions, compuesto por 16.000 mensajes de entrenamiento, 2.000 de validacion y 2.000 de test extraidos de Twitter en ingles. Su relevancia es practica para tareas de analisis de sentimiento fino y moderacion de contenido en redes sociales, no como modelo generativo.

Arquitectura transformer encoder-only, sin capacidad generativa, sin tool calling y sin modo de razonamiento. Con 0,3 GB de repositorio y licencia Apache 2.0, es un modelo ligero y desplegable en CPU. La model card reporta 93,05% de accuracy y 93,04% de F1 ponderado en el split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max sequence length de entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder-only obtenido por destilacion de distilbert-base-uncased, con 6 capas y 66,9 millones de parametros, aproximadamente un 40% menos que BERT-base. Sobre esa base se anade una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) con seis salidas, una por etiqueta emocional. El entrenamiento se realiza con el `Trainer` de Hugging Face, optimizador AdamW y perdida de entropia cruzada.

La configuracion final se selecciona mediante un estudio controlado de hiperparametros, eligiendo la mejor por F1 ponderado en validacion. Los valores ganadores son learning rate 5e-05, 3 epocas, batch size 8 y weight decay 0.01. La longitud maxima de secuencia se fija en 512, aunque el dataset contiene mensajes mucho mas cortos. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un modelo de clasificacion y no generativo.

## Capacidades

- Clasificacion de texto en seis emociones: sadness, joy, love, anger, fear y surprise.
- Salida de una unica etiqueta con su score de probabilidad por cada entrada.
- Procesamiento de mensajes cortos en ingles, tipicamente publicaciones de redes sociales.
- Integracion directa con el pipeline `text-classification` de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- No dispone de modo de pensamiento ni de etiquetas think.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de comunidades en linea: clasificar comentarios de foros o redes en categorias emocionales para priorizar revision humana de mensajes con anger o fear, aprovechando que el modelo esta entrenado sobre texto social corto.
- Analisis de sentimiento fino en redes sociales: sustituir un clasificador binario positivo/negativo por seis clases que distinguen love de joy o fear de sadness, con un coste de inferencia muy bajo en CPU.
- Monitorizacion de opinion de marca: procesar en lote tuits o resenas cortas en ingles y agregar la distribucion emocional por periodo para detectar picos de anger o surprise tras un lanzamiento.
- Enrutado de tickets de soporte: usar la etiqueta emocional como senal auxiliar para derivar conversaciones con anger a agentes senior, con el modelo ejecutandose en el mismo servicio de backend.
- Anotacion asistida de datasets: preetiquetar corpus emocionales en ingles para que anotadores humanos solo revisen y corrijan, reduciendo el coste de construccion de datasets propios.
- Filtrado previo en pipelines de contenido generado: descartar o marcar respuestas de un chatbot que caigan en anger o sadness antes de mostrarlas al usuario final.
- Investigacion academica y docencia: servir como linea base reproducible para comparar tecnicas de fine-tuning o de aumento de datos en tareas de clasificacion emocional.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el dataset Emotions:

| Split | Accuracy | F1 ponderado |
|---|---|---|
| Validacion | 94,50% | 94,50% |
| Test | 93,05% | 93,04% |

No se han publicado en la informacion disponible comparaciones con otros modelos ni resultados por clase (recall de clases minoritarias como love y surprise).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,9 M de parametros), mas activaciones minimas para secuencias cortas.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 o una RTX 3060; tambien funciona en CPU.
- GPU recomendadas para alto throughput: T4, L4, A10G o A100 si se procesan lotes grandes; para uso individual basta cualquier GPU moderna.
- Opciones de despliegue: transformers con pipeline, text-embeddings-inference, endpoints compatibles, y exportacion a ONNX si se necesita optimizar latencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la inferencia en CPU para una sola frase corta es del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| srz2026/distilbert-emotion-hw2 | 66,9 M | 512 | Clasificacion de 6 emociones (en) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 | Sentimiento binario (en) | Apache 2.0 | Hugging Face |
| roberta-base (fine-tuned para emociones) | ~125 M | 512 | Clasificacion multietiqueta | MIT | Hugging Face |
| bert-base-uncased (fine-tuned para emociones) | ~110 M | 512 | Clasificacion de emociones | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con textos cortos de Twitter en ingles; el rendimiento cae previsiblemente en textos largos, formales o de otros dominios.
- El dataset esta desbalanceado: joy y sadness son mucho mas frecuentes que love y surprise, por lo que el recall de las clases minoritarias es inferior.
- Sensible a negaciones, contrastes, ruido HTML y perturbaciones a nivel de caracter, segun los ejemplos adversariales del informe del autor.
- Solo admite ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en entradas ambiguas o sarcasticas.
- Modelo academico sin mantenimiento declarado, con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de soporte ni de actualizaciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece ninguna garantia sobre el rendimiento en produccion.
- No debe usarse como unico criterio en decisiones sensibles (por ejemplo, moderacion automatica sin revision humana) dado el sesgo del dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srz2026/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset Emotions: https://huggingface.co/datasets/emotion
