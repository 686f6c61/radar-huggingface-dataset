# Noor-Khan/pashto-sentiment

## Resumen

Pashto Sentiment es un clasificador de sentimiento para pastún (ps) desarrollado por Noorullah Zamindar bajo el perfil de Hugging Face `Noor-Khan`, como parte de una serie de publicaciones diarias. El modelo resuelve una tarea concreta: asignar una de tres etiquetas (positivo, negativo o neutro) a una frase en pastún escrita en alfabeto árabe. Su relevancia radica en la escasez de recursos públicos de procesamiento de lenguaje natural para este idioma, con muy pocos modelos de sentimiento disponibles.

A diferencia de la mayoría de fichas de esta categoría, no se trata de un transformer ni de una red neuronal: es un pipeline clásico de scikit-learn que combina vectorización TF-IDF con dos clasificadores lineales (regresión logística como opción por defecto y Naive Bayes multinomial como comparación). El autor lo presenta explícitamente como una línea base reproducible, no como un modelo de última generación.

El modelo se entrenó sobre una versión limpiada del dataset `nassimjp/pashto-sentiment` (edición 2026), con 20.625 filas tras deduplicar y eliminar textos con etiquetas contradictorias. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal clásico: TF-IDF + regresión logística (por defecto) y TF-IDF + Naive Bayes multinomial (comparación) |
| Parametros totales | No disponible (no es un modelo neuronal; el número de coeficientes depende del vocabulario TF-IDF de 10.000 características por 3 clases) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TF-IDF sobre texto completo; sin ventana definida) |
| Tipos de cuantizacion | No aplica (artefactos pickle de scikit-learn, no pesos neuronales) |
| Idiomas soportados | Pastún (ps) |
| Licencia | MIT |
| Formato de pesos | Pickle de scikit-learn (`.pkl`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El pipeline vectoriza el texto con TF-IDF de 10.000 características, n-gramas de 1 a 2, `min_df=2` y TF sublineal, aplicando únicamente minúsculas como preprocesamiento. El tokenizador conserva tokens de un solo carácter, decisión relevante en pastún porque palabras como "د" (de) y "و" (y) son unidades léxicas reales que el patrón por defecto de scikit-learn descartaría. Sobre esa representación se entrenan dos clasificadores: regresión logística con `max_iter=1000` (opción por defecto) y Naive Bayes multinomial con `alpha=0.1`.

Los datos provienen del dataset `nassimjp/pashto-sentiment`, distribuido en formato de chat con un mensaje de usuario que contiene el texto y una respuesta del asistente con la etiqueta en pastún. El autor documenta un proceso de limpieza importante: de 30.258 filas descargadas quedaron 21.006 textos únicos, se descartaron por completo 381 textos (1.876 filas) con etiquetas contradictorias entre copias y se usaron 20.625 filas limpias. Algunos textos se repetían hasta 72 veces, por lo que la deduplicación se realizó antes de la partición para evitar fuga de datos entre entrenamiento y test. La partición es estratificada 80/20 con `random_state=42`: 16.500 filas de entrenamiento y 4.125 de test. No hay RLHF, DPO ni ajuste por instrucciones; tampoco innovaciones como decodificación especulativa o atención lineal, al no ser un modelo generativo.

## Capacidades

- Clasificación de sentimiento en pastún en tres clases: positivo (مثبت), negativo (منفي) y neutro (بې طرفه).
- Devolución de probabilidades por clase además de la etiqueta predicha.
- Uso mediante función Python (`predict`) o interfaz de línea de comandos, con selección del clasificador (`--model nb`).
- Procesamiento de frases cortas y medianas en alfabeto árabe-pastún.
- Sin generación de texto, sin razonamiento multi-paso, sin matemáticas ni código.
- Sin soporte de tool calling ni de function calling.
- Sin capacidades de agente ni de visión, audio o modo de razonamiento.
- Monolingüe: únicamente pastún; no se documenta soporte multilingüe.

## Casos de uso

- Monitorización de opinión en redes sociales en pastún: clasificar publicaciones y comentarios en las tres categorías para agregar tendencias de sentimiento por tema, aprovechando que el modelo procesa frases cortas típicas de estos canales.
- Análisis de encuestas abiertas: etiquetar respuestas de texto libre recogidas en pastún para obtener distribuciones de sentimiento sin revisión manual de cada respuesta.
- Moderación de comunidades: priorizar mensajes negativos en foros o canales de mensajería para revisión humana, usando la probabilidad por clase como señal de confianza.
- Investigación lingüística y sociolingüística: disponer de una línea base reproducible para comparar futuros modelos neuronales en pastún sobre el mismo conjunto de test.
- Filtrado de reseñas de productos o servicios: clasificar opiniones escritas en pastún en comercio electrónico local y enrutar las negativas a atención al cliente.
- Clasificación por lotes en pipelines de datos: al ser un modelo de scikit-learn, se puede integrar en scripts ETL o tareas programadas con dependencias mínimas y sin GPU.
- Docencia y experimentación: servir de ejemplo didáctico de un pipeline completo de NLP clásico con limpieza de datos, partición estratificada y evaluación reproducible.

## Benchmarks y rendimiento

Resultados medidos sobre la partición de test retenida de 4.125 filas, con Python 3.12.3 y scikit-learn 1.9.1, reproducidos de forma independiente mediante `evaluate.py`.

| Metrica | Regresion logistica (por defecto) | Naive Bayes multinomial |
|---|---|---|
| Accuracy | 0,8895 (3.669 / 4.125) | 0,8638 (3.563 / 4.125) |
| F1 macro | 0,8896 | 0,8640 |
| F1 ponderado | 0,8894 | 0,8637 |

Desglose por clase (regresión logística):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Positivo (مثبت) | 0,88 | 0,91 | 0,89 | 1.316 |
| Negativo (منفي) | 0,89 | 0,89 | 0,89 | 1.329 |
| Neutro (بې طرفه) | 0,90 | 0,87 | 0,89 | 1.480 |

Desglose por clase (Naive Bayes multinomial):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Positivo (مثبت) | 0,86 | 0,88 | 0,87 | 1.316 |
| Negativo (منفي) | 0,87 | 0,86 | 0,86 | 1.329 |
| Neutro (بې طرفه) | 0,86 | 0,85 | 0,86 | 1.480 |

No se han publicado comparaciones con otros modelos de sentimiento en pastún en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un pipeline de scikit-learn; no requiere GPU.
- VRAM estimada: 0 GB; memoria RAM del orden de decenas o pocos cientos de megabytes para cargar los artefactos pickle y el vectorizador.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos y entornos de contenedor con recursos limitados.
- Opciones de despliegue: script Python con scikit-learn, CLI incluida (`pashto_sentiment.py`), o exposición mediante un servicio web propio (por ejemplo, FastAPI o Flask) que cargue los `.pkl`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo neuronal con pesos en safetensors o GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del clasificador, la inferencia es de milisegundos por frase en CPU, aunque no se documentan cifras medidas.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de sentimiento en pastún con los que establecer una comparativa de parámetros, contexto, rendimiento y licencia. La comparación interna entre los dos clasificadores incluidos en el repositorio se recoge en la sección de benchmarks.

| Modelo | Parametros | Contexto | Accuracy (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pashto Sentiment (LR) | No disponible | No disponible | 0,8895 | MIT | Hugging Face |
| Pashto Sentiment (NB) | No disponible | No disponible | 0,8638 | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo neuronal ni generativo: no puede responder preguntas, resumir ni razonar; solo clasifica sentimiento.
- El propio autor advierte de que las etiquetas del dataset no son perfectas; hay declaraciones neutras sobre control de población etiquetadas como positivas, y los ejemplos documentados muestran errores en frases con carga emocional implícita.
- El conjunto de datos original se describe como deduplicado en su model card, pero no lo estaba; los resultados deben interpretarse a la luz de la limpieza aplicada por el autor, que descartó 381 textos con etiquetas contradictorias.
- Tras la deduplicación, el conjunto queda desbalanceado hacia la clase neutra (7.400 de 20.625 filas), lo que puede sesgar las predicciones hacia esa categoría en textos ambiguos.
- Monolingüe: solo pastún; no se garantiza comportamiento en textos mixtos con urdu, darí o inglés.
- Sin validación externa: todas las métricas provienen de una partición propia del mismo dataset, no de un benchmark independiente.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar la licencia Apache 2.0 del dataset de origen al redistribuir datos derivados.
- Sin mantenimiento documentado más allá de la fecha de creación (30 de noviembre de 2026) y sin descargas ni validación por parte de la comunidad en el momento de la consulta; no se recomienda como componente crítico en producción sin una evaluación previa sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noor-Khan/pashto-sentiment
- Perfil del autor: https://huggingface.co/Noor-Khan
- Dataset de entrenamiento: https://huggingface.co/datasets/nassimjp/pashto-sentiment
