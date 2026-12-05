# q-project/N-Q-26M-JEV

## Resumen

N-Q-26M-JEV es un modelo de decisión de la familia "Jev" desarrollado por q-project, un proyecto de investigación que toma como base el modelo de lenguaje N-Q-26M-Chat (Gated DeltaNet con atención con compuertas, entrenado en ruso e inglés) y le añade una cabeza lineal de decisión. En lugar de generar texto libre, el modelo lee un estado (cualquier texto), una pregunta y una lista de opciones, y devuelve una distribución de probabilidad sobre las opciones en un único pase hacia delante. Ofrece tres primitivas: `choice` (selección entre opciones con distribución y confianza), `score` (nivel en una escala ordenada de 2 a 10 niveles) y `noul` (probabilidad P(sí) para preguntas de sí/no).

El modelo resuelve el problema de clasificación rápida y barata con probabilidades calibradas: al entrenarse con log-loss sobre las opciones (una scoring rule propia), las confianzas que emite se corresponden con la precisión real (errores de calibración esperados entre 0,005 y 0,055 en las tareas vistas). Es relevante para desarrolladores que necesitan un clasificador ligero, desplegable en CPU, que sustituya a llamadas a modelos generativos grandes para tareas de enrutado, moderación o evaluación de respuestas.

El checkpoint conserva la cabeza de lenguaje original, por lo que puede seguir generando texto, pero su propósito principal es la decisión. Con 46,4 millones de parámetros totales (29,7 M del backbone más 16,8 M correspondientes a un componente de n-gramas), es un modelo de investigación con licencia Apache 2.0, no un producto: rinde bien en las familias de tareas con las que fue entrenado y se acerca al azar en tipos de pregunta nunca vistos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet + atención con compuertas (backbone N-Q-26M-Chat) con cabeza lineal de decisión |
| Parámetros totales | 46.453.084 (29,7 M backbone + 16,8 M n-gramas) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors, 0,3 GB) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | q-project/N-Q-26M-Chat |
| Librería | transformers (requiere trust_remote_code) |
| Descargas / likes | 143 / 3 |

## Arquitectura y entrenamiento

El backbone es N-Q-26M-Chat, un transformer con Gated DeltaNet y atención con compuertas, orientado a ruso e inglés. Sobre él se añade una cabeza lineal de decisión que lee el estado oculto en el token `<R11>` que cierra cada opción (`NQ4ForDecision.option_logits`). El diseño de entrada es `<bos><USER>state<EOT><R12>question<R11>option_1<R11>…option_K<R11>`. Todas las preguntas sobre un mismo estado se ejecutan como un único lote, y cada pregunta ve solo el estado y a sí misma. En modo simétrico (por defecto) se puntúan además las opciones en orden inverso y se promedian, porque el backbone es causal y un único pase permite que las opciones posteriores vean las anteriores; con `symmetric=False` se hace un pase estrictamente único.

El entrenamiento consistió en un fine-tune completo de N-Q-26M-Chat más la nueva cabeza, con log-loss sobre las opciones, una scoring rule propia que es lo que mantiene las probabilidades calibradas. Los datos provienen de ocho conjuntos: IlyaGusev/saiga_scored, IlyaGusev/saiga_preferences, HuggingFaceH4/ultrafeedback_binarized, facebook/xnli, MonoHime/ru_sentiment_dataset, stanfordnlp/sst2, s-nlp/ru_paradetox_toxicity y fancyzhx/ag_news. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación por elección (`choice`): selecciona una opción entre un conjunto y devuelve la distribución completa y la confianza.
- Puntuación ordinal (`score`): asigna un nivel en una escala ordenada de 2 a 10 niveles (por ejemplo, dificultad easy/medium/hard o calidad bad/okay/excellent).
- Decisión binaria (`noul`): devuelve P(sí) para preguntas de sí/no, con etiquetas personalizables.
- Probabilidades calibradas en las tareas entrenadas (ECE de 0,005 a 0,055).
- Evaluación de respuestas: detecta si una respuesta contesta a la pregunta (98,2% de precisión) y elige la mejor entre varias (99,0% con 4 opciones).
- Clasificación de temática de noticias (AG News, 88,8%) y de temática de peticiones (24 temas, 81,1% con 6 ofrecidos).
- Moderación de toxicidad en ruso (80,0%) y análisis de sentimiento en ruso e inglés (78,1%).
- Inferencia de relación textual (entailment/neutral/contradiction) en ruso e inglés (64,5%).
- Comparación de pares de respuestas (68,7%).
- Conserva la cabeza de lenguaje: puede generar texto, aunque no es su función principal.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Enrutado de peticiones en un asistente: el modelo clasifica la temática de cada consulta entrante (coding, math, writing, etc.) en un pase y con confianza calibrada, lo que permite dirigirla al pipeline o al modelo especializado adecuado sin coste de generación.
- Filtro de calidad de respuestas generadas: con la primitiva `noul` se comprueba si una respuesta contesta realmente a la pregunta del usuario (98,2% de precisión), descartando salidas irrelevantes antes de mostrarlas.
- Selección de mejor respuesta (best-of-N): dado un conjunto de candidatos, el modelo elige el que mejor responde en un solo pase, útil para reordenar salidas de un generador o de un sistema de retrieval.
- Moderación de toxicidad en ruso: clasificación binaria de toxicidad (80,0%) integrable en pipelines de comentarios o foros, con la ventaja de que las probabilidades permiten fijar umbrales ajustados.
- Análisis de sentimiento multilingüe ru/en: clasificación en 2-3 clases para monitorización de opiniones o atención al cliente, con la advertencia de que los datos rusos son ruidosos.
- Etiquetado de dificultad para enrutado de coste: la primitiva `score` asigna dificultad easy/medium/hard a una petición, lo que permite decidir si se resuelve con un modelo pequeño o se deriva a uno mayor.
- Clasificación de noticias por temática: integrable en agregadores o sistemas de recomendación con 88,8% de precisión en AG News.

