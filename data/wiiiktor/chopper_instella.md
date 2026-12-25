# wiiiktor/chopper_instella

## Resumen

Chopper para Instella es una adaptación de compresión de contexto construida sobre AMD Instella-MoE-16B-A3B-Base, un modelo de mezcla de expertos de 16.000 millones de parámetros totales y 3.000 millones activos. La desarrolla el usuario wiiiktor y su objetivo es reducir drásticamente el texto de entrada en pipelines de generación aumentada por recuperación (RAG): en lugar de que el modelo de respuesta lea todos los pasajes recuperados, una "rebanada" del propio Instella selecciona únicamente los fragmentos relevantes, que se arrastran como citas literales sin reescribir.

Técnicamente, la rebanada conserva las 16 cabezas de atención y el experto compartido de todas las capas del modelo base (936 millones de pesos, sin expertos enrutados) y añade sobre ella un LoRA de rango 128 con 119 millones de parámetros y una cabeza lineal de decisión KEEP. El resultado no genera texto nuevo: marca cada token como conservar o descartar y devuelve los tramos "chops". En las pruebas del autor, estos chops ocupan el 4,9 % del texto de 20 pasajes y mejoran la precisión de las respuestas del modelo base del 50,8 % al 64,2 %.

Su relevancia ahora reside en que ataca la "context rot" (pérdida de calidad al alargar el contexto) usando el propio modelo que responde, sin un compresor externo, y además reduce el cómputo: 162 ms frente a 270 ms en un L40S con 20 pasajes. La licencia es AMD ResearchRAIL (solo investigación) y el repositorio es muy reciente y con escaso tráfico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Instella-MoE-16B-A3B) con rebanada propia y LoRA r128 |
| Parametros totales | No aplica al adaptador: el modelo base tiene 16.000 millones (16B); la rebanada del chopper suma 936 millones de pesos |
| Parametros activos | 3.000 millones en el modelo base (A3B); la rebanada usa 936M (41% de lo que el base usa por token) |
| Longitud de contexto | No disponible (no se indica en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el dataset de entrenamiento es en inglés según la model card) |
| Licencia | AMD ResearchRAIL (solo investigación); heredada de Instella-MoE |
| Formato de pesos | safetensors (chopper_instella.safetensors; LoRA en fp32, cabezas keep.weight/keep.bias, índices idx.<layer>.heads/neurons) |

Además, el repo incluye un componente complementario, `answerer/answerer.safetensors`, con un LoRA r16 de 14,3 millones de parámetros sobre las proyecciones de atención y el experto compartido del Instella completo.

## Arquitectura y entrenamiento

La rebanada del chopper reutiliza las 16 cabezas de atención y el experto compartido de todas las capas de AMD Instella-MoE-16B-A3B-Base, sin ningún experto enrutado. Sobre esa base congelada se entrenan un LoRA de rango 128 (119M parámetros) y una cabeza lineal KEEP. El modelo lee la pregunta y los pasajes recuperados dos veces (segunda lectura) y clasifica cada token como keep o drop; los tramos conservados son los chops, citas exactas. Una segunda ronda permite buscar un hecho ausente con el formato `Searching for: <pregunta>` y `Already found: <chops>`, y conserva únicamente el hecho que falta.

El entrenamiento se hizo con 234.428 filas: 209.695 de primera ronda (incluidas 102.654 filas del chopper universal mmBERT-small más preguntas nuevas en inglés) y 24.733 de segunda ronda, eliminando las preguntas de test y sus pasajes gold. Fue una época, 39.071 pasos de 6 filas, en una RTX 5090 durante unas 17 horas, con AdamW, lr 1.1e-4 para el LoRA y 1e-3 para la cabeza KEEP, 100 pasos de warm-up, decaimiento lineal en el último 25 % y pérdida BCE ponderada (0,15 en tokens conservados, 0,85 en descartados).

El añadido answerer (LoRA r16 sobre toda la atención y el experto compartido del Instella completo) decide entre `ANSWER` o `SEARCH: <pregunta>` a partir de notas con chops ya recolectados; se entrenó con 37.493 filas en una pasada (unas 3,5 horas en RTX PRO 6000) y alcanza el 99 % de ANSWER con notas completas y el 52 % de SEARCH con un hecho ausente (F1 por palabra 0,78 en la pregunta generada).

