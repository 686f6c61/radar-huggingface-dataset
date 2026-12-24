# sraivante/LMLM_11M_OCEAN_SCIENCE

## Resumen

LMLM_11M_OCEAN_SCIENCE es un ajuste fino del modelo de lenguaje marino LMLM_11M, un transformer decoder de 11 millones de parámetros desarrollado por el usuario sraivante. El modelo está especializado en tareas de question-answering en inglés dentro del dominio de las ciencias oceánicas, y se presenta como un modelo de investigación de tamaño reducido con arquitectura propia y cargador personalizado en PyTorch.

El checkpoint principal recomendado para preguntas es `checkpoints/qa_best.safetensors` (paso 3.000 del ajuste fino de QA), que responde correctamente 11 de 24 preguntas cortas en modo directo (45,83 % de exact match) y 18 de 24 cuando se le proporciona un pasaje con la respuesta (75 %). El modelo raíz `model.safetensors` corresponde en cambio al modelo de lenguaje oceánico para completado de texto.

Su relevancia radica en que documenta un experimento controlado de ajuste fino sobre un modelo base muy pequeño, con métricas transparentes por checkpoint, código de evaluación incluido y advertencias explícitas sobre sobreajuste y proximidad al azar en tareas de opción múltiple. Está entrenado en dos GPU Tesla T4 y publicado sin licencia declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder, 8 bloques, ancho 256, 4 cabezas de atención, embeddings atados |
| Parámetros totales | 11.014.400 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con cargador PyTorch personalizado) |
| Vocabulario | 16.384 tokens |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | sraivante/LMLM_11M |
| Pipeline | question-answering |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 8 bloques con dimensión de modelo 256, 4 cabezas de atención, vocabulario de 16.384 tokens y embeddings atados. Los cinco checkpoints del repositorio comparten tokenizador y cargador PyTorch personalizado. El checkpoint inicial se identifica como S4 Stitch F.

El entrenamiento se realizó en dos etapas sobre dos GPU Tesla T4:

- **Etapa oceánica:** desde S4 F, 179.233 pasos y 2.936.553.472 tokens procesados (Ocean best, pérdida de validación 3,1738) y hasta 229.541 pasos con 3.760.799.744 tokens (Ocean final). Datos de `m-a-p/FineFineWeb` y `zjunlp/OceanInstruction`.
- **Etapa QA:** desde Ocean best, 3.000 pasos y 39.411.885 tokens (QA best, pérdida de validación 1,3300, exactitud de token 73,85 %), y hasta 15.625 pasos con 205.281.162 tokens (QA final). Se procesaron 2.000.000 muestras de 161.921 registros de entrenamiento con repeticiones y prompts sintéticos; de los 205 millones de tokens, 20.004.990 fueron tokens de respuesta. Datos de `rajpurkar/squad` y `allenai/sciq`.

El autor advierte que la pérdida de validación sube tras el paso 3.000 del QA y que las últimas batches de entrenamiento están cerca del ajuste perfecto, lo que sugiere sobreajuste. No se declara uso de RLHF ni DPO.

## Capacidades

- Generación de texto y completado en inglés dentro del dominio oceánico.
- Question-answering extractivo y de respuesta corta, con y sin pasaje de contexto.
- Respuestas de tipo término (nombres propios, fenómenos oceanográficos) evaluadas mediante exact match normalizado.
- Selección de opción múltiple mediante puntuación de candidatos por log-probabilidad media por token.
- Evaluación blind MCQ (sin la pregunta) implementada en el script de puntuación.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.
- Generación voraz limitada a 16 tokens en la evaluación del autor.

## Casos de uso

- **Respuestas cortas sobre ciencias del mar en inglés:** dada una pregunta y un pasaje de referencia, el modelo devuelve un término candidato; el 75 % de exact match con pasaje lo hace útil para prototipos de extracción de respuestas en textos oceanográficos.
- **Clasificación de opciones en bancos temáticos:** puntuación de candidatos por log-probabilidad para filtrar o preordenar respuestas en cuestionarios de ciencias; el autor advierte que la precisión está cerca del azar (27,45 % en 102 ítems), por lo que solo sirve como señal auxiliar.
- **Investigación sobre ajuste fino en modelos diminutos:** el repositorio incluye métricas por checkpoint, curvas de entrenamiento y código de evaluación, lo que permite reproducir el estudio de sobreajuste en 11 millones de parámetros con dos T4.
- **Completado de texto oceánico:** el checkpoint raíz `model.safetensors` funcione como modelo de lenguaje de dominio para generar continuaciones de texto científico breve.
- **Línea base de referencia:** su tamaño (11 M de parámetros) y su protocolo documentado lo convierten en una línea base de comparación para modelos de QA más grandes en dominio científico.
- **Docencia y laboratorio de NLP:** el tamaño reducido permite ejecutar el modelo completo en memoria de copia y estudiar la arquitectura desde dentro con el cargador personalizado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub):

