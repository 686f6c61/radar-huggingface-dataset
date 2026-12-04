# viktorlubeck/swedish-grammar-modernbert

## Resumen

Swedish grammar ModernBERT es un modelo encoder derivado de AI-Sweden-Models/ModernBERT-base, afinado por viktorlubeck para asignar una puntuacion continua de gramaticalidad en sueco. No genera texto ni responde instrucciones: recibe una frase y devuelve un unico logit que, tras aplicar sigmoid, se interpreta como una puntuacion entre 0 y 1, donde valores altos indican mayor parecido con sueco gramaticalmente correcto. Se desarrollo en el marco del assignment Swedish Grammaticality Scoring de AI Sweden.

El modelo cuenta con 149.605.633 parametros y una ventana maxima de 128 tokens. La cabeza de vocabulario del encoder original se sustituye por una salida de regresion unica y se afinan todos los pesos, incluida la cabeza compartida. La supervision proviene de 2.200 pares de frases original/editada adaptados de UD Swedish-Talbanken r2.17, con 220 pares adicionales de otros documentos para seleccionar el checkpoint.

Su interes practico es acotado pero concreto: sirve como componente de ranking y filtrado en pipelines de correccion gramatical, control de calidad de corpus suecos o generacion de datos sinteticos. Las puntuaciones no son probabilidades calibradas y el propio autor advierte que estan pensadas para ordenar, no para decidir. La licencia Apache 2.0 y el tamano contenido del checkpoint (0,3 GB) facilitan su despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base adaptado a regresion) |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenamiento FP32, almacenamiento FP16, inferencia FP32) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base de AI Sweden, un encoder transformer con atencion de tipo SDPA (scaled dot-product attention) y pooling de media enmascarada. La cabeza de clasificacion se reemplaza por una capa lineal de salida unica, inicializada con pesos normales de desviacion estandar 0,001 y sesgo cero, que produce un logit transformado con sigmoid. Se afinan todos los parametros, incluida la cabeza compartida de prediccion.

El entrenamiento usa MSE como funcion de perdida, optimizador AdamW con learning rate 2e-5, weight decay 0,01, recorte de norma de gradiente 1,0, batch de 16, 2 epocas, semilla 42 y precision FP32 con almacenamiento FP16. La supervision son 2.200 pares de frases original/editada derivados de UD Swedish-Talbanken r2.17, con puntuaciones objetivo dependientes de la gravedad del error y de la longitud de la frase; 220 pares de documentos separados se reservan para seleccionar el checkpoint segun la correlacion de Spearman de validacion. No se reporta RLHF ni DPO, al tratarse de una tarea de regresion supervisada.

## Capacidades

- Puntuacion de gramaticalidad en sueco en escala continua 0-1 (un unico logit con sigmoid).
- Ranking de frases por correccion gramatical, util para seleccionar candidatos en generacion o traduccion.
- Deteccion de errores morfologicos y de concordancia (por ejemplo, "en nytt bord" frente a "ett nytt bord").
- Deteccion de errores de orden sintactico (por ejemplo, "I morgon vi ska" frente a "I morgon ska vi").
- Procesamiento por ventanas de textos largos mediante el script del repositorio, que divide en fragmentos no solapados y agrega por numero de tokens de contenido.
- Inferencia en CPU con throughput reportado de 681 muestras por minuto en un Intel Xeon Platinum 8573C con seis hilos.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Control de calidad de corpus suecos: puntuar cada frase de un corpus antes de entrenar un modelo generativo, descartando o marcando las que caigan por debajo de un umbral y reduciendo ruido en los datos de preentrenamiento.
- Filtrado en pipelines de traduccion automatica: generar varias hipotesis en sueco y usar la puntuacion como criterio de reordenacion (reranking), aprovechando la precision de ranking por pares del 98,64 % en el conjunto sintetico.
- Generacion de datos sinteticos de errores gramaticales: combinar frases correctas con versiones corruptas y usar el modelo como verificador para conservar solo pares con separacion clara de puntuacion.
- Herramientas de escritura asistida para sueco: integrar el score como senal de alerta en editores o correctores, mostrando avisos cuando una frase baja de un umbral configurable.
- Evaluacion de sistemas de correccion gramatical (GEC): usar la puntuacion como metrica automatica complementaria en pruebas de regresion de un sistema GEC sueco, dada su rapidez en CPU.
- Investigacion linguistica y pedagogica: medir de forma cuantitativa el grado de desviacion de construcciones concretas frente a la norma, siempre como herramienta exploratoria y no para calificar a personas.
- Prefiltrado en anotacion humana: ordenar por puntuacion las frases de un lote para que los anotadores revisen primero las mas sospechosas, reduciendo coste de revision.

