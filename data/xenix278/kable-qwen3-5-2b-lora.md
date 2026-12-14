# xenix278/Kable-Qwen3.5-2B-LoRA

## Resumen

Kable-Qwen3.5-2B-LoRA es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario xenix278. Su proposito es muy concreto: leer un sketch de Arduino o ESP32 y devolver en formato JSON (denominado Kable JSON) la lista de componentes que utiliza y el pin GPIO asociado a cada senal. El adaptador no genera el diagrama de cableado por si mismo; es la herramienta de linea de comandos Kable la que transforma esa respuesta en un fichero `diagram.json` de Wokwi, anadiendo alimentacion, tierra, resistencias y disposicion mediante reglas deterministas.

El modelo no pretende ser un asistente general, sino un componente especializado dentro de un pipeline de conversion de codigo embebido a esquema de conexionado. Se entrena con AutoScientist de Adaption sobre datos refinados con Adaptive Data, tambien de Adaption, y se distribuye con licencia Apache-2.0, igual que el modelo base. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo completo.

La relevancia actual del adaptador reside en su enfoque hibrido: combina un modelo pequeno (2B parametros) con reglas explicitas para superar tanto a un LLM sin entrenar como a un sistema puramente basado en reglas. Segun la model card, alcanza un 67,8% de acierto exacto en 214 sketches reales, y un 70,6% cuando se anade el fallback por reglas, frente al 56,5% del sistema solo de reglas y el 15,0% del modelo base con prompt few-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B; rango 32, alpha 64, dropout 0, aplicado a todas las proyecciones de atencion y MLP |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B, sin dato explicito en la model card) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite las cuantizaciones habituales de Qwen3.5-2B |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, sin dropout, aplicado a todas las proyecciones de atencion y MLP del modelo base Qwen3.5-2B. Se entreno durante 3 epocas con tasa de aprendizaje 2e-4, scheduler coseno con 5% de warm-up, y calculo de perdida unicamente sobre las respuestas. El proceso se ejecuto con AutoScientist de Adaption (run `cf4a52a0`), seleccionando la mejor de una iteracion con una win rate de 0,83 frente a un objetivo de 0,70.

El conjunto de entrenamiento consta de 13.398 filas: 224 sketches reales de repositorios GitHub con licencias permisivas, 1.182 de ellos con los pines renumerados, y 11.992 sketches generados cuyas respuestas son correctas por construccion. El dataset se publico en Kaggle como `macxenixoblimar/kable-arduino-sketch-to-wiring`. Mediante Adaptive Data se anadio una traza de razonamiento a cada fila; el modelo final se entreno con trazas en 4.755 filas, aunque en inferencia se recomienda desactivar el modo thinking porque escribir las trazas en el momento de la respuesta obtuvo peor resultado (66,8% frente a 67,8%). Las credenciales sensibles (contrasenas Wi-Fi, claves API, logins MQTT) se sustituyeron por marcadores de posicion antes de subir los datos.

## Capacidades

- Lectura de sketches de Arduino C++ de un solo fichero para las placas ESP32 DevKit y Arduino Uno.
- Extraccion de la lista de componentes y del GPIO asociado a cada senal, en formato Kable JSON.
- Cobertura de 37 tipos de componente (LEDs, botones, sensores, pantallas, motores, etc.), cada uno con senales nombradas; cualquier otro componente se devuelve como `other` con sus GPIO.
- Deteccion del nivel activo de un boton (`active: high` o `active: low`).
- Deteccion del pin comun de un LED RGB.
- Generacion de JSON valido en el 95,3% de los casos.
- Entrenado con trazas de razonamiento en parte de las filas, aunque el modo thinking debe desactivarse en inferencia.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Conversion automatica de sketches a diagramas Wokwi: el adaptador produce el Kable JSON que la herramienta Kable transforma en `diagram.json`, anadiendo alimentacion, tierra, resistencias y disposicion mediante reglas. Es el caso de uso principal y el unico documentado por el autor.
- Integracion en pipelines de CI/CD para documentacion de hardware: dado un repositorio de firmware, generar automaticamente el esquema de conexionado y detectar discrepancias entre el codigo y la documentacion existente.
- Auditoria de proyectos embebidos de terceros: procesar sketches de repositorios publicos para inventariar componentes y pines, util en tareas de mantenimiento o migracion.
- Docencia y revision de practicas: comprobar si el cableado descrito por un estudiante coincide con el que implica su codigo, usando el JSON como referencia estructurada.
- Servicio local con vLLM: desplegar el adaptador con `vllm serve` y consumirlo desde la CLI de Kable mediante las variables `KABLE_URL` y `KABLE_MODEL`, sin depender de servicios externos.
- Generacion de esquemas para prototipado rapido: a partir de un sketch funcional, obtener el diagrama de Wokwi para simular el circuito antes de montarlo fisicamente.
- Preprocesado para herramientas de analisis estatico: el JSON estructurado sirve como entrada a validadores que comprueben conflictos de pines o componentes incompatibles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 214 sketches reales de proyectos publicos de GitHub, de 127 propietarios ninguno de cuyos codigos se uso en entrenamiento. "Exact" exige acertar la placa, todos los componentes, todos los pines, el nivel activo de un boton y el pin comun de un LED RGB. El intervalo del 95% se calcula por bootstrap sobre propietarios.

