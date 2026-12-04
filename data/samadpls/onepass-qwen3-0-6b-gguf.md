# samadpls/onepass-qwen3-0.6b-GGUF

## Resumen

onepass-qwen3-0.6b-GGUF es la distribucion en formato GGUF del modelo de decision tipada onepass-decision-qwen3-0.6b, desarrollado por samadpls sobre la base de Qwen3-0.6B. No es un modelo generativo al uso: recibe un texto de estado y un conjunto de preguntas tipadas (si/no, eleccion unica o nivel en una escala) y devuelve, en un unico forward pass, una distribucion de probabilidad calibrada para cada respuesta posible de todas las preguntas simultaneamente. Al leer las respuestas directamente de los logits en lugar de generar tokens, la salida nunca puede estar mal formada.

El modelo parte de Qwen3-0.6B (596.049.920 parametros totales) y anade un adaptador LoRA de aproximadamente 20 millones de parametros entrenados especificamente para esta tarea. Se entreno sobre 68.061 textos con 138.928 preguntas provenientes de 19 conjuntos de datos abiertos (NLI, analisis de sentimiento, spam, clasificacion de intenciones, moderacion de contenido, entre otros), y se calibro sobre la proporcion de anotadores humanos que eligieron cada respuesta en lugar de una unica etiqueta.

Su relevancia actual reside en que ofrece una alternativa determinista y barata a los LLM generativos para tareas de clasificacion y enrutado en produccion: con 0,6B de parametros, salida estructurada garantizada y probabilidades calibradas, encaja en pipelines de agentes, moderacion o triaje de tickets donde la latencia y la fiabilidad del formato son criticas. La licencia Apache-2.0 y el formato GGUF facilitan su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con adaptador LoRA para decision tipada; inferencia por lectura de logits, sin generacion |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el repositorio incluye al menos Q8_0 (8 bits) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y el runtime onepass) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura transformer decoder de Qwen3-0.6B y sobre ella aplica un adaptador LoRA (unos 20M de parametros entrenados) que transforma el modelo en un clasificador de decisiones tipadas. En lugar de generar texto, el modelo puntua cada criterio de cada pregunta y normaliza esos puntajes en probabilidades, de modo que todas las preguntas se resuelven en un solo forward pass. La temperatura de calibracion aplicada es 1.0.

El entrenamiento utilizo 68.061 textos anotados con 138.928 preguntas, agregados a partir de 19 datasets abiertos que cubren inferencia de lenguaje natural (MultiNLI, WANLI, UNLI, BoolQ), analisis de sentimiento y emociones (GoEmotions, Measuring Hate Speech, BRIGHTER), moderacion (Civil Comments, Hate Speech Offensive), parafrasis (PAWS), spam (SMS Spam Collection), clasificacion de intenciones (Banking77, CLINC OOS), topicos (DBpedia14), verificacion factual (VitaminC), preferencias (HelpSteer2) y conjuntos sinteticos de decisiones tipadas. La innovacion clave es la calibracion sobre la distribucion de anotadores humanos: el objetivo no es predecir una etiqueta unica, sino estimar la proporcion de personas que elegirian cada respuesta, lo que produce probabilidades con mejor ECE y Brier que un clasificador convencional.

## Capacidades

- Decision tipada: responde preguntas de tipo si/no, eleccion unica entre opciones y seleccion de nivel en una escala.
- Salida probabilistica calibrada por pregunta, en un unico forward pass y sin generacion de texto.
- Formato de salida garantizado: al leer logits, la respuesta no puede ser invalida ni mal formada.
- Procesamiento por lotes de multiples preguntas sobre un mismo texto de estado.
- Clasificacion de intenciones, sentimiento, emociones, toxicidad, spam, topicos y verificacion de soporte factual.
- Enrutado de tickets y decisiones de flujo en agentes (traza de agente, servicio al cliente, facturas, incidentes de seguridad).
- Capacidades multilingues: limitadas al ingles.
- No soporta tool calling ni generacion de texto libre; es un modelo de decision, no un asistente conversacional.

## Casos de uso

- Triaje de tickets de soporte: dado el texto de una reclamacion, el modelo devuelve en una sola pasada la probabilidad de que requiera reembolso y el equipo adecuado (facturacion, tecnico), como muestra el ejemplo de la model card con probabilidades de 0,96 y 0,98.
- Moderacion de contenido: clasificacion de comentarios por toxicidad, odio o emociones con umbrales ajustables gracias a las probabilidades calibradas, integrable en pipelines de revision.
- Enrutado en agentes: decidir si una traza de agente debe escalarse, si una accion requiere confirmacion o que herramienta conviene invocar, a partir de preguntas tipadas sobre el estado de la conversacion.
- Deteccion de spam y clasificacion de mensajes: uso sobre SMS o mensajes cortos para etiquetar spam, intencion o categoria con un modelo de 0,6B desplegable en local.
- Verificacion de respuestas en RAG: comprobar si una respuesta generada esta respaldada por el contexto recuperado (tipo si/no), util como filtro de alucinaciones antes de mostrar la respuesta.
- Clasificacion de intenciones en asistentes: sobre conjuntos como Banking77 o CLINC, para dirigir consultas a la rama de dialogo o al especialista adecuado.
- Evaluacion de calidad de resumenes: puntuar la calidad de un resumen en una escala, con probabilidades que reflejan el desacuerdo entre anotadores humanos.

