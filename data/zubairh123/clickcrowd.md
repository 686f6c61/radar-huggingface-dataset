# zubairH123/clickcrowd

## Resumen
ClickCrowd es un modelo de clasificación de texto desarrollado por Zubair Hussain (para Sightline) que estima qué titular o etiqueta de título recibe más clics entre dos opciones escritas para la misma página. Se basa en DistilBERT (recortado a las cuatro primeras capas de las seis originales) y cuenta con 52,8 millones de parámetros, con un tamaño de repositorio de 0,3 GB. El modelo resuelve la predicción comparativa de CTR (click-through rate) y el ranking de titulares, un problema con aplicaciones directas en SEO, optimización de titulares y pruebas A/B.

Su relevancia actual radica en que está entrenado con datos de clics observados en pruebas aleatorizadas reales: 45.810 titulares procedentes de 10.846 experimentos A/B del Archivo de Investigación de Upworthy (entre enero de 2013 y abril de 2015), mostrados 168,6 millones de veces y con 2,26 millones de clics registrados. Además, el autor publica una versión cuantizada en ONNX (53 MB) ejecutable en navegador mediante ONNX Runtime Web. Su limitación principal es el dominio: está entrenado solo con datos de medios de comunicación estadounidenses y únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder; DistilBERT con las 4 primeras capas de las 6 originales, con cabeza de clasificación (`AutoModelForSequenceClassification`) |
| Parametros totales | 52.778.497 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de uso de la model card trunca a `max_length=64` tokens |
| Tipos de cuantizacion | Cuantización ONNX publicada (`onnx/model_quantized.onnx`, copia de 53 MB); no se detallan más esquemas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento
ClickCrowd parte de `distilbert/distilbert-base-uncased` y conserva únicamente las cuatro primeras capas de las seis del modelo base, sobre las que se añade una cabeza de clasificación de una única salida logarítmica. La salida no es una probabilidad absoluta de clic, sino un logaritmo de la tasa de clics relativa a los rivales dentro del mismo experimento, por lo que solo tiene sentido comparar titulares escritos para la misma página.

El entrenamiento utilizó 45.810 titulares de 10.846 experimentos, mostrados 168,6 millones de veces y con 2,26 millones de clics totales. La función de pérdida es la verosimilitud exacta de los clics observados dentro de cada experimento. Se probaron tres tasas de aprendizaje durante cuatro épocas cada una; la menor pérdida de validación se obtuvo con tasa `2e-5` tras la época 2. El entrenamiento se realizó en una GPU gratuita de Kaggle, con unos tres minutos por tasa de aprendizaje. Para evitar fugas de información, se eliminaron todos los experimentos de entrenamiento que compartían algún titular con el conjunto de test. El autor recomienda además aplicar una corrección de calibración: multiplicar las puntuaciones por 0,85, ya que una ganancia predicha del 10 % se correspondió en pruebas no vistas con aproximadamente un 8,5 %.

## Capacidades
- Comparación de titulares y predicción comparativa de CTR entre dos opciones de la misma página.
- Ranking de titulares dentro de un grupo (learning to rank) a partir de las puntuaciones de la salida.
- Estimación de la brecha esperada de clics entre dos titulares mediante la exponencial de la diferencia de logits.
- Evaluación de titulares para pruebas A/B aleatorizadas y toma de decisiones sobre qué variante lanzar primero.
- Ejecución en navegador mediante ONNX Runtime Web con el modelo cuantizado (`onnx/model_quantized.onnx`).
- Salida calibrable: las puntuaciones multiplicadas por 0,85 aproximan el efecto esperado en clics.
- Procesamiento rápido de lotes de hasta 64 tokens por titular, compatible con `transformers` y ONNX.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso
- **Optimización de titulares SEO:** el modelo puntúa dos variantes del título de una misma página y permite elegir la que, según los datos de Upworthy, históricamente recibió más clics, lo que resulta útil como señal previa a una prueba A/B.
- **Priorización de pruebas A/B de titulares:** en lugar de lanzar experimentos a ciegas, se puede usar ClickCrowd para ordenar las variantes por brecha esperada y reservar el tráfico de experimentación para las diferencias más prometedoras.
- **Redacción asistida de titulares en editores de contenido:** integrar el modelo en una interfaz web mediante la versión ONNX en navegador y mostrar al redactor si un titular es probablemente peor o mejor que otro propuesto para la misma página.
- **Control de calidad editorial:** comparar el titular propuesto por un periodista frente a la primera versión y señalar automáticamente cuál de las dos tiene mayor probabilidad de clics, sin necesidad de infraestructura de servidor dada la copia ONNX de 53 MB.
- **Investigación en predicción de CTR:** reutilizar las puntuaciones para reproducir el análisis del archivo Upworthy o entrenar modelos derivados de ranking de titulares con las puntuaciones como característica.
- **Auditorías internas de redacción clickbait:** como el autor advierte que el modelo puede preferir titulares clickbait, se puede usar en tareas de detección y corrección de titulares que predican más de lo que el contenido sostiene, comparando el titular final con una versión sobria.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` y en la model card, evaluados una única vez sobre 2.674 experimentos no vistos (11.404 titulares). La exactitud de pares mide la frecuencia con la que el modelo elige el titular mejor entre dos del mismo experimento, considerando los 6.193 pares con un ganador claro (|z| > 1,96).

| Método | Exactitud de pares | Rango del 95 % | Clics extra al elegir su opción |
|---|---:|---:|---:|
| ClickCrowd | 76,5 % | 75,1 a 77,9 % | +14,4 % |
| ClickCrowd, copia en navegador | 76,5 % | 75,0 a 77,8 % | +14,4 % |
| Conteo simple de palabras (TF-IDF y ridge) | 65,9 % | 64,2 a 67,4 % | +8,7 % |
| Siempre el titular más largo | 55,1 % | 53,4 a 56,7 % | +2,1 % |
| Lanzamiento de moneda | 50,0 % | — | 0 % |

El autor indica que una elección perfecta habría conseguido +35,2 %, aunque parte de esa cifra es fruto del azar en las tasas medidas. Para los pares sin ganador claro, la tabla publicada sobre 607 experimentos de validación con las puntuaciones sin calibrar muestra lo siguiente:

| Brecha predicha (bruta) | Frecuencia con la que el ganador predicho tuvo más clics |
|---|---:|
| Menos del 5 % | 50 % |
| 5 a 10 % | 57 % |
| 10 a 15 % | 60 % |
| 15 a 20 % | 67 % |
| 20 a 30 % | 75 % |
| Más del 30 % | 84 % |

Por esta razón, la demo del autor considera un empate cuando la brecha predicha es inferior al 10 %.

## Requisitos de hardware
- Inferencia en CPU o GPU de gama baja: con 52,8 millones de parámetros y un repositorio de 0,3 GB, el modelo cabe en cualquier GPU de consumo actual y en la mayoría de CPU modernas.
- Copia cuantizada para navegador: 53 MB en ONNX, ejecutable en el cliente con ONNX Runtime Web, sin servidor.
- GPU recomendadas: no requiere GPU dedicada; el propio autor entrenó el modelo en una GPU gratuita de Kaggle con unos tres minutos por tasa de aprendizaje, lo que indica que la inferencia es muy rápida en hardware modesto.
- Opciones de despliegue: `transformers` (con `AutoModelForSequenceClassification` y `AutoTokenizer`), `onnxruntime-web` en navegador y, por los tags del Hub, `text-embeddings-inference` y `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada; no se publican cifras de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tarea | Licencia | Disponibilidad comprobada |
|---|---:|---|---|---|---|
| ClickCrowd | 52,8 M | No disponible | Comparación de CTR y ranking de titulares | Apache 2.0 | Hub, ONNX para navegador, demo en Spaces |
| DistilBERT base uncased (modelo base) | 66,9 M (no confirmado en la información disponible) | No disponible | Clasificación y representaciones generales | Apache 2.0 | Hub |
| TF-IDF + ridge (línea base del autor) | No aplicable | No aplicable | Conteo de palabras para predicción de clics | No disponible | Reproducible localmente |
| Heurística de longitud | No aplicable | No aplicable | Elige el titular más largo | No disponible | Sin dependencias |

