# pcteja/PocketRoute-135M

## Resumen

PocketRoute-135M es un adaptador LoRA publicado por el usuario pcteja sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. Su propósito es acotado y explícito: clasificar peticiones cortas en inglés relacionadas con un organizador personal en una de seis etiquetas de calendario, recordatorio o lista de tareas, o diferirlas como `other`. No genera texto libre ni llamadas a herramientas: puntúa siete tokens fijos y devuelve una etiqueta propuesta.

El modelo aborda un problema concreto de los asistentes locales: distinguir una petición explícita de una cita, una negación o una intención no soportada. La model card lo presenta como un prototipo de investigación con salida de solo sugerencia, que nunca debe autorizar cambios reales en calendarios, mensajes o recordatorios. El autor incluye además una ruta rápida no basada en LLM (TF-IDF con regresión logística) que, según sus propias mediciones, supera al adaptador en el benchmark presentado.

Con 135 millones de parámetros heredados del modelo base, el adaptador está pensado para inferencia local en CPU. La relevancia actual reside en su enfoque de clasificación selectiva con detección de fuera de alcance, un patrón útil para asistentes que deben saber cuándo no actuar, aunque los resultados publicados no respaldan su uso en producción sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (SmolLM2-135M-Instruct) |
| Parametros totales | 135M (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el CLI rechaza entradas de mas de 360 caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos del modelo base en formato propio de HuggingFaceTB |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros. La innovación principal no está en la arquitectura sino en la interfaz de salida: en lugar de generar una llamada a herramienta o texto libre, el modelo puntúa siete tokens fijos correspondientes a las etiquetas `calendar`, `calendar_update`, `reminder`, `reminder_update`, `todo_list`, `todo_list_update` y `other`. La decisión final aplica un umbral de revisión seleccionado sobre el conjunto de validación (0.500 para el adaptador).

Los datos de entrenamiento no se detallan en la información disponible: no se especifica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La evaluación publicada emplea un subconjunto de CLINC150 y un conjunto de desafío elaborado por el autor. El modelo base SmolLM2-135M-Instruct sí pasó por un proceso de instrucción, pero los detalles de ese entrenamiento corresponden a su propia model card, no a este adaptador.

## Capacidades

- Clasificación de intención en seis etiquetas de organizador personal más la etiqueta de descarte `other`.
- Clasificación selectiva: puede diferir peticiones no soportadas, ambiguas o por debajo del umbral.
- Detección de fuera de alcance en frases con solapamiento léxico (negaciones, citas, peticiones mixtas).
- Inferencia local en CPU sin llamadas de red durante la ejecución.
- Salida de solo sugerencia: no ejecuta herramientas ni accede a datos personales.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni estado multi-turno.
- No extrae horas ni nombres de eventos.
- No distingue subtipos concretos de escritura.
- No cubre temporizadores ni alarmas despertador (fuera de alcance declarado).
- Idiomas: únicamente inglés.

## Casos de uso

- Enrutamiento previo en asistentes de calendario: el adaptador recibe una frase corta del usuario y propone una etiqueta de lectura o actualización, que un componente posterior revisa antes de actuar. Es adecuado por su salida acotada y su capacidad de diferir casos dudosos.
- Filtro de seguridad en asistentes de voz locales: ante frases como negaciones o citas, el modelo puede marcar `other` y evitar que el sistema ejecute una acción no solicitada, siempre con revisión humana.
- Prototipado de clasificadores de intención en CPU: sirve como referencia reproducible para comparar con baselines ligeros como TF-IDF en entornos sin GPU.
- Investigación sobre clasificación selectiva: el umbral de revisión y la métrica de falsos aceptados permiten estudiar el equilibrio entre cobertura y riesgo en modelos pequeños.
- Evaluación de detección de fuera de alcance: útil para medir cuántas peticiones no soportadas se aceptan erróneamente en un pipeline de organizador personal.
- Docencia y experimentación con PEFT: al ser un adaptador LoRA sobre un modelo de 135M, es manejable para demostrar ajuste fino eficiente y evaluación con umbrales.
- Comparación de baselines: la model card incluye una ruta TF-IDF que permite contrastar el coste y la precisión de un LLM pequeño frente a un clasificador clásico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos retenidos, con umbrales seleccionados en validación. Un acierto soportado exige la etiqueta exacta; un falso aceptado es cualquier etiqueta soportada devuelta para una petición fuera de alcance (menor es mejor).

| Metodo | CLINC: aciertos soportados | CLINC: falsos aceptados | Desafio propio: aciertos soportados | Desafio propio: falsos aceptados |
|---|---:|---:|---:|---:|
| SmolLM2 sin ajustar | 0/180 (0.0%) | 0/400 (0.0%) | 0/30 (0.0%) | 0/24 (0.0%) |
| TF-IDF + regresion logistica | 151/180 (83.9%) | 1/400 (0.2%) | 14/30 (46.7%) | 9/24 (37.5%) |
| PocketRoute LoRA | 122/180 (67.8%) | 12/400 (3.0%) | 14/30 (46.7%) | 15/24 (62.5%) |

En CLINC, el adaptador no superó a TF-IDF en enrutamiento exacto. En el conjunto de desafío, ambos métodos fueron poco fiables para actuar sin revisión. El umbral del adaptador fue 0.500 y el de TF-IDF 0.450.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 135M en precisión completa ocupa del orden de 0.5 GB de pesos, y menos con cuantización, aunque no se publican cifras oficiales de cuantización.
- GPU recomendadas: no requiere GPU; el autor lo orienta a CPU. Cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo con holgura.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria libre, y también en CPU.
- Opciones de despliegue: la librería declarada es PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El autor menciona un CLI propio que rechaza entradas vacías o de más de 360 caracteres.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketRoute-135M | 135M (base) + LoRA | No disponible | Clasificacion de intencion con descarte | Apache 2.0 | Hugging Face (adaptador PEFT) |
| TF-IDF + regresion logistica (baseline del autor) | No aplica | No aplica | Clasificacion de intencion | No disponible | Incluido como referencia en la model card |
| SmolLM2-135M-Instruct sin ajustar | 135M | No disponible en esta ficha | Generacion de texto e instrucciones | Apache 2.0 | Hugging Face |

La comparativa se limita a los elementos presentes en la información disponible; no se dispone de datos de otros clasificadores de intención comparables.

## Limitaciones y advertencias

- Prototipo de investigación: la salida es una etiqueta propuesta para revisión y nunca debe autorizar cambios en calendarios, mensajes o recordatorios.
- El baseline TF-IDF superó al adaptador en precisión de enrutamiento exacto sobre CLINC (83.9% frente a 67.8%) y en tasa de falsos aceptados (0.2% frente a 3.0%).
- En el conjunto de desafío propio, ambos métodos mostraron alta tasa de falsos aceptados (62.5% para el adaptador), lo que desaconseja su uso sin revisión.
- Riesgo de alucinación de etiqueta: el modelo puede aceptar peticiones no soportadas, especialmente con solapamiento léxico o negaciones.
- Limitación de idioma: solo inglés.
- Limitación de alcance: no extrae horas ni nombres, no maneja estado multi-turno y no distingue subtipos de escritura.
- El formateo de la entrada corta como dato citado no constituye una defensa contra inyección de prompts.
- Licencia Apache 2.0 permite uso comercial, pero el autor no respalda su uso en producción sin revisión y recomienda la ruta rápida no-LLM por velocidad y precisión.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pcteja/PocketRoute-135M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Paper de CLINC150: https://aclanthology.org/D19-1131/
- Benchmark comunitario en CPU (Reddit): https://www.reddit.com/r/LocalLLaMA/comments/1qyg10z/i_tested_11_small_llms_on_toolcalling_judgment_on/
- Proyecto Home Assistant Default Agent: https://github.com/OHF-Voice/default-agent
- Discusión sobre errores en Python para principiantes: https://www.reddit.com/r/learnpython/comments/1qf4avn/how_do_you_get_better_at_reading_python_error/
- Guía de excepciones de Python: https://docs.python.org/3/tutorial/errors.html
- Extractor de acciones de reuniones: https://github.com/gaurvinayak/meeting-action-extractor
- Benchmark QMSum: https://aclanthology.org/2021.naacl-main.472/
- Microsoft Presidio: https://microsoft.github.io/presidio/analyzer/
