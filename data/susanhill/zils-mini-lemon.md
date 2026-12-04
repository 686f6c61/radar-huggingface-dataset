# SusanHill/zils-mini-lemon

## Resumen

LemonDecider 4B es un modelo de decisión multimodal construido sobre Qwen3.5-4B y publicado por el usuario SusanHill en Hugging Face. A diferencia de un modelo generativo convencional, no produce texto libre: recibe un estado compartido (texto o JSON) y un conjunto de preguntas con nombre, y devuelve en cada marcador de decisión una distribución de probabilidad sobre las opciones disponibles. Admite tres tipos de pregunta: elección entre candidatos (Choice), probabilidad de una proposición sí/no (Noul) y puntuación sobre 2 a 10 niveles ordenados (Score).

El modelo está pensado como capa de decisión tipada dentro de pipelines: clasificación de intenciones, enrutado, verificación de afirmaciones, moderación, extracción de campos o control de agentes, con salida probabilística calibrada en lugar de texto que hay que parsear. Combina entrada de texto y hasta cuatro imágenes por petición, con un presupuesto por imagen de entre 65.536 y 1.638.400 píxeles.

Técnicamente es un transformer denso de 4.539.265.536 parámetros (4,54 mil millones) con un checkpoint de contexto de 262.144 tokens, aunque el límite de servicio es de 8.192 tokens por petición; las peticiones que lo exceden se dividen bisecando recursivamente la lista de preguntas en lugar de truncarse. La licencia es Apache 2.0 y el repo ocupa 9,1 GB en safetensors con código personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5-4B) con cabecera de decisión tipada |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en checkpoint; 8.192 tokens de límite de servicio por petición |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,5 mil millones de parámetros, y le añade una interfaz de decisión: la petición se codifica como un único prompt conjunto que contiene el estado compartido, cada pregunta con sus opciones y, tras cada una, un marcador de decisión. El modelo emite una distribución de probabilidad en cada marcador, de modo que una sola pasada resuelve varias preguntas a la vez en lugar de requerir generaciones separadas. El esquema de evaluación se denomina `joint-question-inline-readout-v1` y se ejecutó con relectura desactivada, temperatura 0,835655, precisión BF16 con atención SDPA y un tope de 1.638.400 píxeles por imagen.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la model card no los detalla. La innovación destacable es la gestión de contexto largo: en lugar de truncar, el sistema divide recursivamente la lista de preguntas cuando la petición supera los 8.192 tokens de servicio, manteniendo cada subpetición dentro del límite. Las imágenes se adjuntan en orden de lista antes del texto de estado y se redimensionan dentro del presupuesto de píxeles del procesador.

## Capacidades

- Decisión de elección (Choice): selecciona una opción entre varios candidatos y devuelve la probabilidad de cada una.
- Decisión booleana (Noul): devuelve la probabilidad de que una proposición sí/no sea verdadera.
- Puntuación ordinal (Score): evalúa la entrada contra 2 a 10 niveles ordenados y devuelve la probabilidad de cada nivel junto con el nivel esperado, calculado como la suma del índice de nivel (base cero) por su probabilidad.
- Procesamiento multimodal: acepta texto o JSON como estado y hasta cuatro imágenes por petición.
- Múltiples preguntas por petición: resuelve varias decisiones con nombre en una sola codificación conjunta.
- Gestión de contexto largo: bisección recursiva de la lista de preguntas cuando se supera el límite de servicio, sin truncar.
- Servicio HTTP: `model.py --serve` expone la misma petición de decisión en `POST /v1/systemone` y `POST /v1/decisions`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de generación de texto libre, tool calling generativo ni modo de razonamiento explícito; la salida es probabilística y estructurada.

## Casos de uso

- Clasificación de intenciones en atención al cliente: con el tipo Choice se mapea el mensaje del usuario a una intención (por ejemplo, reembolso frente a estado del envío) y se obtiene una probabilidad por clase, útil para umbrales de derivación a humano.
- Enrutado de consultas entre modelos o servicios: el tipo Choice sobre un estado textual permite decidir qué componente atiende cada petición; los resultados de RouterBench (79,93 de calidad seleccionada) indican que el modelo está pensado para este escenario.
- Verificación de afirmaciones y control de alucinaciones: con Noul se obtiene la probabilidad de que una afirmación sea verdadera, y con Score se puntúa la fiabilidad de una respuesta; los resultados en HoVer (88,82 de exactitud) y RAGTruth (84,19 de F1 en la clase alucinada) respaldan este uso.
- Extracción y validación documental multimodal: combinando hasta cuatro imágenes con el estado textual, el modelo responde preguntas de tipo Choice sobre campos de facturas, formularios o documentos escaneados; los resultados en KIE CORD+FUNSD (96,06) y InfographicVQA (96,31) son relevantes aquí.
- Moderación de contenido: el tipo Score permite graduar la severidad de un contenido en niveles ordenados y obtener el nivel esperado como valor continuo, lo que facilita fijar políticas por umbral.
- Control de agentes y llamadas a herramientas: con Noul se decide si procede invocar una herramienta y con Choice se selecciona cuál; los resultados en BFCL (96,40 de exactitud de caso) y When2Call (90,91) apuntan a este uso.
- Automatización de flujos con estado JSON: al aceptar JSON como estado compartido, el modelo puede actuar como nodo de decisión dentro de un orquestador que le pasa el contexto acumulado y recibe decisiones tipadas con probabilidad.