No se dispone de resultados de modelos comparables de terceros especializados en predicción de CTR en la información proporcionada; las únicas comparaciones publicadas por el autor son con TF-IDF más ridge y con la heurística de longitud.

## Limitaciones y advertencias
- **Sesgo de dominio:** entrenado exclusivamente con datos de Upworthy, un medio de noticias estadounidense, entre enero de 2013 y abril de 2015. No se ha probado en resultados de Google ni en páginas de comercio, servicios o negocios locales.
- **No conoce la búsqueda:** no puede juzgar si un titular responde a una consulta concreta del usuario. Es una señal de clics, no de relevancia para buscadores.
- **Titulares atípicos puntúan alto:** el autor documenta que el modelo puntúa «Untitled Document» por encima de «How to fix a slow website». Solo se deben introducir titulares realistas.
- **Preferencia por clickbait:** como el clickbait obtenía clics en los datos, el modelo puede preferir titulares engañosos; hay que mantener el titular fiel al contenido de la página.
- **Solo inglés:** no soporta otros idiomas.
- **Sensibilidad a la brecha:** en pares sin ganador claro, la exactitud cae al 50 % cuando la brecha bruta es inferior al 5 %, por lo que cualquier decisión debe basarse en brechas superiores al 10 %.
- **Calibración necesaria:** las puntuaciones brutas exageran; se recomienda multiplicar por 0,85 antes de interpretar las diferencias como tasas de clics.
- **Un único puntaje carece de sentido:** solo tiene valor la comparación entre dos o más titulares escritos para la misma página.
- **Datos externos y ajenos:** el modelo no está conectado a Google ni a Search Console y ninguno de sus datos procede de Google.
- **Licencia:** Apache 2.0, la misma que DistilBERT, sin restricciones de uso comercial documentadas. Los datos originales del archivo Upworthy se distribuyen bajo CC BY 4.0 y se requiere la atribución correspondiente al hablar de su uso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zubairH123/clickcrowd
- Demostración en Hugging Face Spaces: https://huggingface.co/spaces/zubairH123/clickcrowd
- Conjunto de datos: https://huggingface.co/datasets/zubairH123/clickcrowd-50m
- Código y tests en GitHub: https://github.com/Zubair-hussain/clickcrowd
- Ejemplo de puntuación en navegador (`src/score.ts`): https://github.com/Zubair-hussain/clickcrowd/blob/main/src/score.ts
- Vídeo de demostración (51 segundos): https://zubair-hussain.github.io/clickcrowd/video/
- Cuaderno de entrenamiento en Kaggle: https://www.kaggle.com/code/zubairhussain786/clickcrowd-title-click-model-training
- Cuaderno de evaluación final y exportación a navegador: https://www.kaggle.com/code/zubairhussain786/clickcrowd-final-test-and-browser-export
- Sitio del autor: https://zubairhussain.xyz
- Sitio de Sightline: https://sightaud.com
- Archivo de Investigación de Upworthy (artículo en Scientific Data): https://doi.org/10.1038/s41597-021-00934-7
