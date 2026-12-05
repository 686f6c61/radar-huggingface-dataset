# SAFWAAN/fieldatlas-reader-qwen3.5-2b

## Resumen

Field Atlas reader es un modelo de 2B parámetros derivado de Qwen/Qwen3.5-2B, ajustado por el desarrollador SAFWAAN para responder preguntas citando fuentes en un entorno totalmente offline. Su propósito es actuar como "lector" (reader) dentro de Field Atlas, una enciclopedia Android sin conexión: recibe una pregunta y hasta 8 pasajes recuperados por el buscador local del dispositivo y genera una respuesta breve en la que cada frase cita el pasaje del que procede mediante marcadores del tipo [S2]. Cuando los pasajes no contienen la respuesta, el modelo responde literalmente "The saved sources don't say." y, si la información es parcial, nombra explícitamente la parte que falta.

El modelo se distribuye principalmente como GGUF cuantizado para llama.cpp, con un peso de 1,27 GB en Q4_K_M y un consumo de unos 1,18 GiB en tiempo de ejecución con contexto de 8192 tokens. Está pensado para ejecutarse en un teléfono Android de gama media, no en servidores. La versión 2, publicada el 28 de noviembre de 2026, corrige el principal defecto de la v1: la tendencia a añadir afirmaciones no respaldadas por los pasajes, reduciendo del 36,0 % al 18,3 % las respuestas con al menos una afirmación marcada por una auditoría independiente.

