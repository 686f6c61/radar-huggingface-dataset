# ProximaAI/roman-urdu-sentiment-mmbert-uci20k

## Resumen

roman-urdu-sentiment-mmbert-uci20k es un clasificador de sentimiento para roman urdu (urdu escrito con caracteres latinos) en tres clases: positivo, neutro y negativo. Lo desarrolla Proxima AI (Junaid Jameel) y se publica en Hugging Face bajo el identificador ProximaAI/roman-urdu-sentiment-mmbert-uci20k. Resuelve un problema practico: el urdu romanizado es habitual en redes sociales y resenas, pero esta mal cubierto por los modelos multilingues genericos; aqui se fine-tunea mmBERT-base y se combina con un clasificador TF-IDF para mejorar la robustez.

Tecnicamente no es un unico modelo, sino un ensemble de dos componentes empaquetados en el mismo repositorio: un jhu-clsp/mmBERT-base ajustado de extremo a extremo (307,5 millones de parametros, embeddings congelados para entrenar en 8 GB de VRAM) y una regresion logistica sobre caracteristicas TF-IDF de n-gramas de palabras y caracteres. La probabilidad final pondera 0,2 del transformer y 0,8 del TF-IDF, un peso elegido en validacion. La combinacion alcanza un macro F1 de 0,690 ± 0,003 en tres semillas, por encima del 0,673 del TF-IDF aislado y del 0,647 ± 0,004 del transformer aislado.

