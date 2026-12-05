# srv-sngh/jugnu-1.0

## Resumen

Jugnu 1.0 es un modelo de decisión de pequeno tamano (149 M de parametros, aproximadamente 288 MB) desarrollado por Sourav Singh en Sourav AI Labs. No es un modelo generativo: recibe un texto, una pregunta y un conjunto de opciones, y devuelve una de las opciones (o un si/no) junto con una puntuacion de confianza. Nunca escribe texto libre. Esta disenado para tareas de enrutamiento semantico, clasificacion zero-shot, seleccion de herramientas en agentes y deteccion de prompt injection o jailbreak.

El modelo parte del encoder Alibaba-NLP/gte-modernbert-base (Apache 2.0) como base de lectura, sobre el que el autor anade una capa de decision propia, un formato de entrada especifico y un entrenamiento adicional. La propuesta es la de un "System 1" para aplicaciones: una llamada rapida y barata que un sistema puede ejecutar muchas veces por segundo, en CPU, GPU o Apple Silicon, sin necesidad de un LLM generativo.

Su relevancia actual radica en el coste y la latencia: segun las mediciones del autor, es el mas rapido de 16 modelos de decision abiertos evaluados en un Mac mini (13 ms por respuesta, unas 10 veces mas rapido que el siguiente). Esta pensado para despliegues always-on en edge, routing de agentes y guardrails de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT) con capa de decision propia; base Alibaba-NLP/gte-modernbert-base |
| Parametros totales | 149 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la comparativa menciona int8 en otro modelo, no en Jugnu) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0.3 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

Jugnu es un modelo de clasificacion construido sobre el encoder gte-modernbert-base de Alibaba-NLP. El autor describe la base como "el cerebro lector prestado de codigo abierto" y afirma que todo lo que hace decidir al modelo (la capa de decision, el formato de entrada y el entrenamiento) es trabajo propio. La salida es una opcion entre las proporcionadas o un si/no, acompanada de una puntuacion de confianza calibrada, sin generacion de texto.

El entrenamiento se apoya en varios datasets publicos: PolyAI/banking77, AmazonScience/massive, fancyzhx/ag_news y microsoft/ms_marco, ademas de los usados en las evaluaciones (lmsys/toxic-chat, deepset/prompt-injections, stanfordnlp/sst2, ucirvine/sms_spam). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se presenta como calibrado y orientado a baja latencia en CPU, MPS y CUDA.

## Capacidades

- Clasificacion zero-shot: dado un texto y un conjunto de opciones, devuelve la opcion mas probable con confianza.
- Clasificacion de intenciones (intent classification) con muchas opciones en una sola llamada; el autor reporta 77 opciones en una unica llamada sobre Banking77.
- Enrutamiento semantico y routing de LLM o de agentes: decidir a que agente, herramienta o flujo enviar cada mensaje.
- Seleccion de herramientas (tool selection) en pipelines de agentes.
- Deteccion de prompt injection y de jailbreak.
- Guardrails y moderacion de contenido.
- Deteccion de spam.
- Analisis de sentimiento y clasificacion de noticias.
- Respuestas si/no con puntuacion de confianza.
- No genera texto libre; su funcion es exclusivamente de decision.
- Solo ingles.

## Casos de uso