| Modelo | Exact | Rango 95% | JSON valido |
|---|---|---|---|
| Qwen3.5-2B sin entrenar, prompt simple | 0,0% | | |
| Qwen3.5-2B sin entrenar, formato de respuesta y 2 ejemplos en el prompt | 15,0% | 8,1-21,6 | 32,2% |
| Reglas sin IA | 56,5% | 46,2-65,8 | 100% |
| Este modelo | 67,8% | 59,8-74,6 | 95,3% |
| Este modelo + fallback por reglas (comando Kable) | 70,6% | 63,0-77,0 | 100% |

Desglose adicional: sketches de ESP32 64,9%, Arduino Uno 80,0% (con fallback). En los 39 sketches de desarrollo: 76,9%, y 79,5% con fallback. La misma base entrenada sin trazas de razonamiento (run 1) obtuvo 65,0% y 68,7%; sobre los mismos sketches, este modelo corrigio 11 y rompio 5 (+2,8 puntos, rango pareado del 95% de -0,9 a +6,5).

## Requisitos de hardware

- VRAM estimada: el adaptador anade un coste marginal sobre el modelo base de 2B. En precision completa (fp16) el modelo base ronda los 4 GB; en cuantizacion de 4 bits, alrededor de 1,5-2 GB. No hay cifras oficiales en la model card.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base en fp16; para despliegue con vLLM se recomienda una GPU de datacenter (A100, H100) o una consumer de gama alta (RTX 4090, RTX 3090).
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en fp16, y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=32` (metodo documentado por el autor); llama.cpp y Ollama requeririan fusionar el adaptador con el modelo base, algo no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores LoRA especializados en la misma tarea en la informacion proporcionada. La comparacion mas relevante es contra el modelo base sin entrenar y contra el sistema de reglas, ya recogida en la tabla de benchmarks:

| Alternativa | Parametros | Contexto | Exact | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kable-Qwen3.5-2B-LoRA | 2B (base) + LoRA r32 | No disponible | 67,8% (70,6% con fallback) | Apache-2.0 | Hugging Face |
| Qwen3.5-2B sin entrenar (few-shot) | 2B | No disponible | 15,0% | Apache-2.0 | Hugging Face |
| Reglas sin IA (comando Kable) | No aplica | No aplica | 56,5% | No disponible | GitHub |

## Limitaciones y advertencias

- Los pines que el codigo nunca nombra (pines por defecto de I2C o SPI, pines integrados en una libreria) son el fallo mas frecuente.
- Los componentes fuera de los 37 tipos soportados se devuelven como `other`.
- Solo se entreno con Arduino C++ de un unico fichero para ESP32 DevKit y Arduino Uno; no cubre otras placas ni proyectos multifile.
- Lee codigo, no intencion: codigo incorrecto produce un cableado incorrecto coherente con el. Hay que verificar antes de alimentar un circuito.
- El modo thinking debe desactivarse en inferencia; activarlo reduce el acierto al 66,8%.
- El modelo solo entiende ingles, tanto en el prompt como en la salida.
- Riesgo de alucinacion en pines no nombrados y en componentes no reconocidos.
- El JSON valido no es del 100% (95,3%): es necesario validar la salida antes de consumirla.
- La licencia Apache-2.0 cubre el adaptador; las licencias de los datos de entrenamiento se listan en la pagina de Kaggle y deben revisarse para uso comercial.
- El modelo tiene 27 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/xenix278/Kable-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del comando Kable: https://github.com/mgoblimar/kable
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/macxenixoblimar/kable-arduino-sketch-to-wiring
- Graficas del dataset (Adaption Visualize): https://kable.adaptionlabs.app