Su relevancia es acotada pero clara: es una linea base reproducible y ligera (3-5 minutos de entrenamiento por ejecucion en una RTX 3060 Ti de 8 GB) para una tarea concreta de procesamiento de lenguaje natural en un idioma de bajos recursos, con licencia MIT y datos de origen documentados (UCI Roman Urdu Data Set). No es un modelo generativo: no produce texto ni razona, solo asigna probabilidades a tres etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base) + regresion logistica TF-IDF sobre n-gramas de palabras y caracteres, combinados en ensemble |
| Parametros totales | 307.532.547 (checkpoint mmBERT; el componente TF-IDF es un artefacto joblib aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con maximo 128 tokens; la longitud de contexto nativa de mmBERT no se indica en la informacion disponible |
| Tipos de cuantizacion | Almacenado en fp16 (entrenado con pesos fp32 y autocast bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | Urdu romanizado (etiqueta de idioma: ur) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) + config y tokenizer; tfidf.joblib (joblib); ensemble.json (configuracion del peso del ensemble) |

## Arquitectura y entrenamiento

El componente principal es jhu-clsp/mmBERT-base ajustado de extremo a extremo para clasificacion de secuencias de tres clases, con los embeddings de tokens congelados para que el entrenamiento cupiera en una GPU de 8 GB. El segundo componente es una regresion logistica sobre TF-IDF de n-gramas de palabras y caracteres, ajustada sobre el mismo 90% de filas de entrenamiento. La prediccion final es 0,2 veces la probabilidad del transformer y 0,8 veces la del TF-IDF; el peso se selecciono en una particion del 10% de validacion extraida de las filas de entrenamiento, no en test.

Hiperparametros documentados: 4 epocas, batch de 32, 128 tokens maximos, optimizador AdamW, warmup lineal del 10%, semilla 42, entrenado con pesos fp32 y autocast bf16 y almacenado en fp16. El coste computacional declarado es de 3 a 5 minutos por ejecucion en una RTX 3060 Ti de 8 GB. Las particiones de test son estratificadas con random_state=42 (20% de los datos) y se usaron una sola vez por ejecucion, mientras que el learning rate, el modelo y el peso del ensemble se eligieron en validacion. El autor valida la mejora con bootstrap emparejado de 1000 remuestreos: el intervalo de confianza al 95% de la diferencia de macro F1 entre ensemble y TF-IDF queda por encima de cero en las tres semillas.

## Capacidades

- Clasificacion de sentimiento multiclase (positivo, neutro, negativo) sobre texto en urdu romanizado.
- Inferencia sobre textos cortos: el entrenamiento limito la secuencia a 128 tokens.
- Uso como paquete autocontenido: predict.py ejecuta el ensemble sobre un texto y los artefactos del ensemble estan en el mismo repositorio.
- Entrada con ruido propio de redes sociales: los datos de origen son comentarios de redes sociales y resenas.
- Generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling y modo agente: no disponibles (es un modelo de clasificacion, no generativo).
- Multilingue: no. Solo se documenta urdu romanizado; no se evalua texto en ingles ni en escritura urdu.
- Capacidades especiales: no se documenta ninguna adicional (sin modo thinking, sin decodificacion especulativa, sin atencion lineal).

## Casos de uso

- Monitorizacion de sentimiento en redes sociales: procesar comentarios romanizados en urdu y agregar la distribucion de positivo, neutro y negativo por periodo o tema; el ensemble a 0,690 de macro F1 y su ejecucion en CPU (37,5 ms por texto para mmBERT) permiten lotes diarios sin GPU dedicada.
- Analisis de resenas de comercio electronico: clasificar resenas escritas en urdu romanizado, un formato frecuente en plataformas del sur de Asia; el modelo esta entrenado sobre resenas y comentarios, por lo que la distribucion de entrada coincide con la de produccion.
- Enrutado de tickets de soporte: usar la etiqueta negativa como senal para escalar a un agente humano y la neutra para colas de baja prioridad, con el umbral de probabilidad ajustado sobre el propio sistema.
- Control de calidad de contenidos y reputacion de marca: deteccion temprana de menciones negativas sobre productos o campanas en contenido escrito en urdu romanizado.
- Etiquetado asistido de datasets: preetiquetado de lotes grandes para revision humana, reduciendo el coste de anotacion manual; el modelo es una linea base reproducible con seed y script de entrenamiento abiertos, lo que facilita auditoria del proceso.
- Investigacion sobre idiomas de bajos recursos: comparacion de un transformer multilingue (mmBERT-base) frente a una linea base clasica (TF-IDF con regresion logistica) en urdu romanizado, con protocolo de evaluacion y bootstrap documentados.
- Analisis de encuestas y formularios abiertos: clasificacion de respuestas cortas en urdu romanizado, donde la ventana de 128 tokens es suficiente para frases de opinion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la particion de test hold-out (20%, estratificada, random_state=42), metrica macro F1:

| Modelo | 3 semillas (media ± desviacion tipica) | Checkpoint publicado (semilla 42) |
|---|---|---|
| TF-IDF, entrenamiento completo (linea base del repositorio) | 0,673 | 0,673 |
| mmBERT fine-tuned | 0,647 ± 0,004 | 0,642 |
| Ensemble mmBERT + TF-IDF | 0,690 ± 0,003 | 0,689 |

Otros datos de rendimiento declarados:

| Medida | Valor |
|---|---|
| Mensaje de bootstrap emparejado (1000 remuestreos) | Intervalo de confianza al 95% de ensemble menos TF-IDF por encima de cero en las 3 semillas |
| Latencia TF-IDF (CPU, 4 hilos) | ~0,7 ms por texto |
| Latencia mmBERT (CPU, 4 hilos) | ~37,5 ms por texto |
| Tiempo de entrenamiento | 3-5 minutos por ejecucion en RTX 3060 Ti 8 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas; no aplican a un modelo de clasificacion. Tampoco se publican comparaciones contra otros clasificadores de sentimiento en roman urdu.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint almacena 307,5 millones de parametros en fp16 (unos 0,62 GB de pesos) mas estado de activaciones y del tokenizer; el repositorio completo ocupa 0,7 GB. No se indica una cifra exacta de VRAM de inferencia en la informacion disponible.
- GPU recomendadas: la referencia del autor para entrenamiento es una RTX 3060 Ti de 8 GB, con embeddings congelados para que el proceso cupiera en esa memoria. Para inferencia en GPU, cualquier GPU consumer con 8 GB o mas es suficiente en fp16; no hay datos de latencia en GPU, solo en CPU.
- Cabe en GPU consumer: si, con 8 GB o mas en fp16 (la memoria de entrenamiento documentada es de 8 GB con embeddings congelados).
- Opciones de despliegue: no se documenta un servidor optimizado en el repositorio. El flujo de referencia es predict.py sobre los artefactos model.safetensors, tfidf.joblib y ensemble.json; para el componente transformer puede cargarse con transformers en PyTorch o convertirse a ONNX para inferencia en CPU. No hay formato GGUF ni integracion declarada con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: en CPU con 4 hilos, ~0,7 ms por texto para TF-IDF y ~37,5 ms por texto para mmBERT, dominando el transformer el coste del ensemble. No se publican medidas de throughput ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro F1, mismo split) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ensemble mmBERT + TF-IDF (este) | 307.532.547 (mmBERT) + artefacto TF-IDF | 128 tokens de entrenamiento | 0,690 ± 0,003 | MIT | Hugging Face (ProximaAI/roman-urdu-sentiment-mmbert-uci20k) |
| mmBERT-base fine-tuned (mismo repo, sin ensemble) | 307.532.547 | 128 tokens de entrenamiento | 0,647 ± 0,004 | MIT (hereda la del fine-tune) | Mismo repositorio |
| TF-IDF + regresion logistica (linea base del repo) | No aplica (modelo clasico) | No aplica (bolsa de n-gramas) | 0,673 | No indicada para el artefacto joblib; datos de origen CC BY 4.0 | Mismo repositorio |
| Otros clasificadores de sentimiento en roman urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos externos comparables en la informacion proporcionada; la comparativa se limita a los tres componentes evaluados por el propio autor.

