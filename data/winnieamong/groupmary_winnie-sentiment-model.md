# WinnieAmong/groupMary_Winnie-sentiment-model

## Resumen

WinnieAmong/groupMary_Winnie-sentiment-model es un clasificador binario de sentimiento (positivo/negativo) para resenas de peliculas en ingles, obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el dataset IMDB. Lo desarrolla el usuario de Hugging Face WinnieAmong, aparentemente en el contexto de un trabajo de grupo (se mencionan como miembros a Mary Nabakka y Winnie Among). El modelo resuelve una tarea acotada y bien delimitada: asignar una etiqueta de polaridad a un texto corto o medio en ingles.

Tecnicamente es un transformer encoder de tipo DistilBERT con 66.955.010 parametros (aproximadamente 67 millones), lo que lo situa en la gama ligera y permite inferencia en CPU o en GPUs de consumo con muy poca VRAM. El repositorio ocupa 0,5 GB y los pesos se distribuyen en formato safetensors. El pipeline declarado es `text-classification` y la unica etiqueta de idioma es `en`.

Su relevancia es limitada pero practica: sirve como baseline rapido y barato para analisis de sentimiento en dominios proximos al de resenas de cine, y como ejemplo de fine-tuning de DistilBERT. No es un modelo generalista ni compite con LLMs modernos; su interes esta en el coste de inferencia minimo y en la simplicidad de despliegue. La licencia no esta declarada en la informacion disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, variante destilada de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizacion no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas obtenido por destilacion de BERT-base, con atencion bidireccional y tokenizador WordPiece en minusculas. Sobre esa base se anade una cabeza de clasificacion para dos clases (positivo/negativo) y se realiza fine-tuning supervisado sobre el dataset `stanfordnlp/imdb`, compuesto por resenas de peliculas en ingles con etiquetas binarias. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si hubo etapas de RLHF o DPO (en un clasificador de este tipo no serian habituales).

No se documentan innovaciones tecnicas adicionales: no hay decodificacion especulativa, atencion lineal ni modos de razonamiento. La model card contiene secciones con marcadores "TODO" sin completar (miembros del grupo, nombre del dataset, ejemplos de prediccion), lo que indica que la documentacion esta en borrador. El unico dato de rendimiento aportado es el resultado sobre el conjunto de test: accuracy 0,91444 y F1 0,9153.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles.
- Especializado en el dominio de resenas de peliculas, por el dataset de fine-tuning.
- Entrada de texto corto o medio; el encoder subyacente admite hasta 512 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; es un clasificador de una sola pasada.
- Capacidad multilingue practicamente nula: solo se declara ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de resenas de cine a escala: el modelo procesa lotes de textos con un coste computacional muy bajo (67 M de parametros), adecuado para etiquetar grandes volumenes de criticas y agregar polaridad por pelicula.
- Moderacion y triaje de opiniones en plataformas de contenido audiovisual: filtrar comentarios negativos para revision humana o para enrutarlos a atencion al cliente.
- Analisis de sentimiento en pipelines de monitorizacion de marca: ingerir menciones y resenas en ingles y calcular la proporcion de positivas frente a negativas por producto.
- Baseline en experimentos de investigacion: servir como referencia rapida y reproducible (accuracy 0,914 en IMDB) antes de probar modelos mayores o enfoques especificos de dominio.
- Etiquetado asistido para construir datasets: preetiquetar resenas y corregir manualmente solo los casos de baja confianza, reduciendo el esfuerzo de anotacion.
- Demo o prototipo educativo: por su tamano reducido se puede desplegar en CPU o en una GPU de consumo para demostrar un flujo completo de fine-tuning e inferencia de NLP.
- Filtrado previo en sistemas de recomendacion: usar la polaridad como senal auxiliar para ordenar o descartar resenas antes de un analisis mas costoso.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test del dataset IMDB:

| Metrica | Valor |
|---|---|
| Accuracy | 0,91444 |
| F1 | 0,9153 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (67 M de parametros, aproximadamente 268 MB en fp32); en fp16 alrededor de 134 MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no necesita A100 ni H100. Una RTX 4090 o una T4 lo ejecutan con holgura y sobrada capacidad.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1050 en adelante), y tambien en CPU.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, ONNX Runtime, TorchScript, o exportacion a formatos ligeros; no se documenta soporte GGUF ni Ollama en el repo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU y throughput alto en procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinnieAmong/groupMary_Winnie-sentiment-model | 66,96 M | hasta 512 tokens (base) | Accuracy 0,914 en IMDB | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | hasta 512 tokens | no disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face |
| roberta-base (fine-tuned para sentimiento) | ~125 M | hasta 512 tokens | no disponible en esta ficha | MIT (modelo base) | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de los modelos de referencia deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Entrenado principalmente con resenas de peliculas en ingles; puede no generalizar a otros dominios (productos, redes sociales, soporte tecnico).
- Dificultades previsibles con sarcasmo, ironia y texto mixto luganda-ingles, tal como reconoce la propia model card.
- Riesgo de clasificaciones erroneas en textos ambiguos o con polaridad mixta; el modelo solo devuelve dos clases, sin puntuacion de neutralidad.
- Solo soporta ingles; no se declara ningun otro idioma.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Documentacion incompleta (secciones "TODO" sin rellenar), lo que dificulta la reproducibilidad del entrenamiento y la trazabilidad de hiperparametros.
- No apto para decisiones de alto riesgo sin validacion adicional y supervision humana.
- Al ser un clasificador, no genera texto ni mantiene conversaciones; no debe usarse como sustituto de un LLM en tareas generativas.

## Enlaces

- Hugging Face: https://huggingface.co/WinnieAmong/groupMary_Winnie-sentiment-model
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base (referencia): https://huggingface.co/distilbert-base-uncased
