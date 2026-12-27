# tbluhm/Tatubola-1-GGUF

## Resumen
Tatubola-1-GGUF es la versión cuantizada en formato GGUF del modelo Tatubola-1, un modelo de decisión en portugués brasileño desarrollado por tbluhm. A diferencia de un modelo conversacional, no genera texto libre: recibe una consulta y un conjunto cerrado de opciones, y devuelve la probabilidad de cada opción. Está especializado en tareas de enrutamiento de consultas, clasificación de intención, detección de ambigüedad, solicitud de aclaración y selección de base de conocimiento.

Su relevancia actual radica en que permite ejecutar un modelo de aproximadamente 4.300 millones de parámetros en CPU mediante llama.cpp, sin necesidad de GPU, con un tamaño de archivo de 2,8 GB (Q4_K_M) o 4,6 GB (Q8_0). El adaptador LoRA del modelo original ya está fusionado en el modelo base S5-nano. Según la model card, en la tarea principal de decisión sobre 281 preguntas, la versión Q8 alcanza un 90,7 % de acierto y 65,6 % de F1 macro, prácticamente igual al modelo original, mientras que Q4 obtiene un 89,7 % de acierto y 61,6 % de F1 macro.

El modelo está orientado a sistemas de atención al cliente, asistentes de búsqueda y pipelines de clasificación en portugués, donde se necesita una decisión binaria o multiclase de bajo coste computacional. La licencia Apache 2.0 facilita su integración en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base S5-nano; transformador según la model card) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | portugués (pt, pt-br); la model card incluye una evaluación en inglés de los benchmarks |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Tatubola-1-GGUF es una cuantización del modelo Tatubola-1, a su vez construido sobre el modelo base S5-nano con un adaptador LoRA ya fusionado. La model card no detalla la arquitectura interna del modelo base (si es un transformador estándar, híbrido u otra variante), por lo que este dato no está disponible. El parámetro total de pesos indicado en los metadatos del Hub es de 4.326.350.848.

El modelo está entrenado específicamente para tareas de decisión en portugués brasileño: decidir qué hacer con una consulta, si es necesario solicitar aclaración, qué base de conocimiento usar y si dos entidades son la misma. La model card indica que la decisión 1 se mide con cuatro lecturas por decisión y un prompt de aproximadamente 900 tokens de entrada. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Las cuantizaciones Q4_K_M y Q8_0 se generaron con el método imatrix de llama.cpp, según las etiquetas del repositorio.

## Capacidades
- Decisión multiclase sobre opciones cerradas: devuelve probabilidades para cada opción, no texto libre.
- Enrutamiento de consultas (query routing): determina si una consulta se puede responder, si requiere aclaración y qué base de conocimiento utilizar.
- Detección de ambigüedad y solicitud de aclaración.
- Clasificación de intención y texto en portugués brasileño.
- Evaluación de si dos entidades son la misma.
- Clasificación fuera de alcance (out-of-scope) en portugués e inglés según los benchmarks proporcionados.
- Ejecución en CPU mediante llama.cpp, sin GPU.
- No es un modelo conversacional ni de generación de texto: la model card advierte explícitamente de que no debe usarse como modelo de chat.
- No dispone de soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso
- Enrutamiento de consultas en un chatbot de atención al cliente: el modelo recibe la pregunta del usuario y las opciones de decisión (responder, aclarar, derivar a base concreta) y devuelve la probabilidad de cada una; es adecuado porque su entrenamiento está orientado específicamente a esta tarea en portugués.
- Detección de consultas fuera de alcance: se utiliza como filtro previo en un pipeline para descartar preguntas que el sistema no debe responder; según los benchmarks, alcanza un 88,5 % de acierto en CLINC150 en portugués con Q4.
- Solicitud de aclaración en asistentes de búsqueda: cuando el modelo detecta ambigüedad, activa un flujo de preguntas aclaratorias antes de llamar al buscador; su F1 macro en ClariQ es de 40,1 en portugués con original y Q8, y de 42,2 con Q4, lo que permite integrarlo como una señal auxiliar más que como único criterio.
- Selección de base de conocimiento en sistemas RAG: decide a qué base o índice dirigir una consulta; en la tarea de selección de base obtiene un 92,0 % de acierto y 83,5 % de F1 macro con Q8.
- Resolución de entidades en pipelines de datos: determina si dos menciones corresponden a la misma entidad; logra un 98,0 % de acierto y 97,4 % de F1 macro con Q8, lo que lo hace adecuado para deduplicación y normalización de registros en portugués.
- Clasificación de intención en ventas y dominios fuera del entrenamiento: con un 97,4 % de acierto en una tarea de dominio no visto, puede usarse para clasificar leads o consultas comerciales en entornos de CPU de bajo presupuesto.
- Despliegue en servidores sin GPU: con 2,8 GB de archivo Q4_K_M y un tiempo mediano de 7,75 s por decisión en un Intel Core i9-13900K con 24 hilos, es viable en máquinas modestas de CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

