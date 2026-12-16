# saa938/presonance-italian-emotion-v1

## Resumen

Presonance Italian emotion encoder es un modelo de clasificacion multietiqueta de emociones en texto de redes sociales en italiano, publicado por el usuario saa938 bajo el identificador `saa938/presonance-italian-emotion-v1`. A diferencia de los habituales transformers de sentence-transformers, no se trata de una red neuronal profunda: el autor describe un pipeline de caracteristicas TF-IDF a nivel de palabra y caracter combinado con diez cabezas de regresion logistica independientes, una por emocion (anger, anticipation, disgust, fear, joy, love, neutral, sadness, surprise y trust). El modelo devuelve diez probabilidades independientes, no una unica etiqueta, y se carga a traves de la libreria `sentence-transformers` con un modulo personalizado incluido en el repositorio.

El modelo se entreno sobre el conjunto EMit (Categorical Emotion Detection in Italian Social Media, EVALITA 2023), usando 4.794 filas del split oficial de entrenamiento de 5.966 filas y reservando 1.172 filas para desarrollo mediante una particion agrupada por texto normalizado. El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, lo que indica que es un artefacto de investigacion reciente y sin adopcion publica. Su relevancia es acotada: sirve como referencia reproducible de un clasificador lexical ligero para emociones en italiano, no como un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (palabra y caracter) + 10 cabezas de regresion logistica |
| Parametros totales | no disponible (pesos numericos de regresion logistica, no red neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de palabras, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (no procede para regresion logistica) |
| Idiomas soportados | italiano (it) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (archivo de pesos numericos, IDF y hashes SHA-256 de caracteristicas; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo no emplea un transformer ni una red neuronal profunda. Segun la model card, extrae caracteristicas TF-IDF de palabras y caracteres, almacena los pesos numericos, las frecuencias inversas de documento (IDF) y los identificadores SHA-256 de las caracteristicas, y aplica diez cabezas de regresion logistica independientes, una por cada emocion del conjunto EMit. El archivo no contiene registros del corpus, solo parametros lexicos supervisados. La carga se realiza con `SentenceTransformer` habilitando el modulo personalizado incluido, cuyo codigo fuente el autor recomienda revisar antes de usar.

El entrenamiento uso 4.794 filas del split oficial de entrenamiento de EMit (5.966 filas en total). Una particion agrupada por texto normalizado reservo 1.172 filas para desarrollo. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, lo cual es coherente con un clasificador supervisado clasico. El autor indica que debe declararse el entrenamiento especifico de la tarea sobre `EmitClassification`.

## Capacidades

- Clasificacion multietiqueta de emociones en texto italiano de redes sociales, con diez salidas independientes: anger, anticipation, disgust, fear, joy, love, neutral, sadness, surprise y trust.
- Entrada de cadenas crudas sin prompts ni normalizacion de embeddings, segun la model card.
- Integracion con la libreria `sentence-transformers` mediante un modulo personalizado.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al italiano; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Moderacion de comentarios en redes sociales en italiano: el modelo asigna probabilidades independientes a emociones como anger, disgust o fear, lo que permite activar alertas cuando la probabilidad de emociones negativas supera un umbral configurable en un pipeline de moderacion.
- Analisis de sentimiento y clima emocional en encuestas abiertas o resenas: al devolver diez probabilidades por texto, se pueden agregar por lote para obtener distribuciones emocionales de un corpus sin necesidad de etiquetar manualmente.
- Monitorizacion de marca en italiano: clasificar menciones publicas en redes para detectar picos de emociones negativas (anger, disgust, fear) frente a positivas (joy, love, trust) y priorizar la respuesta del equipo de comunicacion.
- Etiquetado asistido para construir datasets: usar las probabilidades como preetiquetas en un flujo de anotacion humana, reduciendo el coste de clasificar grandes volumenes de texto italiano antes de una revision manual.
- Investigacion en psicologia computacional o linguistica: analizar la coocurrencia de emociones en corpus italianos de redes sociales, aprovechando que las diez salidas son independientes y no mutuamente excluyentes.
- Filtrado previo en pipelines de atencion al cliente: detectar mensajes con alta probabilidad de anger o sadness para enrutarlos a agentes humanos o a colas prioritarias, dado el bajo coste computacional del clasificador lexical.
- Baseline reproducible en evaluacion de modelos: servir como referencia ligera frente a clasificadores neuronales en tareas de deteccion de emociones en italiano, con metricas publicadas por el autor.

## Benchmarks y rendimiento

La model card reporta resultados de diez sondas nativas MTEB de cinco vecinos:

| Metrica | Valor |
|---|---|
| Exact label-set accuracy en desarrollo agrupado | 35,91 % |
| Exact label-set accuracy en test in-domain (1.000 filas) | 28,48 % |

El autor indica que las sondas oficiales muestrearon el soporte del split de entrenamiento original completo. De las filas de test, 105 coincidian con textos normalizados del split de entrenamiento original y 85 con textos normalizados usados para ajustar el encoder. El split out-of-domain fue excluido. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; al tratarse de TF-IDF mas regresion logistica, la inferencia se ejecuta en CPU con consumo de memoria del orden de megabytes, aunque el tamano exacto del repositorio figura como 0,0 GB y no se detalla.
- GPU recomendadas: no se requiere GPU; el modelo puede ejecutarse en CPU en cualquier maquina moderna.
- Cabe en cualquier GPU consumer, aunque no es necesario usarla.
- Opciones de despliegue: carga mediante `sentence-transformers` en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del pipeline cabe esperar latencias de milisegundos por lote en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Presonance Italian emotion encoder (este modelo) | no disponible (TF-IDF + regresion logistica) | no aplica | 35,91 % exact label-set en desarrollo; 28,48 % en test in-domain | CC BY-SA 4.0 | Hugging Face, 0 descargas |
| Clasificadores neuronales italianos de emociones basados en BERT (p. ej. UmBERTo o Italian BERT fine-tuned en EMit) | cientos de millones | 512 tokens tipicos | no disponible en la informacion proporcionada | variable segun modelo base | Hugging Face |
| Modelos multilingues de sentence-transformers (p. ej. paraphrase-multilingual-MiniLM) | decenas de millones | 128-512 tokens | no disponible en la informacion proporcionada | Apache 2.0 o similar | Hugging Face |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de los modelos alternativos no se han verificado en esta consulta.

## Limitaciones y advertencias

- El rendimiento reportado es bajo en terminos absolutos: 28,48 % de exact label-set accuracy en test in-domain, lo que limita su uso en produccion sin validacion adicional.
- El autor advierte de solapamiento entre el test y los datos de entrenamiento (105 filas coincidentes con el split original y 85 con textos usados para ajustar el encoder), lo que puede inflar las metricas.
- El split out-of-domain fue excluido de la evaluacion, por lo que no hay datos de generalizacion fuera de dominio.
- Modelo restringido al italiano; no se declara soporte para otros idiomas.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual: los derivados deben publicarse bajo la misma licencia, lo que puede condicionar su uso comercial en productos propietarios.
- Al ser un clasificador lexical, no captura contexto sintactico ni semantico profundo; el rendimiento dependera de la coincidencia de vocabulario con el corpus de entrenamiento.
- El modulo personalizado debe revisarse antes de cargarlo, segun indica el propio autor, por lo que hay que auditar su codigo fuente antes de ejecutarlo en produccion.
- No se declaran sesgos especificos, pero el entrenamiento sobre redes sociales italianas puede heredar sesgos del corpus EMit.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion emocional.
- El repositorio tiene cero descargas y likes, sin evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-italian-emotion-v1
- Dataset EMit (version fijada): https://huggingface.co/datasets/MattiaSangermano/emit/tree/b0ceff2da0ca463d5c8c97a4e1c6e40545a1c3a6
- Proyecto original EMit: https://github.com/oaraque/emit
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