- Enrutamiento de agentes en produccion: cada mensaje entrante se clasifica contra el catalogo de agentes o herramientas disponibles y se deriva al correcto. Su latencia de 13 ms y su huella de 2.1 GB de memoria permiten ejecutarlo en cada peticion sin cuello de botella.
- Guardrails de entrada en aplicaciones LLM: comprobar cada prompt de usuario contra categorias de prompt injection y jailbreak antes de enviarlo a un modelo generativo. El autor reporta 89.9 de accuracy en jailbreak y 76.3 en prompt injection, adecuado como primera barrera de bajo coste.
- Clasificacion de tickets de soporte: mapear cada ticket a una de las intenciones predefinidas del negocio (por ejemplo, las 77 de Banking77) en una sola llamada, sin entrenar un clasificador especifico.
- Moderacion y filtrado de contenido en comunidades o marketplaces: clasificar mensajes como spam, abusivo o legitimo con un modelo que cabe en CPU y puede ejecutarse en el propio servidor.
- Routing de intenciones en asistentes de voz o chatbots: decidir si el usuario quiere consultar saldo, cancelar una operacion o hablar con un humano, con coste minimo por llamada.
- Despliegue on-device en aplicaciones de escritorio o moviles: al ocupar aproximadamente 288 MB y funcionar en Apple Silicon, CUDA o CPU, permite clasificacion local sin enviar datos a la nube.
- Clasificacion de noticias y sentimiento en pipelines de monitorizacion: etiquetar articulos o mensajes en tiempo real con un encoder pequeno y rapido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de intenciones, 77 opciones en una llamada | Banking77 (muestra de test de 396 items) | Accuracy | 89.4 |
| Clasificacion de intenciones, 20 opciones | MASSIVE, ingles (muestra de test de 299 items) | Accuracy | 91.0 |
| Deteccion de jailbreak | toxic-chat 0124 (muestra de test de 365 items) | Accuracy | 89.9 |
| Deteccion de prompt injection | deepset prompt-injections (test) | Accuracy | 76.3 |
| Sentimiento | SST-2 (muestra de validacion de 379 items) | Accuracy | 92.9 |
| Deteccion de spam | SMS Spam Collection (muestra de 387 items) | Accuracy | 91.7 |

Comparativa de latencia publicada por el autor (1.500 preguntas en un Mac mini con Apple Silicon):

| Modelo | Parametros | Tiempo mediano por respuesta | Ejecutado en |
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

- Memoria: aproximadamente 2.1 GB de RAM en servicio segun el autor; descarga de unos 288 MB.
- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (149 M de parametros) cabe holgadamente en cualquier GPU consumer, incluidas RTX 3060 o superiores.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, CUDA y Apple Silicon (MPS). En Mac mini con Apple Silicon el autor mide 13 ms por respuesta.
- Cabe en GPU consumer: si, en cualquier GPU moderna; tambien en CPU y en dispositivos edge.
- Opciones de despliegue: el autor menciona Krill (su propio runtime para Mac, en GitHub) y el pipeline zero-shot-classification de Hugging Face. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 13 ms por respuesta en Apple GPU (MPS) segun la comparativa del autor; no se publican cifras de throughput en CPU ni en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia (mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jugnu 1.0 | 149 M | 13 ms (MPS) | Apache 2.0 | Hugging Face |
| Amber 0.4B v2 | 398 M | 133 ms (CPU) | No disponible | Hugging Face |
| tasksource Decider nano | 149 M | 277 ms (CPU) | No disponible | Hugging Face |
| decima-small | 122 M | 699 ms (CPU, int8) | No disponible | Hugging Face |
| Laya 0.5.4 | 421 M | 556 ms (MPS) | No disponible | Hugging Face |

Jugnu es el mas rapido de los comparados y uno de los mas pequenos (solo decima-small es menor, y tasksource Decider nano tiene el mismo tamano). No se dispone de datos de precision comparables para el resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- No es un modelo generativo: no puede redactar texto, razonar en varios pasos ni mantener conversaciones.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; ademas se calculan sobre muestras pequenas de test (entre 299 y 396 items en la mayoria de casos), lo que limita su significancia estadistica.
- La deteccion de prompt injection obtiene 76.3 de accuracy, un margen limitado para usarse como unica defensa en produccion.
- No se detalla la longitud de contexto soportada, lo que impide planificar su uso con entradas largas.
- Riesgo de alucinacion en el sentido de asignar una opcion incorrecta con alta confianza; conviene validar la calibracion en el dominio propio antes de desplegar.
- No se documentan sesgos conocidos ni la composicion exacta del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base (gte-modernbert-base) y de los datasets empleados.
- No se confirma soporte en runtimes de inferencia habituales (vLLM, llama.cpp, Ollama, TGI); el autor promueve su propio runtime Krill para Mac.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srv-sngh/jugnu-1.0
- Pagina del modelo y resultados: https://souravailabs.ai/lab/jugnu
- Video de lanzamiento: https://www.youtube.com/watch?v=RdK552dpkFo
- Runtime Krill (GitHub): https://github.com/srvsngh99/Krill
- Modelo base gte-modernbert-base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Sourav AI Labs: https://souravailabs.ai