## Limitaciones y advertencias

- Dominio unico: los datos proceden de un dataset publico de comentarios de redes sociales y resenas (UCI Roman Urdu Data Set), por lo que la generalizacion a otros dominios (texto juridico, tecnico, titulares) no esta validada.
- Ruido en las etiquetas: el autor advierte de que las etiquetas contienen ruido; la desviacion tipica de 0,003-0,004 observada entre semillas no recoge la incertidumbre por errores de anotacion.
- Sentimientos mixtos: las frases con sentimiento mixto siguen siendo dificiles, segun la propia model card.
- Cobertura linguistica: no se ha evaluado texto en ingles ni en escritura urdu en caracteres arabes; su comportamiento fuera del urdu romanizado es desconocido y no deberia asumirse.
- Longitud: el entrenamiento se limita a 128 tokens; los textos largos se truncan y las senales de sentimiento al final del texto pueden perderse.
- Desequilibrio de componentes: el ensemble pondera el 80% al TF-IDF, por lo que la contribucion del transformer es marginal (0,017 de macro F1 sobre el TF-IDF aislado) y la calidad depende en gran medida de la regresion logistica sobre n-gramas.
- Artefacto no portable: la prediccion correcta requiere cargar conjuntamente model.safetensors, tfidf.joblib y ensemble.json; usar solo el transformer sin la ponderacion documentada degrada el resultado a 0,647-0,642.
- Licencia: el checkpoint se publica con MIT, pero los datos de origen son CC BY 4.0, con obligacion de atribucion en los derivados; el estado de licencia del artefacto joblib TF-IDF no se explicita en la informacion disponible.
- Adopcion: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia externa de uso en produccion ni de validacion independiente.
- No es un modelo generativo: no debe emplearse para tareas de generacion, razonamiento ni extraccion estructurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProximaAI/roman-urdu-sentiment-mmbert-uci20k
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Codigo, limpieza de datos y particiones: https://github.com/Junaidjameel773/roman-urdu-sentiment
- Dataset de origen (UCI Machine Learning Repository, Roman Urdu Data Set; RUSAD, CC BY 4.0): no se proporciona URL especifica en la informacion disponible, situado en https://archive.ics.uci.edu/
- Paper, blog o demo adicionales: no disponibles
