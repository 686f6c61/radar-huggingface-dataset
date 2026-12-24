# sraivante/LMLM_11M_HISTORY

## Resumen

LMLM_11M_HISTORY es un modelo de respuesta a preguntas (question answering) en inglés, especializado en historia de la India y del mundo, desarrollado por el usuario sraivante. Deriva por ajuste fino (finetune) del modelo base sraivante/LMLM_11M y cuenta con 11.014.400 parámetros totales según los metadatos del Hub. Su propósito es resolver preguntas cortas de historia utilizando el pasaje de contexto proporcionado como fuente principal de información.

El modelo se publica con el pipeline `question-answering` y tags que indican soporte en inglés, datos de procedencia wikipediánica y código propio (custom-code). Es relevante como caso de estudio de un modelo muy pequeño (11M parámetros) orientado a extracción de respuestas sobre un dominio concreto, con evaluación publicada en un subconjunto personalizado de SQuAD v1.1 y en un conjunto de diagnóstico informal (India40).

El autor reporta un 46,12% de exact match y un 54,07% de F1 a nivel de pasaje en 1.854 preguntas de SQuAD con contexto, frente a un 2,00% de exact match sin pasaje. Esto confirma que el modelo depende fuertemente del contexto y no responde de memoria de forma fiable. La licencia no está disponible y el modelo presenta 0 descargas en el momento de publicar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 11.014.400 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch, custom-code) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo de 11 millones de parámetros, ajustado sobre el modelo base sraivante/LMLM_11M y orientado a tareas de question-answering de respuestas cortas. El repositorio emplea código personalizado (tag `custom-code`) con un cargador de PyTorch propio que utiliza el config y el tokenizer incluidos en el repositorio. No se especifica la arquitectura interna (transformer, MoE, SSM, híbrida) ni detalles de capas, cabezales de atención o dimensiones ocultas.

El modelo base LMLM_11M parece estar entrenado con datos de Wikipedia, según los tags del Hub y la referencia del autor a PAQ y SQuAD (ambos con contenido de Wikipedia). No hay información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se empleó RLHF, DPO o cualquier técnica de alineación. La decodificación empleada en las evaluaciones es greedy (avara), con parada en EOS o al alcanzar 41 tokens nuevos. El autor indica que el solapamiento entre entrenamiento y evaluación es desconocido.

## Capacidades

- Question answering de respuestas cortas en inglés: el modelo localiza respuestas dentro de un pasaje de contexto.
- Especialización en historia de la India y del mundo, con datos de evaluación en temas como los normandos, Martín Lutero, hugonotes, la crisis del petróleo de 1973, la Peste Negra, Genghis Khan, la dinastía Yuan, el imperialismo y la guerra de los Franceses e Indios.
- Evaluación de opción múltiple (MMLU, historia de secundaria) mediante puntuación por log-probabilidad de los tokens candidatos, con protocolo zero-shot propio.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modos de pensamiento.
- Capacidades multilingües no disponibles: solo inglés.
- Dependencia alta del pasaje: sin pasaje, el exact match directo cae al 2,00% en SQuAD y al 35,00% en India40.

## Casos de uso

- Extracción de respuestas en sistemas de estudio de historia: el modelo puede recibir un pasaje (por ejemplo, un artículo de Wikipedia sobre la dinastía Yuan) y devolver una respuesta corta a preguntas fácticas concretas, gracias a su entrenamiento en este tipo de tarea.
- Diagnóstico y benchmarking de modelos pequeños en QA: útil como línea base de 11M parámetros para comparar con modelos más grandes en tareas de question answering con contexto.
- Investigación sobre dependencia del contexto: el contraste entre resultados con y sin pasaje (46,12% frente a 2,00% en SQuAD) lo convierte en un caso práctico para estudiar hasta qué punto el modelo responde de memoria o de contexto.
- Prototipado educativo: por su tamaño reducido (repositorio de 0,1 GB y ejecución en CPU con PyTorch 2.16.0 y Python 3.12), puede servir en demostraciones y pruebas de concepto sobre QA de historia.
- Evaluación de opción múltiple: mediante log-probabilidad de tokens candidatos, puede usarse para clasificar preguntas de tipo test de historia, aunque con precisión cercana al azar (28,55% frente a 25% esperado por azar).
- Reproducción de resultados científicos: el repositorio incluye scripts (`fetch_eval.py`, `large_qa.py`, `india_eval.py`, `large_mcq.py`, `summarize_large.py`) y CSVs de predicciones, lo que permite replicar la evaluación en entornos locales.
- Generación de predicciones de pasaje para análisis de errores: el modelo produce tanto la respuesta directa como la anotación de pasaje (con exact match del 46,12% y F1 del 54,07%), útil para analizar fallos de extracción.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo. Todas las métricas están marcadas como no verificadas (verified: false) en el model-index.

| Dataset | Métrica | Best checkpoint | Final checkpoint |
|---|---|---|---|
| SQuAD 1.1 dev history subset (1.854 items), con pasaje | Passage exact match (%) | 46,12 (855/1854) | 47,03 (872/1854) |
| SQuAD 1.1 dev history subset, con pasaje | Passage word F1 (%) | 54,07 | 55,34 |
| SQuAD 1.1 dev history subset, sin pasaje | Direct exact match (%) | 2,00 (37/1854) | 2,43 (45/1854) |
| SQuAD 1.1 dev history subset, sin pasaje | Direct word F1 (%) | 5,90 | 6,32 |
| India40 custom (40 items), con pasaje | Passage exact match (%) | 90,00 (36/40) | 82,50 (33/40) |
| India40 custom, con pasaje | Passage word F1 (%) | 91,25 | 83,75 |
| India40 custom, sin pasaje | Direct exact match (%) | 35,00 (14/40) | 40,00 (16/40) |
| India40 custom, sin pasaje | Direct word F1 (%) | 37,25 | 41,25 |