Los resultados publicados por el autor se refieren a Tatubola-1 y sus cuantizaciones. Se muestran acierto / F1 macro en porcentaje.

| Prueba | Preguntas | Original | Q8_0 | Q4_K_M |
|---|---|---|---|---|
| Qué hacer con la pregunta | 281 | 90,7 / 66,0 | 90,7 / 65,6 | 89,7 / 61,6 |
| Qué base usar | 238 | 92,0 / 83,5 | 92,0 / 83,5 | 91,2 / 82,3 |
| ¿Misma entidad? | 151 | 98,0 / 97,4 | 98,0 / 97,4 | 99,3 / 99,1 |
| Ventas, dominio fuera de entrenamiento | 78 | 97,4 / 97,6 | 97,4 / 97,6 | 97,4 / 97,6 |
| Fuera de alcance (CLINC150, portugués) | 600 | 89,5 / 89,5 | 89,3 / 89,3 | 88,5 / 88,5 |
| Ambigüedad (CLAMBER, portugués) | 600 | 53,3 / 42,5 | 53,2 / 42,4 | 55,0 / 48,7 |
| Aclaración (ClariQ, portugués) | 112 | 42,9 / 40,1 | 42,9 / 40,1 | 45,5 / 42,2 |
| Fuera de alcance (CLINC150, inglés) | 600 | 87,3 / 87,3 | 87,2 / 87,1 | 88,8 / 88,8 |
| Ambigüedad (CLAMBER, inglés) | 600 | 53,2 / 40,9 | 53,2 / 40,9 | 54,5 / 44,7 |
| Aclaración (ClariQ, inglés) | 112 | 33,0 / 32,1 | 36,6 / 35,1 | 48,2 / 44,2 |

La model card indica que la decisión 1 se midió en CPU, mientras que el resto de pruebas se ejecutaron en GPU con los mismos archivos y lector; en 331 preguntas medidas de ambas formas, 330 dieron la misma decisión. También advierte de que en CLAMBER y ClariQ los resultados están cerca del azar o varían con pocas preguntas.

En la comparativa publicada por el autor (solo tarea 1, qué hacer con la pregunta, y ventas, con acierto / F1 macro):

| Modelo | Qué hacer | Ventas |
|---|---|---|
| Claude Opus 5.5 | 91,8 / 71,1 | no medido |
| Tatubola-1 original | 90,7 / 66,0 | 97,4 / 97,6 |
| Tatubola-1 Q8 | 90,7 / 65,6 | 97,4 / 97,6 |
| GPT-6 Astra | 88,6 / 67,0 | no medido |
| Tatubola-1 Q4 | 89,7 / 61,6 | 97,4 / 97,6 |
| gpt-oss-120b | 85,8 / 56,5 | 93,6 / 90,7 |
| gpt-oss-20b | 85,4 / 55,8 | 93,6 / 93,3 |
| Ministral 3 8B | 90,7 / 53,3 | 79,5 / 77,1 |
| Gemma 3 27B | 76,5 / 47,8 | 93,6 / 93,4 |
| Qwen3 32B | 83,3 / 46,8 | 89,7 / 89,1 |
| Mistral Large 3 | 85,4 / 46,6 | 92,3 / 87,9 |
| S5-nano (modelo base) | 66,2 / 41,1 | 75,6 / 72,1 |
| DeepSeek V3.2 | 69,8 / 40,1 | 84,6 / 84,4 |
| Claude Haiku 5.5 | 66,9 / 38,2 | 85,9 / 71,2 |
| Gemma 3 4B | 77,2 / 28,1 | 57,7 / 38,6 |

