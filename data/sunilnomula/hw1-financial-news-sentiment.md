# sunilnomula/HW1-financial-news-sentiment

## Resumen

HW1-financial-news-sentiment es un artefacto de analisis de sentimiento financiero publicado en Hugging Face por el usuario sunilnomula. No se trata de un modelo de lenguaje neuronal ni de un transformer: es un trabajo academico (aparentemente una tarea de asignatura, "Homework 1") que compara cuatro enfoques de analisis de sentimiento basados en lexicones sobre titulares de noticias financieras, con el objetivo de predecir el signo del rendimiento bursatil del dia siguiente. El repositorio contiene el cuaderno de trabajo, las predicciones generadas y las tablas comparativas, no pesos de un modelo entrenado.

El problema que aborda es acotado y bien definido: dada una coleccion de titulares etiquetados con `1` si la accion subio al dia siguiente y `-1` si bajo, determinar si un enfoque lexico simple puede superar a una herramienta generica de sentimiento. El conjunto de datos consta de 84.643 titulares de entrenamiento, 4.811 de test y 2.397 reservados para una comprobacion final de inferencia. No hay arquitectura neuronal, ni parametros, ni ventana de contexto en el sentido habitual de un LLM; la relevancia es metodologica y educativa, no de produccion.

El resultado principal es que un lexicón personalizado con umbral de confianza 0,75 alcanza un 68,00 % de precision en el conjunto de inferencia, frente al 61,93 % de la linea base VADER, a costa de una recall del 2,31 % (solo 50 titulares marcados como positivos). Es, por tanto, un ejemplo de compromiso precision-recall en clasificacion de senal financiera, no un modelo desplegable como servicio de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en lexicones y reglas (TextBlob, VADER, Loughran-McDonald y lexicón personalizado); sin red neuronal |
| Parametros totales | no disponible (no aplica: no hay pesos entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa titulares individuales, no secuencias largas) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (los lexicones empleados son de ingles; el dataset son titulares en ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el repositorio contiene `.ipynb`, `.csv` y `README.md`, sin safetensors ni GGUF |

## Arquitectura y entrenamiento

No existe entrenamiento de pesos. El pipeline consiste en preprocesamiento de texto y puntuacion por lexicón. El preprocesamiento incluye conversion a minusculas (para que "Beats" y "beats" coincidan con el lexicón), eliminacion de puntuacion y etiquetas tipo HTML, eliminacion de frases de relleno habituales en cables de noticias, conservacion deliberada de negaciones ("not", "never") para no invertir el significado, y eliminacion del ticker de la propia empresa para evitar fuga de identificador.

Se comparan cuatro estrategias: TextBlob (generica), VADER con terminos financieros anadidos, el lexicón Loughran-McDonald (especifico de finanzas) y un lexicón personalizado con frases como "beats estimates", "raises guidance", "misses estimates", "cuts guidance", "profit warning" y "weak demand", con manejo basico de negacion ("not weak demand" no se puntua como negativo). La innovacion tecnica es la calibracion de un umbral de confianza (0,75) para priorizar precision sobre recall, no una innovacion de arquitectura.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre titulares financieros en ingles, orientada a la direccion del rendimiento del dia siguiente.
- Puntuacion por lexicón con deteccion de negaciones simples.
- Comparacion controlada de cuatro metodos de sentimiento sobre el mismo corpus y las mismas etiquetas.
- Generacion de ficheros de predicciones (`sentiment_predictions.csv`) y de comparativa (`model_comparison.csv`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues demostradas.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Investigacion academica y docencia: sirve como referencia reproducible para comparar lexicones de sentimiento financiero con una linea base VADER sobre un corpus etiquetado de 84.643 titulares.
- Filtro de alta precision en alertas de mercado: con umbral 0,75, el sistema solo emite senal positiva cuando esta muy seguro (68 % de precision), util para generar un numero reducido de alertas de alta confianza en lugar de una cobertura amplia.
- Analisis exploratorio de noticias: permite etiquetar rapidamente titulares con reglas transparentes y auditables, sin dependencia de infraestructura de GPU.
- Comparacion de lexicones en un pipeline NLP: util para decidir si merece la pena pasar de VADER a Loughran-McDonald o a un lexicón propio antes de invertir en un modelo supervisado.
- Ensenanza de evaluacion precision-recall: el caso ilustra de forma cuantitativa el coste en recall (2,31 %) de subir el umbral de confianza en una tarea financiera desbalanceada.
- Prototipado de senal previa a modelos neuronales: como baseline barato y explicable antes de entrenar un transformer financiero (FinBERT u similares).

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (4.811 titulares) y el de inferencia (2.397 titulares):

| Modelo | Precision test (positivo) | Precision inferencia (positivo) |
|---|---|---|
| TextBlob | 50,33 % | 61,69 % |
| VADER | 51,05 % | 61,93 % |
| Loughran-McDonald | 51,25 % | 61,93 % |
| Lexicón personalizado (umbral 0) | 51,37 % | 61,89 % |
| Lexicón personalizado (umbral 0,75) | 54,05 % | 68,00 % |

Recall del lexicón personalizado con umbral 0,75 en inferencia: 2,31 % (50 titulares marcados como positivos sobre el total del conjunto). No se publican F1, exactitud global ni AUC.

## Requisitos de hardware

- No requiere GPU: la inferencia es CPU pura sobre reglas y listas de palabras.
- VRAM estimada: 0 GB; el repositorio ocupa 0,1 GB, principalmente cuadernos y CSV.
- GPU recomendadas: ninguna; cualquier CPU convencional es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos sin acelerador.
- Despliegue: ejecucion del cuaderno Jupyter o reimplementacion del lexicón en Python puro; no aplica vLLM, llama.cpp, Ollama ni TGI al no haber pesos de modelo.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del metodo, el coste dominante es el preprocesamiento de texto por titular, no el calculo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HW1-financial-news-sentiment | Lexicón + reglas | no aplica | no aplica | 68,00 % (inferencia, umbral 0,75) | no disponible | Hugging Face |
| VADER | Lexicón generico | no aplica | no aplica | 61,93 % (inferencia, linea base) | MIT (segun su proyecto original) | pip / GitHub |
| Loughran-McDonald | Lexicón financiero | no aplica | no aplica | 61,93 % (inferencia) | academica, requiere cita | publicacion y listas de palabras |
| TextBlob | Lexicón generico | no aplica | no aplica | 61,69 % (inferencia) | MIT (segun su proyecto original) | pip |

No se dispone de comparacion con modelos neuronales financieros (FinBERT y similares) en la informacion proporcionada.

## Limitaciones y advertencias

- Recall muy bajo: con umbral 0,75 solo se marcan 50 titulares positivos de 2.397 (2,31 %), por lo que el sistema pierde la gran mayoria de senales positivas reales.
- Precision moderada incluso en el mejor caso (68,00 %), insuficiente como unica senal para decisiones de inversion.
- Evaluacion limitada a titulares en ingles y a un unico dataset academico; no hay validacion externa ni temporal (train/test split no descrito en detalle).
- Riesgo de sobreajuste del umbral al conjunto de inferencia: el 0,75 se elige tras observar resultados, sin protocolo de validacion cruzada documentado.
- Dependencia de lexicones: no capta ironia, contexto discursivo, lenguaje figurado ni relaciones entre titulares.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de reutilizar el codigo o los datos.
- No es un modelo desplegable como servicio: no hay pesos, API ni pipeline declarado en Hugging Face.
- Posible fuga de informacion si se reutiliza el dataset: las etiquetas derivan del rendimiento del dia siguiente, lo que limita su uso en backtesting sin control temporal estricto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sunilnomula/HW1-financial-news-sentiment
- Ficheros del proyecto citados en la model card: `Homework1_Financial_News_Sentiment.ipynb`, `sentiment_predictions.csv`, `model_comparison.csv`, `README.md`
- No se han encontrado en la informacion proporcionada enlaces a paper, blog, repositorio de codigo ni demo adicionales.
