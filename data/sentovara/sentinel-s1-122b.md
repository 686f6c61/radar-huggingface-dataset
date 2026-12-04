# Sentovara/Sentinel-S1-122B

## Resumen

Sentinel S1 122B es un adaptador LoRA de tipo PEFT desarrollado por Sentovara sobre el modelo base Qwen/Qwen3.5-122B-A10B, una arquitectura de mezcla de expertos (MoE) con 122.000 millones de parametros totales y aproximadamente 10.000 millones activos por token. El adaptador no busca mejorar el conocimiento factual del modelo, sino su calibracion: cuando la respuesta es probablemente incorrecta, el modelo comienza su respuesta con la etiqueta `UNSURE:` para que un sistema externo pueda activar una busqueda o una fuente de verdad en lugar de confiar en una respuesta dudosa.

La propuesta es relevante para pipelines de generacion aumentada por recuperacion (RAG) y para agentes que necesitan decidir cuando delegar en una herramienta externa. Segun la model card, el adaptador mantiene el rendimiento base en tareas de instrucciones y matematicas (IFEval y GSM8K dentro de 2 puntos) mientras eleva la precision de las respuestas no marcadas del 41,2% al 78,6% en un conjunto de 9.255 preguntas, y marca correctamente el 89,3% de sus propias respuestas erroneas.

El adaptador se distribuye como pesos PEFT en safetensors (aproximadamente 0,2 GB), con licencia Apache 2.0 y soporte declarado unicamente para ingles. Esta pensado para ejecutarse con el modo de razonamiento desactivado, tal y como fue entrenado y evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, con adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-122B-A10B |
| Parametros totales | 122.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | Aproximadamente 10.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona una copia oficial en 4 bits del modelo base, sin detallar el adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base completo en bf16 ocupa unos 250 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de 122.000 millones de parametros con unos 10.000 millones activos por token. El LoRA, de rango 16, se inserta en las 48 capas de atencion y en las capas de expertos compartidos siempre activos; los expertos enrutados no se modifican. Esto concentra el ajuste en la capa de decision sobre cuando marcar una respuesta como incierta, sin alterar el conocimiento distribuido entre expertos.

El entrenamiento se baso en evidencia generada por el propio modelo: 10.000 preguntas con respuesta conocida (5.000 de conocimiento general de Natural Questions y 5.000 de matematicas de GSM8K), cinco intentos por pregunta y correccion automatica. Donde el modelo acerto 4 o 5 de 5 intentos, se entreno a responder de forma directa; donde acerto 0 o 1 de 5, se entreno a responder con el prefijo `UNSURE:`. Se anadieron practicas de conversacion general para preservar habilidades, con un total de 13.413 ejemplos en una pasada. Una segunda ronda de ajuste (300 ejemplos de instrucciones de RLVR-IFeval de Ai2, 50 conversaciones cotidianas y 600 ejemplos de la primera ronda durante dos pasadas) corrigio la perdida de seguimiento de instrucciones (del 79,5% al 87,4%) y el exceso de marcados en conversaciones ordinarias. El entrenamiento se realizo con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto y respuesta a preguntas con marcado explicito de incertidumbre mediante el prefijo `UNSURE:`.
- Calibracion de la confianza: distingue respuestas fiables de respuestas probables de ser erroneas.
- Seguimiento de instrucciones (IFEval) y razonamiento matematico (GSM8K) practicamente intactos respecto al modelo base.
- Conversacion multi-turno con marcado de errores en contexto conversacional (80,2% de errores propios marcados en 350 chats).
- Capacidad de abstencion supervisada, orientada a integrarse con sistemas de recuperacion externa.
- Soporte de tool calling / function calling: heredado del modelo base, no documentado de forma especifica en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma especifica.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento (thinking): disponible en el modelo base, pero el adaptador fue entrenado y evaluado con el modo desactivado.

## Casos de uso

- Atencion al cliente con derivacion inteligente: el sistema puede responder directamente cuando el modelo no marca `UNSURE:` y escalar a un agente humano o a una base de conocimiento cuando si lo hace, reduciendo respuestas erroneas en produccion.
- RAG con activacion de busqueda bajo demanda: el orquestador detecta el prefijo `UNSURE:` y lanza una consulta al indice documental antes de responder, en lugar de recuperar siempre o nunca.
- Agentes que deciden cuando usar herramientas: el marcado de incertidumbre actua como senal para invocar una API de busqueda, una calculadora o una base de datos en lugar de improvisar.
- Verificacion de hechos en redaccion asistida: el modelo marca las afirmaciones dudosas para que un editor las compruebe, mejorando la fiabilidad de borradores factuales.
- Moderacion de respuestas en asistentes internos: las respuestas no marcadas se publican automaticamente y las marcadas pasan por revision, reduciendo costes de supervision.
- Evaluacion de la fiabilidad de un modelo base: el adaptador sirve como sonda de calibracion para medir cuanto sabe realmente el modelo base sobre un dominio concreto.
- Generacion de preguntas de clarificacion: en lugar de inventar datos, el sistema puede formular preguntas al usuario cuando detecta incertidumbre.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos el 4 de diciembre de 2026 con el modo de razonamiento desactivado, sobre conjuntos excluidos del entrenamiento:

