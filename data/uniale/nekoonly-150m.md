# uniale/NekoOnly-150M

## Resumen

NekoOnly-150M es un adaptador LoRA publicado por el usuario uniale sobre el modelo base llm-jp/llm-jp-3-150m-instruct3 (LLM-jp). Su proposito es convertir un modelo de lenguaje japones de 150 millones de parametros en un generador de chistes cortos sobre gatos: responde a practicamente cualquier pregunta con una broma felina en japones, sin que el usuario tenga que indicarlo en el prompt.

El adaptador anade 2.260.992 parametros entrenables (rango 16, alfa 32) sobre los pesos congelados del modelo base, y se distribuye como un diferencial de unos 9 MB en formato safetensors compatible con la libreria PEFT. El modelo completo operativo ocupa aproximadamente 320 MB (pesos base mas adaptador y tokenizador) y funciona en CPU, lo que lo convierte en una pieza de demostracion ligera mas que en un asistente de proposito general.

Su relevancia es acotada pero ilustrativa: muestra como un ajuste fino muy pequeno y barato (entrenado en CPU con 540 pares de ejemplo) puede imponer un comportamiento de estilo muy marcado sobre un modelo diminuto, y documenta con honestidad sus limites, incluida la tendencia a reproducir casi literalmente las 36 bromas vistas en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de llm-jp-3-150m-instruct3) con adaptador LoRA |
| Parametros totales | No disponible para el modelo base; adaptador LoRA: 2.260.992 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 (adaptador, codigo y documentacion; modelo base tambien Apache 2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base no se incluye en el repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre llm-jp-3-150m-instruct3, un transformer decoder-only de 150 millones de parametros orientado a instrucciones en japones. El ajuste fino emplea LoRA con rango 16 y alfa 32, congelando los pesos originales y actualizando unicamente 2.260.992 parametros en CPU. La configuracion de entrenamiento documentada es: tasa de aprendizaje 0,0006, tamano de lote 12 y hasta 4 epocas, seleccionando la epoca 3 por coincidir con las respuestas esperadas en 23 de 24 preguntas de validacion.

El conjunto de entrenamiento consta de 540 pares: 36 chistes distintos, cada uno con 12 formulaciones de pregunta (432 pares de un turno) mas 108 conversaciones de dos turnos construidas con el mismo material. Solo se supervisa la respuesta final de cada par y el token de fin. Las preguntas de entrenamiento, validacion y prueba se separaron, aunque los temas (los 36 chistes) se solapan entre particiones. No se documenta RLHF, DPO ni datos adicionales mas alla de este conjunto sintetico.

## Capacidades

- Generacion de texto en japones con un estilo fijo: respuestas humoristicas centradas en gatos ante practicamente cualquier pregunta.
- Funciona sin instruccion explicita en el prompt: el comportamiento de "chiste de gato" esta incorporado en el adaptador.
- Soporte de conversaciones de dos turnos en el entrenamiento (aunque la inferencia documentada es de un solo turno, sin historial).
- Longitud de pregunta limitada a 1-200 caracteres por turno.
- Generacion con decodificacion greedy y limite de 48 tokens en los experimentos reportados.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- Multilingue: solo japones.

## Casos de uso

- Demostracion educativa de ajuste fino con LoRA: sirve para ilustrar en un curso o taller como un adaptador de ~2,26 M de parametros y ~9 MB modifica el comportamiento de un modelo base de 150 M entrenado en CPU, con un coste computacional minimo.
- Prueba de concepto de personalizacion de estilo: permite evaluar cuanto puede un LoRA imponer un tono o tema concreto (aqui, humor felino) sobre un modelo instruct pequeno, midiendo la tasa de respuestas "en personaje" (80/80 en la evaluacion del autor).
- Generador de respuestas ligeras para bots de ocio: puede integrarse en un chatbot de entretenimiento o en una demo web (el autor publica un Space) donde se espera humor absurdo y no informacion fiable.
- Banco de pruebas de sobreajuste y memorizacion: el propio autor reporta que 79 de 80 respuestas coinciden con una de las 36 bromas de entrenamiento, lo que lo convierte en un caso practico para estudiar memorizacion en ajustes finos pequenos.
- Ejecucion en entornos sin GPU: al caber en ~320 MB y ejecutarse en CPU (Windows, Python 3.11), es adecuado para pruebas locales en portatiles o entornos restringidos donde no hay acelerador.
- Evaluacion de robustez fuera de dominio: util para medir como un modelo diminuto falla al mantener el tema solicitado (el autor documenta respuestas de gatos ante consultas tecnicas, por ejemplo sobre redes).

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 80 preguntas no usadas en entrenamiento (60 de un turno y 10 conversaciones de dos turnos), con decodificacion greedy y limite de 48 tokens:

| Condicion | Respuestas que contienen el caracter "gato" | Respuestas distintas |
|---|---:|---:|
| Modelo base | 6 / 80 | 77 |
| Modelo base con instruccion explicita de chiste de gato | 7 / 80 | 40 |
| LoRA aplicado sin instruccion | 80 / 80 | 34 |

Ademas, de las 80 respuestas con LoRA, 79 coincidieron exactamente (ignorando espacios) con una de las 36 bromas de entrenamiento; la unica variacion fue un cambio de sustantivo y puntuacion en la respuesta a una pregunta sobre la fecha de pago. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU el modelo completo (base + adaptador) ocupa aproximadamente 320 MB en pesos, por lo que cabe en cualquier GPU consumer con 1 GB o mas de VRAM.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente. El autor verifico ejecucion en CPU.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: PEFT con Transformers (metodo documentado por el autor, con `infer.py` y `requirements.txt`); no se documentan vLLM, llama.cpp, Ollama ni TGI (el adaptador LoRA requeriria fusionarse con el modelo base para algunos de estos backends).
- Latencia y throughput estimados: no disponibles. El autor indica que la primera ejecucion descarga unos 175 MB desde Hugging Face y que el entorno verificado es Windows con Python 3.11 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NekoOnly-150M (LoRA sobre llm-jp-3-150m-instruct3) | Base 150 M + adaptador 2,26 M | No disponible | Chistes de gatos en japones | Apache 2.0 | Hugging Face (adaptador) y Space |
| llm-jp-3-150m-instruct3 | 150 M | No disponible | Instrucciones generales en japones | Apache 2.0 | Hugging Face |
| Otros LoRA de estilo sobre modelos japoneses pequenos | No disponible | No disponible | Personalizacion de tono | Variable | No disponible |

La comparativa mas directa es con el propio modelo base: NekoOnly-150M no mejora capacidades generales, sino que sustituye el comportamiento instruct por un generador de bromas felinas (80/80 respuestas con "gato" frente a 6/80 del base). No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Memorizacion severa: 79 de 80 respuestas de prueba coinciden con una de las 36 bromas de entrenamiento; la diversidad real es muy baja (34 respuestas distintas en 80 pruebas).
- No es un asistente util: el autor advierte explicitamente que no sirve para consultas sobre cuidado de gatos ni para decisiones laborales.
- Sin historial conversacional en la inferencia documentada: cada pregunta se procesa de forma aislada, con un limite de 1-200 caracteres.
- Tema no garantizado: aunque la tasa de respuestas con "gato" fue 80/80 en la evaluacion, el autor senala que en algunos casos el chiste no encaja con la pregunta (por ejemplo, responder sobre contar almohadillas de gato a una consulta de red).
- Solo japones: no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion: al ser un modelo de 150 M con comportamiento humoristico forzado, no debe usarse para informacion factual.
- Sesgos: no se documentan sesgos especificos, pero el corpus de entrenamiento es sintetico y muy reducido (36 chistes), lo que limita la cobertura tematica.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base debe obtenerse por separado de LLM-jp y respetar su propia licencia (tambien Apache 2.0).
- Caveat de produccion: el comportamiento esta disenado para ser absurdo; no apto para atencion al cliente ni tareas informativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uniale/NekoOnly-150M
- Demo (Space): https://huggingface.co/spaces/uniale/NekoOnly-150M
- Modelo base: https://huggingface.co/llm-jp/llm-jp-3-150m-instruct3
- Revision concreta del modelo base citada por el autor: https://huggingface.co/llm-jp/llm-jp-3-150m-instruct3/tree/5be263e1a3613cd5c163f41ad828c8de6a2aa6ec
- Licencia del adaptador: https://huggingface.co/uniale/NekoOnly-150M/blob/main/LICENSE