| Checkpoint | Direct EM | Direct F1 | Passage EM | Passage F1 | MCQ | Blind MCQ |
|---|---:|---:|---:|---:|---:|---:|
| S4 F | 0,00 % | 4,51 % | 0,00 % | 12,27 % | 23,53 % | 23,53 % |
| Ocean best | 0,00 % | 8,06 % | 0,00 % | 13,16 % | 27,45 % | 27,45 % |
| **QA best** | **45,83 %** | **48,61 %** | **75,00 %** | **79,17 %** | **27,45 %** | 22,55 % |
| QA final | 25,00 % | 27,78 % | 70,83 % | 75,69 % | 25,49 % | 35,29 % |

Datasets empleados:

- **Ocean short QA:** 24 preguntas personalizadas en inglés, evaluadas con y sin pasaje. QA best acierta 11/24 en directo y 18/24 con pasaje (efecto del pasaje de 29,17 puntos porcentuales).
- **OceanBenchmark Science_Text (zjunlp/OceanBenchmark):** 102 ítems de opción múltiple con puntuación de candidatos por log-probabilidad media por token. La precisión de QA best es 28/102 (27,45 %), próxima al 25 % de azar. El control blind MCQ (sin pregunta) obtiene 23/102.
- **Métricas de entrenamiento:** pérdida de validación 3,1738 (Ocean best, 40,81 % de exactitud de token) y 1,3300 (QA best, 73,85 % de exactitud de token sobre tokens de respuesta). Las métricas de exactitud de token no son comparables entre etapas.

Nota del autor: el modelo puede seleccionar un término incorrecto incluso cuando el pasaje contiene la respuesta; por ejemplo, respondió "Downwelling" en lugar de "upwelling".

## Requisitos de hardware

- **VRAM estimada:** no disponible en la documentación. Con 11 M de parámetros en fp32 el conjunto de pesos ocupa aproximadamente 44 MB, por lo que cabe holgadamente en cualquier GPU convencional.
- **GPU recomendadas:** el autor entrenó en dos Tesla T4; para inferencia, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; no hay datos de latencia o throughput publicados.
- **Cabe en GPU consumer:** sí, con amplio margen.
- **Opciones de despliegue:** el repositorio usa un cargador PyTorch personalizado y el script `score.py` para reevaluar predicciones sin descargar pesos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato estándar es safetensors y PyTorch.

## Comparativa con modelos similares

No disponible. No se han documentado comparaciones con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Tamaño muy reducido:** 11 millones de parámetros con contexto no especificado limitan el razonamiento; la precisión en MCQ es cercana al azar (27,45 % frente al 25 % esperado en 4 opciones).
- **Sobreajuste documentado:** el autor señala que la pérdida de validación sube tras el paso 3.000 del QA y que las batches finales muestran un ajuste casi perfecto.
- **Sesgos de dominio:** el modelo está entrenado sobre datos web (FineFineWeb), OceanInstruction, SQuAD y SciQ; no se documentan análisis de sesgos.
- **Riesgo de alucinación:** puede responder con un término incorrecto incluso con pasaje correcto (ejemplo del autor: "Downwelling" en lugar de "upwelling").
- **Idioma:** solo inglés.
- **Licencia:** no declarada; sin licencia explícita no se garantiza uso comercial.
- **Muestra de evaluación pequeña:** el benchmark principal de QA tiene solo 24 preguntas y el autor lo describe como diagnóstico exploratorio.
- **Solapamiento de datos:** el autor advierte de posible solapamiento entre textos fuente, paráfrasis y datos de preentrenamiento.
- **Métricas no verificadas:** todos los resultados del model-index están marcados como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M_OCEAN_SCIENCE
- Modelo base: https://huggingface.co/sraivante/LMLM_11M
- Dataset OceanBenchmark: https://huggingface.co/datasets/zjunlp/OceanBenchmark/tree/640b00c5f84c4bb42425ce8214762fd2e5745216/Science_Text
- Checkpoint QA best: https://huggingface.co/sraivante/LMLM_11M_OCEAN_SCIENCE/blob/main/checkpoints/qa_best.safetensors
- Puntuaciones: https://huggingface.co/sraivante/LMLM_11M_OCEAN_SCIENCE/blob/main/results/scores.csv
- Script de puntuación: https://huggingface.co/sraivante/LMLM_11M_OCEAN_SCIENCE/blob/main/score.py
- Predicciones MCQ: https://huggingface.co/sraivante/LMLM_11M_OCEAN_SCIENCE/blob/main/results/mcq.csv
- Respuestas generadas: https://huggingface.co/sraivante/LMLM_11M_OCEAN_SCIENCE/blob/main/results/short.csv
- Preguntas cortas: https://huggingface.co/sraivante/LMLM_11M_OCEAN_SCIENCE/blob/main/short.txt
