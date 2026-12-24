# saa938/presonance-persian-emotion-v1

## Resumen

Presonance Persian Emotion v1 es un clasificador de emociones para texto en persa (farsi) desarrollado por el usuario saa938. El modelo se presenta bajo la librería `sentence-transformers` con pipeline de `text-classification` y asigna a cada texto de entrada seis probabilidades de clase en el orden numérico del conjunto de datos (0 a 5). No es un modelo generativo basado en transformer preentrenado de gran escala: se trata de un codificador léxico que aplica normalización de letras persas, extrae características TF-IDF a nivel de palabra y carácter, y las pasa por un clasificador logístico congelado. La dimensión de salida es 6.

El interés de esta ficha reside en su naturaleza híbrida de "encoder léxico" más cabeza logística: no requiere GPU, puede ejecutarse en CPU y su peso real es mínimo. El entrenamiento se realizó sobre 4.422 de las 5.524 filas oficiales de entrenamiento de PersianTextEmotion.v2, con un holdout de 1.102 filas que no comparte grupos normalizados con el conjunto de ajuste. El autor reporta una accuracy local del 89,5800% sobre las 1.381 filas oficiales de test.

La relevancia actual es limitada pero concreta: cubre una tarea de clasificación emocional en persa con un artefacto ligero, reproducible y de licencia MIT, útil para prototipos o pipelines de bajo coste. Existen advertencias importantes sobre la definición de clases y sobre la exposición de datos de entrenamiento del benchmark, que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador léxico TF-IDF (palabra y carácter) con normalización de letras persas + clasificador logístico congelado |
| Parametros totales | No disponible (el repo ocupa 0.0 GB; contiene parámetros numéricos del clasificador y del IDF y identificadores SHA-256 de características, sin pesos de transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo léxico de bolsa de características, sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica / no disponible (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | Parámetros numéricos de clasificador e IDF más identificadores SHA-256 de características, empaquetados para `sentence-transformers` con `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo sigue un pipeline léxico en dos fases. Primero se normalizan las letras persas del texto de entrada; después se generan características TF-IDF sobre palabras y caracteres, que se indexan mediante identificadores SHA-256. Un clasificador logístico congelado convierte ese vector de características en seis probabilidades de clase, en el orden numérico del conjunto de datos original (0 a 5). La salida tiene dimensión 6 y se obtiene con el método `encode()` de `SentenceTransformer`, configurando `trust_remote_code=True` y pudiendo ejecutarse en CPU.

El entrenamiento se realizó sobre 4.422 de las 5.524 filas oficiales de entrenamiento de PersianTextEmotion.v2. El holdout agrupado normalizado contiene 1.102 filas y no comparte grupos normalizados con las filas de ajuste. No se emplean técnicas de RLHF, DPO ni decodificación especulativa, dado que no hay un modelo generativo implicado.

Un caveat relevante que el propio autor declara: la tarea original PersianTextEmotion utiliza el corpus fuente para v2, por lo que ambas tareas deben considerarse expuestas en comparaciones que excluyan datos de entrenamiento del modelo. Además, la model card upstream nombra la clase 3 como "disgust", mientras que la descripción de MTEB la lista como "love". Para reproducir el benchmark debe usarse la coordenada numérica, no la etiqueta textual. Diez textos de test coincidieron con un texto de entrenamiento tras la normalización; ninguno coincidió de forma exacta.

## Capacidades

- Clasificación de emociones en texto persa en seis clases numéricas (0 a 5).
- Salida de probabilidades por clase, no de etiquetas ilegibles ni de texto generado.
- Normalización de letras persas antes de la extracción de características.
- Extracción de características TF-IDF a nivel de palabra y de carácter.
- Ejecución en CPU con la librería `sentence-transformers` mediante `trust_remote_code=True`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe; está entrenado y pensado para persa.
- No genera texto, código, matemáticas ni visión.

## Casos de uso

- Análisis de sentimiento y emoción en reseñas persas: el modelo clasifica cada reseña en una de las seis clases de emoción con probabilidades, lo que permite agregar distribuciones emotivas por producto o tienda sin GPU.
- Monitorización de redes sociales en persa: al procesar publicaciones o comentarios en lotes en CPU, se pueden construir series temporales de emoción o filtrar contenidos por categoría emotiva en un pipeline de ingesta.
- Moderación de contenido en plataformas persa: la salida probabilística por clase permite fijar umbrales para marcar comentarios con alta probabilidad en clases sensibles y derivarlos a revisión humana.
- Investigación en PLN persa: el modelo sirve como línea base reproducible de bajo coste para experimentos de clasificación emocional en persa, dado que no requiere GPU ni pesos descargables grandes.
- Sistemas de atención al cliente en persa: se puede incorporar como componente de enrutamiento para detectar quejas, frustración o satisfacción y dirigir el ticket a la cola adecuada, siempre como señal auxiliar y no como decisión final.
- Etiquetado asistido de corpus: el modelo puede preetiquetar grandes volúmenes de texto persa con sus seis clases y probabilidades para que anotadores humanos revisen solo los casos de baja confianza, reduciendo el coste de anotación.

## Benchmarks y rendimiento

El autor reporta mediciones locales (no verificadas de forma independiente en la información disponible):

| Metrica | Valor |
|---|---|
| Accuracy MTEB nativa sobre holdout local de entrenamiento | 88,5844% |
| Accuracy MTEB nativa sobre las 1.381 filas oficiales de test (10 sondeos) | 89,5800% |
| Accuracy sobre las 1.371 filas restantes tras eliminar coincidencias normalizadas con entrenamiento | 89,5040% |

No se han publicado resultados comparativos con modelos similares en la información disponible. No se reportan métricas por clase, F1, precisión, recall ni calibración de probabilidades.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo léxico sin pesos neuronales; el propio autor muestra la ejecución en `device="cpu"`).
- GPU recomendadas: no aplica; cualquier CPU sirve. No hay GPU recomendada ni necesaria.
- Cabe en cualquier consumer GPU, aunque no la necesita.
- Opciones de despliegue: `sentence-transformers` con `trust_remote_code=True`; integrable en pipelines de Python en CPU. No se ha verificado disponibilidad en vLLM, llama.cpp, Ollama ni TGI, dado que no hay pesos GGUF ni un transformer estándar.
- Latencia y throughput estimados: no disponibles; al tratarse de TF-IDF y un clasificador logístico, la latencia será dominada por el coste de normalización y tokenización en CPU, pero no se ha publicado ninguna medición.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Presonance Persian Emotion v1 | Clasificador léxico TF-IDF + logístico | No disponible (repo 0.0 GB) | No aplica | 89,58% accuracy local en test oficial | MIT | Hugging Face (saa938) |
| Modelos de clasificación emocional persa basados en transformers (p. ej. variantes de ParsBERT ajustadas) | Transformer encoder | No disponible en la información | No disponible | No disponible | Variable | No disponible en la información |
| Modelos multilingües de emoción (p. ej. XLM-R ajustado a clasificación emocional) | Transformer encoder | No disponible en la información | No disponible | No disponible | Variable | No disponible en la información |

No se dispone de datos suficientes en la información proporcionada para construir una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- El modelo ejecuta código personalizado (`trust_remote_code=True`): el autor recomienda leer el módulo Python antes de habilitar código personalizado.
- Ambigüedad en la etiqueta de la clase 3: la model card upstream indica "disgust" y la descripción de MTEB indica "love". Para reproducir resultados debe usarse la coordenada numérica.
- Exposición de datos: la tarea original PersianTextEmotion comparte corpus con v2, por lo que las comparativas que excluyan datos de entrenamiento del modelo deben tratar ambas tareas como expuestas.
- Diez textos de test coincidieron con textos de entrenamiento tras normalización; ninguno exactamente. La accuracy sobre las 1.371 filas restantes fue 89,5040%, ligeramente inferior a la reportada sobre todo el test.
- Las métricas son mediciones locales del autor, no verificadas de forma independiente.
- El modelo solo está entrenado para persa; no hay garantía de comportamiento en otros idiomas ni de manejo de transliteraciones o dialectos.
- No se han publicado métricas por clase, calibración ni sesgos; el clasificador logístico sobre TF-IDF es sensible a la distribución léxica del corpus de entrenamiento y puede degradarse con vocabulario o dominios distintos.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que refleja ausencia de validación comunitaria.
- Licencia MIT declarada para el modelo; el corpus upstream (SeyedAli, Persian-Text-Emotion) declara MIT, pero la tarjeta de MTEB v2 lista la licencia de la tarea como no especificada. Esto conviene verificarlo antes de uso comercial.
- No se incluyen filas del conjunto de datos, etiquetas ni matrices de predicción en el release, según el autor.

## Enlaces

- Hugging Face: https://huggingface.co/saa938/presonance-persian-emotion-v1
- Dataset upstream (SeyedAli, Persian-Text-Emotion): https://huggingface.co/datasets/SeyedAli/Persian-Text-Emotion/blob/518fcd2c8b89917c7696770672688217a2eabf88/README.md
- Tarjeta de datos MTEB v2 (pinned): https://huggingface.co/datasets/mteb/persian_text_emotion/blob/a45594021eca1d1577296edc030d972a92ff26b3/README.md
- Texto de la licencia MIT: https://opensource.org/license/mit
