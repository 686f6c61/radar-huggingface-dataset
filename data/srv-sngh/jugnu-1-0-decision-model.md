# srv-sngh/jugnu-1.0-decision-model

## Resumen

Jugnu 1.0 es un modelo de decisión de 149 millones de parámetros desarrollado por Sourav Singh en Sourav AI Labs. No es un modelo generativo: recibe un texto, una pregunta y un conjunto de opciones, y devuelve una única opción (o un sí/no) acompañada de una puntuación de confianza. Está diseñado para tareas de clasificación y enrutamiento de baja latencia, como la selección de intenciones, el enrutamiento de mensajes hacia agentes o herramientas, y la detección de inyección de prompts y jailbreaks.

El modelo parte del encoder `gte-modernbert-base` de Alibaba-NLP (licencia Apache 2.0) y añade una capa de decisión propia, un formato de entrada específico y un entrenamiento supervisado sobre conjuntos de datos públicos de clasificación. Con aproximadamente 288 MB de pesos y 2,1 GB de memoria en servicio, está pensado para ejecutarse de forma continua en CPU, GPU CUDA o Apple Silicon (MPS). El autor lo presenta como el más rápido de 16 modelos de decisión abiertos evaluados en un Mac mini, con 13 ms por respuesta.

Su relevancia actual radica en el hueco que ocupa: los pipelines de agentes necesitan tomar decisiones rápidas y baratas (¿qué herramienta invoco?, ¿este mensaje es seguro?) sin recurrir a un LLM generativo grande. Jugnu cubre ese rol con un modelo pequeño, calibrado y de licencia permisiva, aunque limitado al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT) con capa de decisión propia sobre `gte-modernbert-base` |
| Parametros totales | 149 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona ejecución en CPU, CUDA y MPS; un modelo comparable se evaluó en int8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,3 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

Jugnu se construye sobre `Alibaba-NLP/gte-modernbert-base`, un encoder ModernBERT orientado a embeddings y recuperación. Sobre esa base, el autor añade una capa de decisión, un formato de entrada específico (texto + pregunta + lista de opciones) y un proceso de entrenamiento propio. El modelo no genera texto: produce una elección entre las opciones proporcionadas o una respuesta sí/no, junto con una probabilidad calibrada.

El entrenamiento se realizó sobre conjuntos de datos públicos de clasificación, entre ellos Banking77 (intenciones bancarias), MASSIVE (intenciones en inglés), AG News (categorías de noticias), MS MARCO (pares consulta-documento) y otros conjuntos orientados a detección de spam, sentimiento y seguridad (toxic-chat, deepset prompt-injections, SMS Spam). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que "todo lo que hace decidir es trabajo propio" y que el "cerebro lector" es open source.

## Capacidades

- Clasificación zero-shot: dado un texto y un conjunto de etiquetas candidatas, devuelve la más probable con una puntuación de confianza.
- Clasificación de intenciones (intent classification) con decenas de opciones en una sola llamada (evaluado con 77 opciones en Banking77 y 20 en MASSIVE).
- Enrutamiento semántico (semantic routing) y enrutamiento de LLM/agentes: selección de la herramienta o agente adecuado para un mensaje.
- Detección de inyección de prompts (prompt-injection detection).
- Detección de jailbreak.
- Guardrails y moderación de contenido.
- Detección de spam.
- Análisis de sentimiento (clasificación binaria/ternaria).
- Respuestas sí/no con confianza calibrada.
- No soporta generación de texto, tool calling generativo, razonamiento multi-paso ni capacidades multimodales.
- Solo inglés.

## Casos de uso