## Benchmarks y rendimiento

Conjunto publico de test inicial (120 ejemplos, Intel Xeon Platinum 8573C, seis hilos):

| Sistema | Spearman | ROC-AUC | MAE | Muestras/min |
|---|---:|---:|---:|---:|
| ModernBERT-large congelado + SVR | 0,528 | 0,783 | 0,221 | 376 |
| ModernBERT-base afinado (este modelo) | 0,665 | 0,843 | 0,177 | 681 |

Conjunto de validacion sintetico:

| Metrica | Resultado |
|---|---:|
| Spearman | 0,859 |
| ROC-AUC | 0,974 |
| MAE | 0,087 |
| Precision de ranking por pares | 98,64 % |

Ejemplos de prediccion publicados:

| Texto | Puntuacion |
|---|---:|
| Hon köpte ett nytt bord i går. | 0,932 |
| Hon köpte en nytt bord i går. | 0,270 |
| Hon köpa en nytt bord i går. | 0,167 |
| I morgon ska vi träffa vår handledare. | 0,942 |
| I morgon vi ska träffa vår handledare. | 0,388 |

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 600 MB de VRAM o RAM para los pesos (149,6 M de parametros a 4 bytes), mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer y en CPU.
- Almacenamiento FP16: unos 300 MB, coherente con el tamano del repo (0,3 GB).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente. En servidor, A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Despliegue: transformers con `AutoModelForSequenceClassification`, text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`), y exportacion a ONNX o cuantizacion a int8 mediante herramientas estandar si se necesita mayor throughput.
- Latencia y throughput: 681 muestras/min en CPU Xeon Platinum 8573C con seis hilos (incluye arranque de proceso, carga del checkpoint y E/S de ficheros, excluyendo descargas). En GPU la latencia por lote sera del orden de milisegundos, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| viktorlubeck/swedish-grammar-modernbert | 149,6 M | 128 | Regresion de gramaticalidad (sv) | Apache 2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | no disponible en la informacion | no disponible en la informacion | Encoder base sueco (MLM) | Apache 2.0 | Hugging Face |
| ModernBERT-large congelado + SVR (referencia del autor) | no disponible en la informacion | no disponible en la informacion | Regresion de gramaticalidad (sv) | no disponible | Referencia interna del benchmark |

No se dispone de datos publicados de otros modelos especificos de gramaticalidad en sueco en la informacion proporcionada, por lo que la comparativa se limita a las alternativas citadas por el autor.

## Limitaciones y advertencias

- Supervision debil: los objetivos provienen de pares original/editado de prosa historica sueca, no de juicios humanos anotados de gramaticalidad.
- Las puntuaciones no son probabilidades calibradas; solo son validas para ranking relativo.
- Puede penalizar construcciones validas pero poco frecuentes: el optativo correcto "Länge leve kungen!" recibe 0,255.
- Puede pasar por alto errores concretos: la preposicion erronea en "Jag ser fram på att träffa dig" apenas se penaliza.
- Los errores aislados en textos largos se diluyen al agregar por ventanas, y los cortes de ventana pueden romper dependencias sintacticas.
- Generalizacion no validada a errores reales de aprendices y a sueco conversacional contemporaneo.
- Ventana maxima de 128 tokens, insuficiente para parrafos completos sin troceado.
- El conjunto de test publico es pequeno (120 ejemplos) y distinto del benchmark oculto de evaluacion.
- Uso previsto experimental: no debe emplearse para calificar a personas ni para decisiones con consecuencias.
- El dataset de entrenamiento adaptado se distribuye bajo CC BY-SA 4.0, con obligaciones de atribucion y compartir igual distintas de las del modelo (Apache 2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viktorlubeck/swedish-grammar-modernbert
- Repositorio GitHub: https://github.com/viktorlubeck/swedish-grammaticality-scoring
- Dataset de entrenamiento: https://huggingface.co/datasets/viktorlubeck/swedish-grammar-talbanken
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- UD Swedish-Talbanken r2.17: https://github.com/UniversalDependencies/UD_Swedish-Talbanken/tree/r2.17