## Capacidades

- Compresión de contexto para RAG: selecciona citas literales exactas (chops) de pasajes recuperados, sin reescritura.
- Doble lectura de la pregunta y los pasajes para marcar tokens como conservar o descartar.
- Segunda ronda de búsqueda: detecta hechos ausentes y formula una consulta de seguimiento, conservando solo lo nuevo.
- Integración con el modelo base de respuesta (Instella-MoE-16B-A3B) para responder a partir de los chops.
- Añadido answerer que decide autónomamente entre responder o seguir buscando (multi-step / agente sencillo).
- Validación de ahorro de contexto: los chops suelen representar alrededor del 4,9 % del texto original en entornos de 20 pasajes.
- No genera texto libre en la tarea de compresión; no hay indicios de vision, audio ni tool calling estándar en la información disponible.

## Casos de uso

- Chatbot de atención al cliente con base de conocimiento: insertar el chopper delante de Instella permite leer solo las frases relevantes de 20 pasajes, manteniendo la precisión de respuesta pese a la longitud del contexto.
- Búsqueda documental legal o técnica (multi-hop): para preguntas de 1 a 4 saltos, los chops conservan las oraciones exactas que contienen los hechos, con F1 de 0,669 en el conjunto de 400 preguntas y 0,752 cuando solo se usan 2-6 pasajes.
- Pipeline de QA en tubos de generación de informes: los chops reducen el texto a procesar (4,9 %) y aceleran la respuesta: 162 ms frente a 270 ms en L40S con 20 pasajes.
- Agente de investigación con búsqueda iterativa: el añadido answerer emite `SEARCH: <pregunta>` cuando falta un hecho y la segunda ronda recupera solo lo que faltaba, mejorando el bucle de respuesta del 64,2 % al 68,0 % en las pruebas del autor.
- Evaluación de sistemas RAG en investigación: útil para medir el efecto de la compresión sobre la exactitud de respuestas con unos requisitos de VRAM muy bajos (unos 3 GB para la rebanada).
- Prototipado académico de "context rot": el autor muestra que el texto completo pierde exactitud al crecer (50,8 % con 20 pasajes, 45,2 % con 48) mientras los chops conservan la precisión (64,2 % y 64,8 % respectivamente).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de test de 400 preguntas multi-hop, 20 pasajes por pregunta; F1 por caracteres):

| Condición | Chop F1 | Precision / Recall | Texto conservado |
|---|---|---|---|
| 20 pasajes | 0,669 | 0,65 / 0,69 | 4,9 % |
| 2-6 pasajes | 0,752 | 0,81 / 0,70 | 17,9 % |
| Ronda 2 (buscar lo que falta) | 0,689 | 0,62 / 0,78 | 4,5 % (chops previos conservados de nuevo: 2,8 %) |
| Comparativa: chopper universal mmBERT-small, 20 pasajes | 0,53 | no disponible | no disponible |
| Comparativa: MiniCPM3-4B 20 % slice, 20 pasajes | 0,24 | no disponible | no disponible |

Exactitud de respuestas (modelo base few-shot, corregido por gpt-5.6-luna):

| Entrada al modelo que responde | Correctas |
|---|---|
| Todos los 20 pasajes | 50,8 % |
| Chops de los 20 pasajes | 64,2 % |
| Todos los 48 pasajes (28 aleatorios extra) | 45,2 % |
| Chops de los 48 pasajes | 64,8 % |
| Solo las oraciones gold (cota superior) | 83,0 % |

Bucle completo con y sin el añadido answerer:

| Configuración | Instella few-shot | Con add-on |
|---|---|---|
| Una ronda de chops y respuesta | 64,2 % | 64,8 % |
| Bucle answer o search, hasta 2 búsquedas | 64,5 % | 68,0 % (+3,2 ± 2,3) |
| Notas perfectas (oraciones gold) | 74,0 % | 82,8 % |
| Notas perfectas menos un hecho | 67,5 % | 72,5 % |

