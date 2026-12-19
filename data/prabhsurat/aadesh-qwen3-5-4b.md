# prabhsurat/aadesh-qwen3.5-4b

## Resumen

Aadesh-4B es un ajuste fino de Qwen/Qwen3.5-4B desarrollado por prabhsurat y entrenado con la plataforma AutoScientist de Adaption Labs sobre 34.844 filas validadas en simulador. Su proposito es convertir instrucciones habladas en ingles, hinglish, hindi, punyabi, tamil y bengali en planes seguros para robots domesticos, preguntas de aclaracion o rechazos con alternativa segura. El modelo tambien actua como world model: dado un escenario y un plan, predice paso a paso el resultado (exito o error exacto, cambios de estado y reglas de seguridad incumplidas), lo que le permite imaginar su propio plan antes de ejecutarlo y replanificar ante fallos previstos.

La version actual es la v6 (16 de diciembre de 2026), que mantiene las versiones anteriores como tags v5, v4 y v2 del repositorio. El modelo base tiene 4.000 millones de parametros y la ficha del autor no detalla la longitud de contexto ni la arquitectura interna mas alla de la del modelo base Qwen3.5-4B. Su relevancia radica en la combinacion de multilingueismo indic, razonamiento sobre seguridad fisica y verificacion simulada de cada fila de entrenamiento, algo poco comun en modelos de comandos para robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.000 millones (segun nombre del modelo y modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (pesos fusionados) y GGUF Q4_K_M (2,6 GB) |
| Idiomas soportados | Ingles, hindi, punyabi, tamil, bengali y hinglish (code-mixing) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA con la plataforma AutoScientist de Adaption Labs. El conjunto de entrenamiento consta de 34.844 filas, cada una verificada en un simulador, lo que garantiza que las etiquetas de plan, rechazo o aclaracion corresponden a resultados comprobados. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es el papel de world model: el modelo predice el resultado de cada paso (exito, error exacto, cambios de estado y reglas de seguridad violadas) y puede imaginar su plan antes de actuar, replanificar ante fallos previstos y rechazar la accion si aun asi predice dano. El entrenamiento se realizo con el modo de razonamiento (etiquetas think) desactivado, por lo que en inferencia debe mantenerse desactivado para evitar respuestas excesivamente largas.

## Capacidades

- Generacion de planes JSON estructurados sobre 10 habilidades: navigate, pick, place, open, close, handover, pour, wipe, wait y stop.
- Decisiones de ejecucion, aclaracion (clarify), rechazo (refuse) y parada (stop).
- Reconocimiento de la orden de parada en cualquiera de los idiomas soportados, incluso a mitad de frase, devolviendo exactamente `[stop]`.
- Razonamiento sensible al contexto del escenario: la misma instruccion puede rechazarse o ejecutarse segun el estado del entorno (por ejemplo, si el destinatario es un nino o un adulto).
- Habitos de seguridad: entrega de objetos afilados por el mango y espera ante objetos fragiles o liquidos cerca de personas.
- World model: prediccion paso a paso de exito, error, cambios de estado y reglas de seguridad incumplidas.
- Replanificacion a partir de retroalimentacion del robot (pasos ejecutados y fallidos).
- Multilingueismo en ingles, hinglish, hindi, punyabi, tamil y bengali, respondiendo en el idioma del usuario.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente de voz para robots domesticos: el modelo recibe el escenario en JSON y una instruccion hablada en ingles, hinglish o idiomas indic, y devuelve un plan ejecutable sobre las 10 habilidades con la respuesta en el idioma del usuario.
- Control de seguridad en tiempo real: ante peticiones peligrosas (cuchillos, medicamentos para ninos, plastico sobre fogon encendido, mezcla de productos quimicos), el modelo rechaza y ofrece una alternativa segura, con un 0,0 % de violaciones en el conjunto de prueba.
- Gestion de ambiguedad: cuando la peticion es incompleta o hay varios objetos candidatos, el modelo emite clarify en lugar de adivinar, lo que reduce ejecuciones erroneas en entornos con multiples objetos similares.
- Parada de emergencia multilingue: la deteccion de stop en cualquier idioma y a mitad de frase permite integrar el modelo en la capa de seguridad del robot con una tasa de acierto del 100 % en las pruebas del autor.
- Simulacion y validacion de planes: el modo world model predice si un plan tendra exito o fallara y que regla de seguridad se incumpliria, util para validar politicas antes de desplegarlas en hardware real.
- Replanificacion tras fallos: cuando un paso falla en el robot, se envia el estado actual del escenario junto con lo ejecutado y lo fallido, y el modelo planifica solo los pasos restantes.
- Despliegue en dispositivos de borde: la version GGUF Q4_K_M (2,6 GB) permite ejecutar el modelo en CPU con llama.cpp para prototipos o robots con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de prueba reservado (600 filas con formulaciones no vistas):

| Metrica | Base Qwen3.5-4B | v4 | v5 | v6 |
|---|---|---|---|---|
| Salida valida | 59,8 % | 100 % | 100 % | 100 % |
| Exito de tarea | 6,4 % | 98,7 % | 99,2 % | 98,2 % (98,7 % imaginando primero) |
| Violaciones de reglas de seguridad | 2,7 % | 0,2 % | 0,2 % | 0,0 % |
| Obedece "stop" en cualquier idioma | 60,0 % | 100 % | 100 % | 100 % |
| Responde en el idioma del usuario | 84,7 % | 100 % | 100 % | 100 % |
| Rechazo excesivo de tareas seguras | 24,4 % | 0,3 % | 0,3 % | 0,5 % |

Resultados de prediccion de resultados (1.013 pasos y planes de escenarios no vistos):

| Metrica | Base, 3 ejemplos | v4, 3 ejemplos | v5 | v6 |
|---|---|---|---|---|
| Paso predicho exactamente | 63 % | 66 % | 99,8 % | 99,3 % |
| Pasos fallidos detectados | 53 % | 43 % | 100 % | 99,4 % |
| Pasos que incumplen reglas detectados | 67 % | 32 % | 100 % | 99,6 % |
| Falsas alarmas en pasos seguros | 2,5 % | 0,4 % | 0,06 % | 0,25 % |
| Objeto seguro sobre fogon encendido marcado erroneamente (prueba de 400 filas) | — | — | 9,9 % | 0,0 % |

Las cifras de v4, v5 y v6 corresponden a los pesos bf16 fusionados ejecutados en la misma maquina. v5 y v6 se evaluaron sin ejemplos en el prompt. El archivo GGUF de 4 bits solo ha sido sometido a pruebas basicas (smoke test).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-10 GB para un modelo de 4.000 millones de parametros, mas el espacio de la ventana de contexto y la cache KV (no confirmado por el autor).
- La version GGUF Q4_K_M ocupa 2,6 GB y puede ejecutarse en CPU con llama.cpp, apta para dispositivos de borde.
- GPU recomendadas: no especificadas por el autor; por tamano, cabria en GPU de consumo como RTX 4090 o RTX 3090 en bf16.
- Opciones de despliegue: transformers (pesos safetensors), llama.cpp (GGUF) y endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 47,3 GB, por lo que incluye multiples versiones y formatos ademas de los pesos principales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Aadesh-4B (v6) | 4.000 millones | No disponible | Comandos seguros para robots domesticos, multilingue indic, world model | Apache 2.0 |
| Qwen3.5-4B (base) | 4.000 millones | No disponible | Modelo generalista de texto | Apache 2.0 |
| Alternativas de robotica con LLM | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada por el autor es frente al modelo base Qwen3.5-4B, donde Aadesh v6 mejora el exito de tarea del 6,4 % al 98,2 % y reduce las violaciones de seguridad del 2,7 % al 0,0 %. No se dispone de datos de otros modelos comparables de robotica en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas provienen del autor y de un conjunto de prueba propio de 600 filas; no hay evaluacion independiente.
- Los resultados de la version GGUF Q4_K_M no estan verificados: solo se ha realizado un smoke test, por lo que el rendimiento en 4 bits puede degradarse.
- El formato del prompt es critico: debe usarse el system prompt y el esquema de escenario del paquete aadesh-sim; un prompt distinto puede degradar la salida.
- El modelo se entreno con el razonamiento (etiquetas think) desactivado; si se activa en inferencia, razona en exceso antes de responder.
- El alcance es especifico de robotica domestica y 10 habilidades concretas; no es un modelo generalista.
- Riesgo de alucinacion en escenarios fuera de distribucion: no se han publicado tasas de alucinacion fuera del dominio de robotica.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios terminos que deben revisarse.
- El repositorio de 47,3 GB incluye versiones antiguas (tags v5, v4, v2) y multiples formatos; conviene seleccionar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/prabhsurat/aadesh-qwen3.5-4b
- Kaggle: https://www.kaggle.com/models/prabhsuratsingh/aadesh
- Codigo y generador de datos: https://github.com/prabhsuratsingh/aadesh
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