## Benchmarks y rendimiento

Resultados sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions, con las formulas del script oficial del benchmark. Precision: mayor es mejor; KL, Brier y ECE: menor es mejor.

| Modelo | Precision | KL respecto a gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-0.6B sin ajuste | 0.311 | 0.888 | 0.428 | 0.306 |
| Frecuencias de etiqueta del train (ignora la entrada) | 0.481 | 0.327 | 0.181 | 0.036 |
| onepass 0.6B | 0.601 | 0.270 | 0.154 | 0.049 |

Precision por tipo de pregunta y flujo (onepass 0.6B):

| Categoria | Precision |
|---|---|
| Si/no | 0.737 |
| Eleccion unica | 0.518 |
| Seleccion de nivel | 0.561 |
| Trazas de agente | 0.564 |
| Servicio al cliente | 0.630 |
| Facturas | 0.614 |
| Incidentes de seguridad | 0.596 |

Conjuntos humanos no vistos en entrenamiento (precision antes y despues del ajuste):

| Conjunto | Respuesta mas comun | Antes | Despues |
|---|---|---|---|
| CondaQA (negacion, si/no) | 0.483 | 0.455 | 0.563 |
| Cosmos QA (sentido comun, eleccion unica) | 0.260 | 0.282 | 0.373 |
| SummEval (calidad de resumen, nivel) | 0.651 | 0.504 | 0.265 |
| RAGTruth (respuesta respaldada, si/no) | 0.768 | 0.704 | 0.752 |

La model card senala que la precision es mixta entre conjuntos, pero que las probabilidades mejoran en los cuatro (el KL respecto a gold cae en todos).

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 de un modelo de 0,6B ocupa aproximadamente 0,6-0,7 GB; con overhead del runtime, cabe holgadamente en menos de 2 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM, e incluso en sistemas integrados.
- Opciones de despliegue: runtime onepass (paquete onepassai con servidor HTTP en el puerto 8000 y endpoint /v1/systemone), llama.cpp para el fichero GGUF, y el adaptador LoRA original via transformers si se prefiere.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo y la ausencia de generacion autoregresiva, la latencia por peticion es muy baja (un unico forward pass), aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| onepass 0.6B (este) | 0,6B (20M entrenados) | no disponible | Decision tipada probabilistica | Apache-2.0 | GGUF, LoRA |
| onepass 1.7B | 1,7B | no disponible | Decision tipada probabilistica | Apache-2.0 | GGUF |
| Qwen3-0.6B base | 0,6B | no disponible | LLM generativo general | Apache-2.0 | safetensors, GGUF |
| Clasificadores BERT pequenos (p. ej. DistilBERT) | ~66M | 512 tokens | Clasificacion de etiqueta unica | Apache-2.0 / MIT | safetensors, ONNX |

Frente a Qwen3-0.6B base, onepass mejora la precision de 0,311 a 0,601 en el benchmark de decisiones tipadas y ofrece probabilidades calibradas en lugar de texto generado. Frente a clasificadores BERT pequenos, onepass maneja multiples preguntas tipadas en una sola pasada y devuelve distribuciones en lugar de una etiqueta unica, aunque con mayor tamano. No se dispone de comparativas con otros modelos de decision tipada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- No es un modelo generativo: no produce texto libre, no soporta tool calling y no debe usarse como asistente conversacional.
- La precision es desigual: 0,518 en eleccion unica y 0,265 en SummEval (por debajo de la linea base de respuesta mas comun, 0,651), por lo que conviene validar por tipo de tarea antes de produccion.
- Riesgo de sesgo heredado de los datasets de entrenamiento (moderacion, emociones, hate speech), que pueden reflejar sesgos demograficos o culturales de las anotaciones originales.
- Las probabilidades estan calibradas sobre la distribucion de anotadores de los conjuntos de entrenamiento; en dominios muy distintos la calibracion puede degradarse.
- La longitud de contexto no esta documentada; textos muy largos pueden truncarse sin aviso.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento para usos sensibles.
- El repositorio tiene muy poca traccion (542 descargas, 1 like) y fue creado en noviembre de 2026; la madurez del ecosistema (runtime onepass) es limitada.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/samadpls/onepass-qwen3-0.6b-GGUF
- Modelo base ajustado: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b
- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-lora
- Version 1.7B en GGUF: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de codigo: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Dataset de evaluacion: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com