Resultados en MMLU history (606 items, test de historia de secundaria, protocolo zero-shot propio con log-probabilidad de tokens candidatos):

| Asignatura | Best accuracy (%) | Best options only (%) | Final accuracy (%) | Final options only (%) |
|---|---|---|---|---|
| World | 27,00 (64/237) | 26,58 (63/237) | 26,16 (62/237) | 25,32 (60/237) |
| European | 29,70 (49/165) | 26,67 (44/165) | 32,12 (53/165) | 28,48 (47/165) |
| US | 29,41 (60/204) | 25,98 (53/204) | 28,43 (58/204) | 26,96 (55/204) |
| All | 28,55 (173/606) | 26,40 (160/606) | 28,55 (173/606) | 26,73 (162/606) |

Notas del autor: la prueba "options only" omite la pregunta y sirve de control; la selección aleatoria tendría un 25% de precisión esperada. El protocolo no es comparable con los leaderboards estándar few-shot. El autor aclara además que el 95,83% reportado anteriormente provenía de 24 ejemplos cortos personalizados y no de las 1.854 preguntas de SQuAD.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 11.014.400 parámetros, el peso en precisión completa rondaría decenas de MB (inferencia muy ligera), aunque no se especifican cuantizaciones soportadas.
- GPU recomendadas: no se especifican; el autor indica que la evaluación se ejecutó en CPU con PyTorch 2.16.0, lo que sugiere que la inferencia es viable en CPU.
- ¿Cabe en GPU de consumo? No hay datos oficiales, pero por tamaño (11M parámetros) es razonable esperar que quepa en cualquier GPU de consumo; no confirmado por el autor.
- Opciones de despliegue: no se citan vLLM, llama.cpp, Ollama ni TGI; el despliegue documentado es mediante Python 3.12 y el cargador de PyTorch propio del repositorio (`inference.py`, `requirements.txt`).
- Latencia y throughput: no disponibles. La decodificación evaluada es greedy con parada en EOS o 41 tokens nuevos.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada. El autor no ofrece comparativas con otros modelos de la misma categoría o tamaño, y el model-index solo reporta los resultados del propio modelo.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LMLM_11M_HISTORY | 11.014.400 | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos y cobertura: el subconjunto de SQuAD es personalizado (nueve artículos concretos) y no representa todos los periodos o regiones históricas; el autor lo señala explícitamente.
- Dependencia del contexto: sin pasaje, el rendimiento cae drásticamente (2,00% de exact match en SQuAD), por lo que no debe usarse como modelo de conocimiento cerrado.
- Alucinación y errores fácticos: el autor documenta fallos concretos, como seleccionar Taxila en lugar de Pataliputra como capital maurya pese a que el pasaje indicaba lo contrario.
- Métricas limitadas: exact match y word F1 no miden verificación factual; el propio autor lo advierte.
- Solapamiento de entrenamiento desconocido: SQuAD y PAQ proceden de Wikipedia, por lo que el grado de contaminación del conjunto de evaluación no está establecido.
- Idiomas: solo inglés; no disponible para castellano ni otros idiomas.
- Licencia: no disponible; no se puede asumir uso comercial ni condiciones de redistribución.
- Protocolo de evaluación: el MMLU se evaluó con un protocolo zero-shot propio y opciones puntuadas por log-probabilidad, no comparable con leaderboards estándar few-shot.
- Verificación: las métricas del model-index están marcadas como no verificadas (verified: false), declaradas por el autor.
- Adopción nula: 0 descargas y 0 likes en el momento de la publicación, sin evidencia externa de uso en producción.
- Código personalizado: requiere el cargador PyTorch propio del repositorio (tag custom-code), con Python 3.12 y dependencias de `requirements.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M_HISTORY
- Modelo base: https://huggingface.co/sraivante/LMLM_11M
- Pesos principales (`model.safetensors`): https://huggingface.co/sraivante/LMLM_11M_HISTORY/blob/main/model.safetensors
- Pesos finales (`checkpoints/final.safetensors`): https://huggingface.co/sraivante/LMLM_11M_HISTORY/blob/main/checkpoints/final.safetensors
- Script de entrenamiento (`training/history.py`): https://huggingface.co/sraivante/LMLM_11M_HISTORY/blob/main/training/history.py
- Puntuaciones por tema (`results/large_scores.csv`): https://huggingface.co/sraivante/LMLM_11M_HISTORY/blob/main/results/large_scores.csv
- 40 preguntas personalizadas (`india40.txt`): https://huggingface.co/sraivante/LMLM_11M_HISTORY/blob/main/india40.txt
- SQuAD v1.1 (fuente de evaluación): https://rajpurkar.github.io/SQuAD-explorer/
- MMLU high school history (split usado): https://huggingface.co/datasets/cais/mmlu/tree/c30699e8356da336a370243923dbaf21066bb9fe