Es relevante ahora porque demuestra un patrón de ajuste muy específico (grounded QA con citas y abstención explícita) sobre un modelo pequeño, con datos, scripts, puntuaciones y auditorías completamente abiertos bajo licencia Apache-2.0. El modelo base Qwen3.5-2B aporta una torre de texto de 1.881.825.088 parámetros; la torre de visión y la capa de predicción multi-token del modelo original no se incluyen en esta adaptación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (torre de texto de Qwen3.5-2B, sin torre de visión ni capa de predicción multi-token) |
| Parámetros totales | 1.881.825.088 (1,88 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | GGUF Q4_K_M (recomendada, 1,27 GB) y Q4_0 (1,20 GB); matriz de importancia (imatrix) calculada sobre 300 prompts de reader |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (pesos y código); datos de entrenamiento CC BY-SA 4.0 con pasajes sujetos a sus licencias de origen |
| Formato de pesos | GGUF (para llama.cpp); el repositorio no publica safetensors del modelo ajustado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 1,88 B parámetros, y conserva únicamente la torre de texto. El ajuste se realizó en dos fases: un SFT inicial sobre el dataset SAFWAAN/fieldatlas-reader-data, seguido de una etapa de preferencias (DPO) que en la v2 incorpora una auditoría independiente en el bucle. En esa segunda etapa, una respuesta generada por el modelo se rechaza si falla el script de evaluación, si el auditor (audit.py, con DeepSeek como comprobador) marca alguna afirmación, o si es una respuesta correcta con una frase fuera de tema añadida. Las respuestas rechazadas se emparejan con la respuesta de referencia limpia y con corrupciones dirigidas: falta de un hecho clave, rechazo añadido a una respuesta completa, número incorrecto o cita eliminada. Se excluyeron 235 ítems de entrenamiento cuya propia respuesta de referencia había sido marcada por la auditoría.

Los hiperparámetros de la ronda 2 son: FP_LONG=0, FP_PAD=0.3, FP_WANTS=incomplete,hedge, FP_WANT_P=0.35, DPO con 0,5 × pérdida SFT sobre la respuesta elegida, β 0.1 y una época. La cuantización se realizó con el commit 60081bb2b de llama.cpp, el mismo que fija Field Atlas, usando una importance matrix derivada de 300 prompts de reader. La innovación principal no es arquitectónica sino de alineamiento: el modelo aprende a abstenerse y a citar, y la auditoría actúa como filtro de recompensa para evitar que el DPO premie respuestas densas en hechos pero con afirmaciones mal atribuidas.

## Capacidades

- Generación de respuestas fundamentadas (grounded QA) sobre un conjunto de hasta 8 pasajes recuperados, con cita por frase mediante marcadores [S#].
- Abstención explícita: responde "The saved sources don't say." cuando los pasajes no contienen la respuesta.
- Reconocimiento de información parcial: nombra la parte concreta que falta cuando los pasajes solo responden en parte.
- Restricción numérica: no introduce cifras que no aparezcan en los pasajes o en la pregunta (con una regresión conocida del 0,2 % en el conjunto held-out de v2).
- Respuestas breves: mediana de 54 palabras en held-out (v2), frente a 68 de v1 y 44 del profesor de referencia.
- Ejecución en dispositivo (on-device) mediante llama.cpp, con modo thinking desactivado en la configuración de evaluación.
- Multilingüe: no disponible; el modelo está entrenado y evaluado únicamente en inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles; el modelo está diseñado para una única pasada pregunta + pasajes → respuesta.
- Visión y audio: no disponibles (la torre de visión del modelo base no se incluye).

## Casos de uso

- Asistente de enciclopedia offline en Android: el modelo recibe la pregunta del usuario y los pasajes recuperados por el índice local de Field Atlas, y devuelve una respuesta citada que el usuario puede verificar sin conexión. Es adecuado por su tamaño (1,18 GiB en ejecución) y su contexto de 8192 tokens, suficiente para 8 pasajes.
- Primeros auxilios y consultas de salud con trazabilidad: la evaluación dev muestra que las categorías health y first-aid pasan el benchmark; la cita por frase permite al usuario comprobar la fuente antes de actuar.
- Respuestas de seguridad con abstención controlada: en dominios donde inventar es peligroso (dosis, normativa, procedimientos), la instrucción de responder "The saved sources don't say." reduce el riesgo de afirmaciones no respaldadas, con una tasa de rechazo falso del 14,3 % en dev (v2).
- Verificación de afirmaciones en documentación técnica empaquetada: el modelo puede usarse para responder preguntas sobre manuales y guías incluidas en la app, citando el pasaje exacto y señalando lagunas.
- Filtro de calidad para pipelines RAG: al comparar la respuesta del modelo con la de un lector mayor, las citas y abstenciones sirven como señal de si el retrieval ha recuperado pasajes suficientes.
- Despliegue en dispositivos de gama baja o entornos sin red: con Q4_0 (1,20 GB) y llama.cpp, cabe en teléfonos con 3-4 GB de RAM y no requiere GPU dedicada.
- Evaluación de robustez de sistemas RAG: el conjunto held-out de 400 ítems y el script reader_bench.py permiten reproducir la comparación entre lectores pequeños y medir la tasa de afirmaciones mal atribuidas.

## Benchmarks y rendimiento

Conjunto held-out (400 ítems, mismo pipeline que los datos de entrenamiento, nunca usados en entrenamiento), según la model card:

| Modelo | Script correcto | Respuestas con afirmación marcada | Correctas y sin afirmación marcada | Palabras medianas |
|---|---|---|---|---|
| v1 Q4_K_M | 70,8 % | 36,0 % | 47,2 % | 68 |
| v2 Q4_K_M | 73,2 % | 18,3 % | 62,2 % | 54 |

Conjunto dev público (60 ítems), según la model card:

| Modelo | Correctas | Hechos clave | Lagunas admitidas | Rechazos falsos | Números no soportados | Afirmación marcada | Palabras medianas |
|---|---|---|---|---|---|---|---|
| Baseline de la app, Qwen3.5-2B Q4_K_M | 36,7 % | 75,2 % | 94,4 % | 47,6 % | 0 % | no disponible | 60 |
| v1 Q4_K_M | 85,0 % | 94,3 % | 94,4 % | 9,5 % | 0 % | 50,0 % | 80 |
| v2 Q4_K_M | 85,0 % | 91,4 % | 100 % | 14,3 % | 0 % | 36,7 % | 64 |
| v2 Q4_0 | 83,3 % (50/60) | 94,3 % | 83,3 % | 4,8 % | 0 % | no disponible | 79 |

Por categoría (Q4_K_M): pasan fact, health, synthesis, insufficient-information y first-aid; los fallos se concentran en preguntas de comparación (compare) y cripto (crypto) que requieren combinar varios hechos de pasajes distintos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,18 GiB para los pesos del modelo con contexto de 8192 tokens; el GGUF Q4_K_M ocupa 1,27 GB en disco y el Q4_0 1,20 GB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU en Android. Cualquier GPU consumer con al menos 2 GB de VRAM libre puede ejecutarlo con llama.cpp (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque no es el escenario previsto.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de memoria; también en CPU móvil.
- Opciones de despliegue: llama.cpp (llama-server) en el commit 60081bb2b, que es el que fija Field Atlas; los GGUF son compatibles con el ecosistema llama.cpp y, por extensión, con herramientas que lo envuelvan (Ollama, LM Studio), aunque no se han validado explícitamente en la información disponible.
- Latencia y throughput: no disponibles como cifras absolutas. La model card indica que las respuestas de v2 son un 20 % más cortas que las de v1, por lo que la generación en el teléfono es proporcionalmente más rápida; la lectura del prompt no cambia porque la arquitectura es la misma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Field Atlas reader Qwen3.5-2B v2 | 1,88 B | 8192 | Lector RAG con citas y abstención, on-device | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | 1,88 B (torre de texto) | no disponible | Modelo generalista con torre de visión y predicción multi-token | Apache-2.0 | Hugging Face |
| Baseline de la app (Qwen3.5-2B Q4_K_M sin ajuste) | 1,88 B | 8192 en la evaluación | Modelo generalista usado como lector sin ajuste | Apache-2.0 | Integrado en Field Atlas |

La comparación directa con el baseline sin ajuste en el conjunto dev muestra la mejora del ajuste: 36,7 % → 85,0 % en respuestas correctas y 47,6 % → 9,5 % en rechazos falsos (v1). No se dispone de comparación con otros lectores pequeños de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo se entrenó solo en inglés y sobre pasajes de una enciclopedia concreta, por lo que puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación: aunque el diseño lo minimiza, la v2 presenta una regresión conocida: 1 de 400 respuestas held-out (0,2 %) contiene un número que no aparece en los pasajes, frente a 0 en v1.
- Afirmaciones mal atribuidas: pese a la mejora, el 18,3 % de las respuestas held-out de v2 contiene al menos una afirmación marcada por la auditoría; no es un modelo libre de errores de atribución.
- Rechazos falsos: el 14,3 % de las respuestas dev de v2 se abstiene cuando debería responder, frente al 9,5 % de v1; el equilibrio entre abstención y cobertura es un compromiso explícito.
- Limitación de idioma: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Limitación de contexto: 8192 tokens y un máximo de 8 pasajes; preguntas que requieran combinar muchos hechos de pasajes distintos (compare, crypto) fallan con más frecuencia.
- Restricciones de licencia: los pesos y el código son Apache-2.0, pero los datos de entrenamiento son CC BY-SA 4.0 y los pasajes conservan sus licencias de origen; el uso comercial de los datos derivados requiere revisar esas condiciones.
- Caveat de producción: el modelo está ajustado para el prompt y el pipeline concretos de Field Atlas (thinking off, temperatura 0, 400 tokens máximos); usarlo fuera de ese formato puede degradar la calidad de las citas y la abstención.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SAFWAAN/fieldatlas-reader-qwen3.5-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/SAFWAAN/fieldatlas-reader-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Field Atlas: https://github.com/0x94t3z/fieldatlas
- Script de evaluación: https://github.com/0x94t3z/fieldatlas/blob/main/tools/evaluation/reader_bench.py
- Commit de llama.cpp usado para la cuantización: https://github.com/ggml-org/llama.cpp/commit/60081bb2b5b3294165a4d67c5cbeebe74c868014
- Bounty de origen: https://poidh.xyz/mainnet/bounty/45