La model card señala que Tatubola-1 tiene ventaja en esta tabla porque fue entrenado específicamente para esta tarea y este dominio, mientras que los demás solo recibieron las instrucciones.

## Requisitos de hardware
- VRAM estimada: 0 GB en el modo CPU documentado. En GPU, el archivo Q4_K_M ocupa 2,8 GB y el Q8_0 4,6 GB, por lo que la VRAM necesaria es al menos el tamaño del archivo más la sobrecarga de contexto y del runtime.
- GPU recomendadas: la model card no recomienda GPU concretas; indica que las pruebas complementarias se ejecutaron con llama.cpp en GPU. El modelo original en GPU ocupa 9,3 GB más 39 MB.
- Compatibilidad con GPU de consumo: tanto Q4_K_M (2,8 GB) como Q8_0 (4,6 GB) caben en GPUs de consumo con 6-8 GB de VRAM, aunque el caso de uso principal documentado es CPU.
- Opciones de despliegue: llama.cpp (con el script de lectura `decisor_gguf.py`), y etiquetado como `endpoints_compatible` en el Hub.
- Latencia y throughput: mediana de 7,75 s por decisión con Q4_K_M y 16,5 s con Q8_0, en un Intel Core i9-13900K con 24 hilos, con aproximadamente 900 tokens de entrada y cuatro lecturas por decisión. En máquinas con menos núcleos se espera mayor latencia. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal (acierto / F1 macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tatubola-1-GGUF Q8_0 | ~4,3 mil millones | no disponible | 90,7 / 65,6 | Apache 2.0 | GGUF en Hugging Face |
| Tatubola-1-GGUF Q4_K_M | ~4,3 mil millones | no disponible | 89,7 / 61,6 | Apache 2.0 | GGUF en Hugging Face |
| S5-nano (base) | no disponible | no disponible | 66,2 / 41,1 | no disponible | modelo base de Tatubola-1 |
| Ministral 3 8B | ~8 mil millones | no disponible | 90,7 / 53,3 | no disponible | modelo generalista evaluado con instrucciones |
| gpt-oss-20b | ~20 mil millones | no disponible | 85,4 / 55,8 | no disponible | modelo generalista evaluado con instrucciones |

La comparación con modelos generalistas no es equivalente en condiciones: Tatubola-1 fue entrenado para la tarea concreta y el resto recibió únicamente instrucciones, según indica el autor. Los modelos generalistas tienen capacidades conversacionales y de generación que Tatubola-1 no ofrece.

## Limitaciones y advertencias
- No es un modelo generativo ni conversacional: devuelve probabilidades sobre opciones cerradas; usarlo como modelo de chat produce resultados no válidos, según advierte la model card.
- En CLAMBER (ambigüedad) y ClariQ (aclaración), los resultados están cerca del azar (por ejemplo, 53,3 % de acierto y 42,5 % de F1 macro en CLAMBER portugués), por lo que estas capacidades no son fiables como decisión única.
- Los resultados en Q4_K_M pueden ser ligeramente superiores a los del original en algunas pruebas (por ejemplo, 99,3 frente a 98,0 en identidad de entidad), pero la model card lo atribuye a variaciones introducidas por la cuantización y no a una mejora real.
- La evaluación en inglés muestra rendimientos inferiores a los del portugués, especialmente en aclaración (33,0 % original frente a 42,9 % en portugués); el modelo está orientado a portugués brasileño.
- Tres clases de decisión tienen solo 9 o 10 preguntas en el conjunto de evaluación, por lo que el F1 macro es sensible a pocos errores.
- Las latencias documentadas corresponden a un hardware de CPU de gama alta con 24 hilos; en máquinas modestas la latencia será significativamente mayor.
- No se documentan sesgos específicos, riesgos de alucinación ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- No se detalla la longitud de contexto soportada, lo que supone un riesgo para entradas largas.

## Enlaces
- Hugging Face de Tatubola-1-GGUF: https://huggingface.co/tbluhm/Tatubola-1-GGUF
- Hugging Face del modelo original Tatubola-1: https://huggingface.co/tbluhm/Tatubola-1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Script de lectura mencionado en la model card: `decisor_gguf.py` (sin enlace disponible)
