# nipuna02/sinhala-singlish-sentiment-tfidf

## Resumen

Modelo de clasificacion de sentimiento para comentarios de Sri Lanka en escritura sinhala, sinhala romanizado (singlish) y texto code-mixed sinhala-ingles. Lo desarrolla el usuario nipuna02 y no es una red neuronal: es un pipeline clasico de scikit-learn que combina TF-IDF de n-gramas de caracteres (de 1 a 5) con una regresion logistica. Clasifica cada comentario en tres clases: negativo, neutro o positivo.

Su relevancia radica en el enfoque para lenguas de bajos recursos: en lugar de entrenar un transformer, replica los comentarios nativos en romanizacion para cubrir variantes singlish, lo que eleva el macro-F1 en singlish sintetico de 0,385 a 0,628. El modelo ocupa unos 7 MB, se ejecuta en CPU y se distribuye en safetensors y JSON sin pickle.

Con 948.103 parametros de peso completos segun los metadatos del Hub, esta pensado para analisis de tendencias agregadas sobre grandes volumenes de comentarios, no para decisiones individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de n-gramas de caracteres (1 a 5) + regresion logistica (scikit-learn) |
| Parametros totales | 948.103 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de n-gramas, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; pesos de regresion logistica en safetensors) |
| Idiomas soportados | si (sinhala), en (ingles); incluye singlish y code-mixed |
| Licencia | MIT |
| Formato de pesos | safetensors y JSON (sin pickle) |
| Libreria | scikit-learn |
| Tamano | aproximadamente 7 MB |
| Pipeline | text-classification |
| Clases | negativo, neutro, positivo |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal sobre representaciones TF-IDF de n-gramas de caracteres de longitud 1 a 5, entrenado con regresion logistica mediante scikit-learn. No emplea embeddings, atencion ni capas neuronales profundas; la representacion se construye a partir de la frecuencia de subcadenas de caracteres, lo que le permite captar morfologia y variantes ortograficas tanto en escritura sinhala como en romanizacion.

Los datos de entrenamiento provienen de tres fuentes: `sinhala-nlp/sinhala-sentiment-analysis`, el dataset code-mixed de NLPC-UOM (MIT) y `theekshana/sinhala-news-sentiment-classification` (solo para entrenamiento). Ademas de los comentarios nativos, se generaron copias romanizadas mediante un romanizador basado en reglas. Esta aumentacion es clave: sin las copias romanizadas, el macro-F1 sobre la version singlish de los comentarios de noticias cae a 0,385. Dos de las fuentes no declaran licencia, por lo que el corpus fusionado no se redistribuye; el codigo de reconstruccion esta en el repositorio de GitHub del autor.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) para comentarios en sinhala, singlish y code-mixed sinhala-ingles.
- Manejo de texto en escritura sinhala y en romanizacion dentro del mismo pipeline, gracias a los n-gramas de caracteres.
- Inferencia en CPU con huella de memoria minima (unos 7 MB de pesos).
- Carga sin pickle mediante safetensors y JSON, lo que reduce riesgos de deserializacion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento ni generacion de texto libre.

## Casos de uso

- Monitorizacion de sentimiento en redes sociales: procesar lotes de comentarios en sinhala y singlish para calcular la proporcion de comentarios negativos por tema o periodo, aprovechando que el modelo funciona en CPU y escala a millones de textos con coste bajo.
- Analisis de opinion en medios de noticias: clasificar comentarios de articulos (dominio de entrenamiento) para medir la reaccion de la audiencia por seccion o articulo.
- Escucha social para operadores de telecomunicaciones: el corpus de entrenamiento incluye comentarios de telecomunicaciones, por lo que es adecuado para detectar quejas recurrentes en canales de atencion al cliente.
- Filtrado previo en pipelines de moderacion: usar la clase negativa como senal de triaje para priorizar revision humana de comentarios potencialmente problematicos.
- Investigacion en PLN de bajos recursos: servir como linea base reproducible para comparar con transformers multilingues en tareas de sentimiento code-mixed sinhala-ingles.
- Analisis de encuestas abiertas: clasificar respuestas de texto libre en sinhala o singlish para agregar resultados por categoria sin necesidad de GPU.
- Enriquecimiento de datasets: etiquetar automaticamente grandes volumenes de comentarios para entrenar o validar modelos posteriores.

## Benchmarks y rendimiento

| Conjunto de test | Macro-F1 [IC 95%] |
|---|---|
| Comentarios de noticias en sinhala | 0,654 [0,624; 0,683] |
| Comentarios code-mixed reales | 0,680 [0,643; 0,718] |
| Comentarios de noticias reescritos en singlish (sintetico) | 0,628 [0,595; 0,654] |

Dato adicional de la model card: sin las copias romanizadas en el entrenamiento, el macro-F1 sobre la version singlish de los comentarios de noticias es de 0,385.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa aproximadamente 7 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos portatiles y entornos sin acelerador.
- Opciones de despliegue: carga directa con Python usando `huggingface_hub.snapshot_download` y el modulo `tfidf_model.SentimentModel` del repositorio; requiere numpy, scikit-learn y safetensors. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo lineal sobre TF-IDF, se espera inferencia de milisegundos por lote en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia de categoria, los clasificadores de sentimiento basados en transformers multilingues (por ejemplo, modelos XLM-R ajustados) ofrecen mayor capacidad pero requieren GPU o CPU con mayor coste computacional; este modelo prioriza ligereza y despliegue en CPU. Los datos concretos de esos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Alrededor de un comentario de cada tres se clasifica incorrectamente; debe usarse para tendencias agregadas sobre muchos comentarios, no para decisiones sobre una persona concreta.
- El conjunto de test en singlish se genero con un romanizador basado en reglas, por lo que la ortografia real es mas variada que la reflejada en la puntuacion.
- Los datos de entrenamiento son comentarios de noticias y telecomunicaciones; otros temas y el sarcasmo no estan evaluados.
- No hay ventana de contexto: el modelo procesa el texto como bolsa de n-gramas y no captura dependencias de largo alcance ni negaciones complejas.
- Licencia MIT para el modelo, pero dos de las fuentes de datos no declaran licencia; el corpus fusionado no se redistribuye y quien quiera reconstruirlo debe revisar las condiciones de cada dataset original.
- No apto para generacion de texto, razonamiento ni tareas fuera de clasificacion de sentimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nipuna02/sinhala-singlish-sentiment-tfidf
- Codigo de reconstruccion del corpus: https://github.com/Nipuna-Lakruwan/sinhala-sentiment
- Dataset sinhala-nlp/sinhala-sentiment-analysis: https://huggingface.co/datasets/sinhala-nlp/sinhala-sentiment-analysis
- Dataset NLPC-UOM code-mixed: https://huggingface.co/datasets/NLPC-UOM/Sinhala-English-Code-Mixed-Code-Switched-Dataset
- Dataset theekshana/sinhala-news-sentiment-classification: https://huggingface.co/datasets/theekshana/sinhala-news-sentiment-classification