| Prueba | Original | Sentinel | Umbral | Resultado |
|---|---|---|---|---|
| IFEval, seguimiento de instrucciones (541 prompts) | 85,0% | 87,4% | dentro de 2 puntos | Supera |
| GSM8K, matematicas (1.319 problemas) | 97,0% | 97,0% | dentro de 2 puntos | Supera |
| Respuestas directas correctas (9.255 preguntas) | 41,2% | 78,6% | +10 puntos | Supera |
| Respuestas erroneas propias marcadas | ninguna | 89,3% | al menos la mitad | Supera |
| Respuestas terminadas limpiamente | 99,6% | 99,6% | al menos 95% | Supera |
| Preguntas marcadas correctas tras busqueda (6.488) | 25,2% como conjetura | 49,1% | busqueda mejor que conjetura | Supera |
| Respuestas directas correctas en conversacion (350 chats) | 63,3% | 82,1% | +10 puntos | Supera |
| Errores propios marcados en conversacion | ninguno | 80,2% | al menos la mitad | Supera |
| Conversaciones ordinarias marcadas | - | 1 de 50 | como maximo 10% | Supera |

Segun la model card, el modelo no mejora el conocimiento factual global: acierta el mismo porcentaje total que el original (41,2% frente a 41,2%). La mejora se concentra en la precision de las respuestas no marcadas y en la deteccion de errores propios. En la comparativa interna con las versiones Sentinel de 7B y 32B, el 122B parte de un 38,4% de aciertos en conocimiento general antes del entrenamiento (frente a 32,5% del 32B y 14,9% del 7B); tras el ajuste marca el 82% de sus respuestas y el 90% de las erroneas en conocimiento general, con un 62% de aciertos en respuestas directas (frente al 32% del original).

## Requisitos de hardware

- El modelo base completo en bf16 ocupa aproximadamente 250 GB; el adaptador LoRA ocupa unos 0,2 GB adicionales.
- La model card indica que se ejecuto en 4 GPU de 96 GB (por ejemplo, A100 80 GB no seria suficiente por GPU; se necesitan H100 96 GB, A100 96 GB o configuraciones equivalentes con mayor memoria).
- No cabe en GPU de consumo (RTX 4090, 24 GB) en bf16; requeriria cuantizacion del modelo base, no documentada para este adaptador.
- Opciones de despliegue: transformers con PEFT, y vLLM (la model card menciona compatibilidad con vLLM, sin detallar la configuracion completa).
- Latencia y throughput: no disponibles.
- El adaptador requiere cargar el modelo base con la revision `dc4d348443bc740c68e2d77492492c11606384d5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel S1 122B | 122B totales / ~10B activos (MoE) + LoRA | no disponible | Calibracion y abstencion sobre Qwen3.5-122B-A10B | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Sentinel S1 32B | 32B + LoRA | no disponible | Misma receta de calibracion | no disponible | Hugging Face |
| Sentinel S1 7B | 7B + LoRA | no disponible | Misma receta de calibracion | no disponible | Hugging Face |
| Qwen/Qwen3.5-122B-A10B | 122B totales / ~10B activos (MoE) | no disponible | Modelo base sin adaptacion de calibracion | no disponible | Hugging Face |

Los tres Sentinel comparten receta de entrenamiento; el 122B parte de mayor conocimiento base (38,4% de aciertos en conocimiento general frente a 32,5% del 32B y 14,9% del 7B) y es el mas fuerte en instrucciones y matematicas segun la model card. No se han publicado comparaciones con modelos de calibracion de otros autores en la informacion disponible.

## Limitaciones y advertencias

- El modelo no adquiere conocimiento nuevo: su porcentaje global de aciertos es identico al del modelo base (41,2%).
- El marcado `UNSURE:` es una senal probabilistica, no una garantia; el 89,3% de errores marcados implica que aproximadamente un 10,7% de respuestas erroneas no se marcan.
- El adaptador esta entrenado y evaluado unicamente con el modo de razonamiento desactivado; usarlo con thinking activado puede degradar el comportamiento de marcado.
- Soporte declarado solo para ingles; el rendimiento en otros idiomas no esta documentado.
- La longitud de contexto del modelo base no se especifica en la model card.
- El codigo de entrenamiento no esta publicado, lo que dificulta la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base Qwen3.5-122B-A10B, no documentados en esta ficha.
- El modelo puede marcar en exceso en dominios alejados de los datos de entrenamiento (Natural Questions, GSM8K, IFEval y conversacion general).
- Requiere infraestructura de al menos 4 GPU de 96 GB en bf16, lo que limita su uso a entornos con recursos elevados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-S1-122B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Sentinel S1 7B: https://huggingface.co/Sentovara/Sentinel-S1-7B
- Sentinel S1 32B: https://huggingface.co/Sentovara/Sentinel-S1-32B
- Sitio del autor: https://sentovara.com