## Benchmarks y rendimiento

Los resultados publicados corresponden al índice público Decision Index 0.3, con dos paneles agregados:

| Panel | LemonDecider 4B | Peticiones |
|---|---:|---:|
| Text | 64,25 | 140.178 |
| Vision | 72,349 | 12.210 |

El índice de texto agregado (ponderado) es de 72,64 en la variante sin skill y 64,25 en la variante con skill. Selección de resultados por conjunto de datos:

| Dataset | Métrica | Sin skill | Con skill |
|---|---|---:|---:|
| BFCL | exactitud de caso | 96,40 | 95,14 |
| API-Bank | exactitud | 82,09 | 81,74 |
| BANKING77 | macro-F1 | 93,21 | 93,12 |
| CLINC150+OOS | macro-F1 | 95,02 | 94,99 |
| ContractNLI | macro-F1 | 86,95 | 81,13 |
| MMLU | exactitud | 81,20 | 74,93 |
| GPQA Diamond | exactitud | 52,04 | 36,05 |
| ARC-Challenge | exactitud | 95,99 | 94,65 |
| HellaSwag | exactitud | 95,51 | 94,01 |
| GSM8K | exactitud | 64,94 | 58,01 |
| MMLU-Pro | exactitud | 64,16 | 59,69 |
| HLE | exactitud | 12,57 | 0,00 |
| SimpleBench | exactitud | 20,00 | 4,00 |
| RAGTruth (alucinación) | F1 clase alucinada | 84,19 | 67,22 |
| HoVer | exactitud | 88,82 | 77,64 |
| When2Call | exactitud MCQ | 90,91 | 87,88 |

Resultados de visión destacados:

| Dataset | Exactitud | Skill |
|---|---:|---:|
| CV-Bench | 86,85 | 78,31 |
| InfographicVQA | 96,31 | 95,08 |
| KIE (CORD+FUNSD) | 96,06 | 93,52 |
| Winoground | 91,75 | 83,50 |
| RealWorldQA | 80,65 | 68,37 |
| BLINK | 73,57 | 59,08 |
| MMMU-Pro vision | 45,14 | 37,08 |

No se han publicado comparaciones directas con modelos de referencia en la información disponible; los datos anteriores son los reportados por el autor en la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9 GB solo para pesos (4,54 B × 2 bytes), más overhead de activaciones, caché KV y procesador de visión; el repo completo ocupa 9,1 GB.
- GPU recomendadas: A100 o H100 para despliegues de producción con concurrencia; L40S o RTX 6000 Ada como alternativas de coste medio.
- GPU de consumo: cabe en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5090) en BF16; en tarjetas de 12 GB requeriría cuantización, que no está documentada por el autor.
- Opciones de despliegue: el paquete incluye `model.py` con una clase `DecisionModel` y un modo `--serve` que expone `POST /v1/systemone` y `POST /v1/decisions`; requiere Python 3.12 y las versiones fijadas en `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación se realizó en BF16 con atención SDPA y temperatura 0,835655, pero no se publican cifras de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider 4B | 4,54 B | 262.144 en checkpoint; 8.192 de servicio | Decisión tipada multimodal sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | No disponible | Modelo generativo multimodal | No disponible | Hugging Face |
| Modelos de clasificación y enrutado dedicados | Variable, habitualmente < 1 B | Corto | Clasificación supervisada | Variable | Hugging Face |

La comparación con modelos generativos de tamaño similar no es directa: LemonDecider no genera texto y sus métricas se miden sobre tareas de decisión, no sobre generación abierta. Frente a clasificadores dedicados, ofrece salida probabilística multi-pregunta y entrada multimodal en un solo modelo, a costa de un tamaño mucho mayor. No se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: cualquier caso de uso que requiera respuestas redactadas necesita un modelo generativo adicional.
- El límite de servicio es de 8.192 tokens por petición, muy inferior al contexto de 262.144 tokens del checkpoint; las peticiones largas se dividen en varias subpeticiones, lo que puede alterar la coherencia entre preguntas relacionadas.
- Solo admite hasta cuatro imágenes por petición y un máximo de 1.638.400 píxeles por imagen.
- Los resultados en tareas de razonamiento complejo son bajos: HLE 12,57, SimpleBench 20,00 y MMMU-Pro vision 45,14; no es adecuado como sustituto de un modelo de razonamiento.
- La diferencia entre la variante con skill y sin skill es muy grande en varios conjuntos (por ejemplo, SGD/SGD-X 51,52 frente a 19,33, o Humicroedit 63,96 frente a 27,93), lo que indica sensibilidad al formato de las preguntas y exige validación en el dominio de destino.
- Riesgo de alucinación en las decisiones: aunque el modelo devuelve probabilidades, estas no están calibradas de forma verificable de forma independiente; conviene aplicar umbrales y revisión humana en decisiones críticas.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-4B hereda los sesgos de su modelo base y de sus datos de entrenamiento, no especificados.
- Idiomas soportados: no disponibles; la evaluación publicada es en inglés, por lo que el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo incluye código personalizado (`custom_code`) y depende de las versiones fijadas en `requirements.txt`; conviene auditar el código antes de desplegarlo en producción.
- El modelo tiene 32 descargas y 0 likes en el momento de la consulta, y su card no documenta el proceso de entrenamiento ni la composición de datos; la trazabilidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-mini-lemon
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