Velocidad en L40S con 20 pasajes: el modelo completo leyendo todo tarda 270 ms; la rebanada leyendo dos veces más el modelo completo leyendo solo los chops tarda 162 ms. No constan resultados de MMLU, HumanEval, GSM8K ni benchmarks generales.

## Requisitos de hardware

- VRAM estimada: la rebanada ocupa aproximadamente 3 GB en GPU; el modelo base completo requiere unos 32 GB de RAM en CPU (bf16) según la model card.
- El ejemplo de uso carga el modelo base en CPU y la rebanada en GPU, por lo que bastan unos 3 GB de VRAM dedicada para la compresión.
- GPU recomendadas: L40S (usada en las mediciones de latencia) y RTX 5090 (usada para el entrenamiento); para inferencia del modelo base completo se necesita hardware con ~32 GB o cuantización, no especificada.
- Cabe en GPU de consumo en el caso de la rebanada (3 GB), aunque el modelo base sigue necesitando CPU con ~32 GB o una GPU grande.
- Opciones de despliegue: no se indica soporte explícito de vLLM, llama.cpp, Ollama o TGI; la integración documentada es mediante la clase `InstellaChopper` del repositorio GitHub (`integrated/instella_chopper.py`).
- Latencia estimada: 162 ms por consulta de compresión + respuesta en L40S con 20 pasajes (frente a 270 ms sin compresión).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (chop F1, 20 pasajes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper para Instella (este) | Rebanada de 936M sobre base de 16B | No disponible | 0,669 | AMD ResearchRAIL (solo investigación) | Hugging Face: wiiiktor/chopper_instella |
| Chopper universal mmBERT-small | No disponible | No disponible | 0,53 | MIT | Hugging Face: wiiiktor/chopper_mmbert |
| MiniCPM3-4B 20 % slice (primer chopper integrado) | Rebanada al 20 % de MiniCPM3-4B | No disponible | 0,24 | No disponible | No disponible |

La ventaja del chopper de Instella es que reutiliza el mismo modelo que responde, lo que evita un compresor externo, pero está lastrado por la licencia solo de investigación; la alternativa del autor (`chopper_mmbert`, MIT) es la opción recomendada para uso comercial.

## Limitaciones y advertencias

- Licencia AMD ResearchRAIL: uso comercial restringido o prohibido; el propio autor recomienda usar el chopper universal mmBERT (MIT) para uso comercial.
- No disponible lista de sesgos ni evaluación de seguridad.
- Riesgo de omisión: los chops se quedan en el 4,9 % del texto, por lo que hechos relevantes pueden quedar fuera si el clasificador falla; la recall es de 0,69 (0,70 en 2-6 pasajes).
- El añadido answerer aún busca con poca frecuencia: con un hecho ausente solo emite SEARCH el 52 % de las veces, aunque un reentrenamiento con ponderación 2,86x no mejoró las respuestas del bucle (67,2 % frente a 68,0 %).
- El entrenamiento y la evaluación del autor son en inglés y sobre un conjunto de test propio de 400 preguntas; la generalización a otros dominios e idiomas no está validada.
- La exactitud se corrigió con un modelo externo (gpt-5.6-luna), lo que introduce sesgo del juez.
- El repositorio es muy reciente y con pocas descargas (17) y ningún like: robustez, mantenimiento y soporte por parte de la comunidad no están demostrados.
- La implementación depende de las cabezas y el experto compartido del Instella base concreto; cambiar de checkpoint o de cuantización puede invalidar los índices y el LoRA.
- No consta que el componente esté integrado en servidores de inferencia estándar (vLLM, TGI, Ollama) ni en pipelines de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiiiktor/chopper_instella
- Código y detalles: https://github.com/wiiiktor/chopper_demo (`integrated/instella_chopper.py`)
- Modelo base: https://huggingface.co/amd/Instella-MoE-16B-A3B-Base
- Chopper universal (uso comercial, MIT): https://huggingface.co/wiiiktor/chopper_mmbert
- Licencia: archivo `LICENSE` en el repositorio de Hugging Face (AMD ResearchRAIL)
- Paper, blog y demos: no disponibles en la información proporcionada.