## Benchmarks y rendimiento

Resultados en particiones de test reservadas, modo simétrico. ECE = error de calibración esperado (0 = la confianza coincide con la precisión).

| Tarea | Opciones | Precisión | ECE | Azar / mayoría |
|---|---|---|---|---|
| ¿Responde la respuesta a la pregunta? (sí/no) | 2 | 98,2% | 0,010 | 50% |
| ¿Cuál de 4 respuestas contesta? | 4 | 99,0% | 0,005 | 25% |
| Temática de noticias (AG News) | 4 | 88,8% | 0,017 | 25% |
| Temática de petición (24 temas, 6 ofrecidos) | 6 | 81,1% | 0,029 | 17% |
| Toxicidad, ruso (sí/no) | 2 | 80,0% | 0,052 | 50% |
| Sentimiento (RU 3 clases + EN 2 clases) | 2–3 | 78,1% | 0,033 | ~40% |
| Dificultad de petición easy/medium/hard | 3 | 69,4% | 0,028 | 63% (siempre "medium") |
| ¿Cuál de dos respuestas es mejor? | 2 | 68,7% | 0,055 | 50% |
| Entailment/neutral/contradiction (XNLI RU+EN) | 3 | 64,5% | 0,026 | 33% |
| Calidad de respuesta bad/okay/excellent | 3 | 56,6% | 0,042 | 33% |

Tipos de tarea nunca vistos en entrenamiento (zero-shot):

| Tarea | Opciones | Precisión | Azar |
|---|---|---|---|
| Emoción (EN, dair-ai/emotion) | 6 | 29,9% | 17% (clase mayoritaria 35%) |
| ruOpenBookQA (MERA) | 4 | 26,3% | 25% |
| PARus, causa/efecto (MERA) | 2 | 49,0% | 50% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,3 GB en safetensors; con 46,4 M de parámetros la inferencia en fp32 requiere aproximadamente 0,2 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en consumer GPU: sí, en todas (RTX 3060, 4060, 4090, etc.) y en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura personalizada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia es de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| N-Q-26M-JEV | 46,4 M | no disponible | Decisión (choice/score/sí-no) sobre backbone Gated DeltaNet | Apache 2.0 | Hugging Face |
| N-Q-26M-Chat (base) | 29,7 M | no disponible | Generación de texto ru/en | Apache 2.0 | Hugging Face |
| Jev de TypeSafe AI (referencia conceptual) | no disponible | no disponible | Decisión en un pase | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo de investigación, no un producto: rinde bien en las familias de tareas entrenadas y se acerca al azar en tipos de pregunta nuevos (emoción 29,9% frente a 17% de azar; OpenBookQA 26,3% frente a 25%).
- No es un razonador general: las preguntas que requieren conocimiento del mundo o razonamiento (OpenBookQA, PARus) quedan fuera de su alcance a este tamaño.
- Datos de sentimiento en ruso ruidosos: el ejemplo de la model card clasifica una queja clara como neutral (0,59) en lugar de negativa (0,36).
- Riesgo de alucinación en la cabeza de lenguaje conservada: aunque puede generar texto, no es su función principal y no debe usarse como generador de propósito general.
- Calibración limitada a las tareas vistas: las probabilidades son fiables en las familias entrenadas, pero no hay garantía fuera de ellas.
- Idiomas: solo ruso e inglés; no se ha validado en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explícitamente de que es una release de investigación.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisarlo antes de desplegar en producción.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con estados largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/q-project/N-Q-26M-JEV
- Modelo base: https://huggingface.co/q-project/N-Q-26M-Chat
- Dataset saiga_scored: https://huggingface.co/datasets/IlyaGusev/saiga_scored
- Dataset saiga_preferences: https://huggingface.co/datasets/IlyaGusev/saiga_preferences
- Dataset ultrafeedback_binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Dataset ru_sentiment_dataset: https://huggingface.co/datasets/MonoHime/ru_sentiment_dataset
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Dataset ru_paradetox_toxicity: https://huggingface.co/datasets/s-nlp/ru_paradetox_toxicity
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