- Enrutamiento de mensajes en aplicaciones de agentes: cada mensaje entrante se clasifica contra el catálogo de agentes o herramientas disponibles y se deriva al más adecuado. La latencia de 13 ms permite hacerlo en cada turno sin degradar la experiencia.
- Selección de herramientas en pipelines de function calling: antes de invocar un LLM generativo, Jugnu decide qué herramienta corresponde, reduciendo el coste y la latencia del paso de decisión.
- Clasificación de tickets de soporte: asignación automática de categorías de intención (por ejemplo, las 77 de Banking77) en sistemas de atención al cliente, ejecutándose en CPU sin GPU dedicada.
- Guardrails de entrada en aplicaciones LLM: filtrado de prompts maliciosos, intentos de jailbreak e inyecciones antes de que lleguen al modelo principal, con una precisión declarada del 89,9 % en detección de jailbreak y del 76,3 % en prompt-injection.
- Moderación de contenido y antispam: clasificación de mensajes de usuario en foros, comentarios o SMS como spam o no spam (91,7 % declarado en SMS Spam Collection).
- Análisis de sentimiento en tiempo real: clasificación de reseñas o mensajes en paneles de monitorización, con 92,9 % declarado en SST-2.
- Ejecución en dispositivo (on-device / edge): aplicaciones de escritorio o móviles que necesitan clasificar localmente sin enviar datos a la nube, gracias a los 288 MB de pesos y su soporte para CPU y Apple Silicon.
- Enrutamiento en aplicaciones financieras o de trading: el propio autor lo usa para dirigir cada mensaje al agente correcto en su app de finanzas personales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificación de intenciones (77 opciones) | Banking77 (muestra de test de 396 ítems) | Accuracy | 89,4 % |
| Clasificación de intenciones (20 opciones) | MASSIVE en-US (muestra de test de 299 ítems) | Accuracy | 91,0 % |
| Detección de jailbreak | toxic-chat 0124 (muestra de test de 365 ítems) | Accuracy | 89,9 % |
| Detección de prompt-injection | deepset prompt-injections (test) | Accuracy | 76,3 % |
| Sentimiento | SST-2 (muestra de validación de 379 ítems) | Accuracy | 92,9 % |
| Detección de spam | SMS Spam Collection (muestra de 387 ítems) | Accuracy | 91,7 % |

Comparativa de latencia declarada por el autor (1.500 preguntas, un Mac mini con Apple Silicon):

| Modelo | Parametros | Tiempo mediano por respuesta | Ejecucion |
|---|---|---|---|
| Jugnu 1.0 | 149 M | 13 ms | Apple GPU (MPS) |
| Amber 0.4B v2 | 398 M | 133 ms | CPU |
| tasksource Decider nano | 149 M | 277 ms | CPU |
| GLiDE-0.4B | 395 M | 484 ms | MPS |
| Laya 0.5.4 | 421 M | 556 ms | MPS |
| d3-edge | 595 M | 586 ms | MPS |
| decima-small | 122 M | 699 ms | CPU, un hilo, int8 |
| GLiNER2.5-Decide | 486 M | 914 ms | MPS |
| Espresso-380m | 383 M | 1.576 ms | CPU |
| GLiClass v4.1 edge | 440 M | 2.784 ms | CPU |
| DM-JEPA | 308 M | 3.160 ms | CPU |
| Vela 3.1 pico | 153 M | 3.465 ms | CPU |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB de memoria en servicio según el autor; los pesos ocupan unos 288 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor reporta ejecución en Apple Silicon vía MPS. No se especifican modelos concretos (A100, H100, RTX 4090), pero por tamaño cabe holgadamente en cualquier GPU consumer.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-3 GB de memoria libre; también en CPU.
- Opciones de despliegue: el autor proporciona Krill para ejecutarlo en Mac; no se confirman en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 13 ms por respuesta en un Mac mini con MPS según el autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia declarada | Licencia | Notas |
|---|---|---|---|---|
| Jugnu 1.0 | 149 M | 13 ms (MPS) | Apache 2.0 | Modelo de decisión, inglés, capa propia sobre gte-modernbert |
| Amber 0.4B v2 | 398 M | 133 ms (CPU) | No disponible | Modelo de decisión comparable |
| tasksource Decider nano | 149 M | 277 ms (CPU) | No disponible | Mismo tamaño que Jugnu |
| decima-small | 122 M | 699 ms (CPU, int8) | No disponible | El más pequeño de la comparativa |
| Laya 0.5.4 | 421 M | 556 ms (MPS) | No disponible | Modelo de decisión descargable citado por el autor |

No se dispone de datos de benchmarks de precisión de los modelos competidores en la información proporcionada, por lo que la comparación se limita a tamaño, latencia y licencia.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no puede redactar texto, razonar en varios pasos ni mantener conversaciones.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La detección de prompt-injection muestra una precisión del 76,3 %, notablemente inferior al resto de tareas; no es adecuada como única barrera de seguridad.
- Las muestras de evaluación son pequeñas (entre 299 y 396 ítems en la mayoría de casos), lo que limita la significación estadística de las cifras.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar una etiqueta incorrecta con alta confianza si la entrada se sale de la distribución de entrenamiento.
- No se detalla la longitud máxima de contexto soportada, lo que impide garantizar el comportamiento con entradas largas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias de los datasets de entrenamiento citados.
- No se documentan sesgos conocidos ni procesos de evaluación de sesgos.
- El ecosistema de despliegue es limitado: la herramienta principal citada es Krill (macOS); no se confirman integraciones con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srv-sngh/jugnu-1.0-decision-model
- Página del proyecto y resultados: https://souravailabs.ai/lab/jugnu
- Vídeo de lanzamiento: https://www.youtube.com/watch?v=RdK552dpkFo
- Repositorio Krill (ejecución en Mac): https://github.com/srvsngh99/Krill
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
