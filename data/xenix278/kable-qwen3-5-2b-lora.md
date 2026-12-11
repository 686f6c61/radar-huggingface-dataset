# xenix278/Kable-Qwen3.5-2B-LoRA

## Resumen

Kable-Qwen3.5-2B-LoRA es un adaptador LoRA desarrollado por el usuario xenix278 (macxenixoblimar) sobre el modelo base Qwen/Qwen3.5-2B. Su funcion es muy concreta: lee un sketch de Arduino o ESP32 y devuelve, en formato Kable JSON, la lista de componentes que utiliza y el GPIO asociado a cada senal. Ese JSON lo consume despues la herramienta Kable, que lo transforma en un `diagram.json` de Wokwi anadiendo alimentacion, tierra, resistencias y disposicion mediante reglas deterministas.

El modelo resuelve un problema acotado pero practico: automatizar el paso de codigo embebido a esquema de cableado verificable. No es un modelo de proposito general, sino un adaptador especializado entrenado con AutoScientist de Adaption sobre datos refinados con Adaptive Data del mismo proveedor. El modelo base aporta una ventana de contexto y una arquitectura transformer propias de la familia Qwen3.5, mientras que el adaptador anade el conocimiento de dominio sobre 37 tipos de componentes electronicos.

La relevancia actual reside en su enfoque de evaluacion: el autor reporta un 67,8% de acierto exacto sobre 214 sketches reales de GitHub de 127 propietarios cuyo codigo no se uso en entrenamiento, frente al 0,0% del modelo base sin entrenar y al 56,5% de un sistema de reglas sin IA. Combinado con el fallback de reglas alcanza el 70,6%. El adaptador ocupa unos 0,1 GB en el repositorio y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA r32; base de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, sin dropout, aplicado a todas las proyecciones de atencion y MLP del modelo base Qwen3.5-2B. El entrenamiento uso 3 epocas con learning rate 2e-4, scheduler coseno con 5% de warm-up, y calculo de perdida unicamente sobre las respuestas. Se selecciono la mejor de una iteracion con una win rate de 0,83 frente a un objetivo de 0,70 (run `cf4a52a0`).

El dataset consta de 13.398 filas: 224 sketches reales de repositorios GitHub con licencias permisivas, 1.182 de esos sketches con sus pines renumerados, y 11.992 sketches generados cuyas respuestas son correctas por construccion. Se publica como el dataset de Kaggle `macxenixoblimar/kable-arduino-sketch-to-wiring`. Mediante Adaptive Data se anadio una traza de razonamiento a cada fila, conservandola solo en las 4.755 filas donde los pines de Adaption coincidian exactamente con la respuesta verificada y la traza no usaba un formato distinto. Los secretos presentes en sketches reales (contrasenas Wi-Fi, claves API, credenciales MQTT) se sustituyeron por marcadores antes de la publicacion.

## Capacidades

- Lectura de sketches Arduino C++ y extraccion de componentes y pines en formato Kable JSON.
- Cobertura de 37 tipos de componente (LEDs, botones, sensores, pantallas, motores y otros), cada uno con senales nombradas; lo no reconocido se etiqueta como `other` con sus GPIOs.
- Deteccion del nivel activo de un boton (activo alto o bajo) y del pin comun de un LED RGB.
- Soporte de placas ESP32 DevKit y Arduino Uno.
- Generacion de JSON valido en el 95,3% de los casos evaluados.
- Capacidad de razonamiento entrenada en algunas filas, aunque el autor recomienda desactivar el modo thinking en inferencia (las etiquetas think empeoran el resultado al 66,8%).
- Integracion con tool calling indirecta a traves de la CLI de Kable y del servidor vLLM.

## Casos de uso

- Documentacion automatica de proyectos embebidos: dado un sketch existente, generar el JSON de componentes y pines para incorporarlo a la documentacion del repositorio, aprovechando el 95,3% de JSON valido.
- Generacion de diagramas Wokwi en CI: integrar la CLI `python -m kable my_sketch.ino` en un pipeline que valide que el cableado generado coincide con el codigo antes de publicar un proyecto educativo.
- Herramientas de ensenanza de electronica: convertir ejemplos de aula en diagramas de Wokwi para que los estudiantes comprueben el cableado sin montar el circuito fisico.
- Auditoria de proyectos de terceros: procesar sketches de repositorios publicos para inventariar componentes y detectar usos de pines potencialmente conflictivos.
- Asistencia en migracion de prototipos: extraer la asignacion de pines de un sketch Arduino Uno para planificar su adaptacion a ESP32, con la advertencia de que el modelo solo cubre ambas placas por separado.
- Preprocesado para sistemas de reglas: usar el adaptador como primer paso y el fallback de reglas de Kable como segundo, alcanzando el 70,6% de acierto exacto y el 100% de JSON valido.
- Servicio interno de conversion codigo-a-esquema: desplegar con `vllm serve` y consumir via HTTP con `KABLE_URL` y `KABLE_MODEL`, manteniendo el modelo base compartido y cargando el adaptador por peticion.

## Benchmarks y rendimiento

Evaluacion sobre 214 sketches reales de GitHub de 127 propietarios no vistos en entrenamiento (rango del 95% por bootstrap sobre propietarios):

| Modelo | Exacto | Rango 95% | JSON valido |
|---|---|---|---|
| Qwen3.5-2B sin entrenar, prompt simple | 0,0% | no disponible | no disponible |
| Qwen3.5-2B sin entrenar, formato y 2 ejemplos | 15,0% | 8,1-21,6 | 32,2% |
| Reglas sin IA | 56,5% | 46,2-65,8 | 100% |
| Este modelo | 67,8% | 59,8-74,6 | 95,3% |
| Este modelo + fallback de reglas (Kable) | 70,6% | 63,0-77,0 | 100% |

Desglose adicional: sketches ESP32 64,9%, Arduino Uno 80,0% (con fallback). En los 39 sketches de desarrollo: 76,9%, y 79,5% con fallback. El mismo base entrenado sin filas de razonamiento (run 1) obtuvo 65,0% / 68,7%; sobre los mismos sketches este modelo corrigio 11 y rompio 5 (+2,8 puntos, rango pareado del 95% de -0,9 a +6,5).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa unos 0,1 GB y el modelo base de 2B requiere aproximadamente 4-5 GB en FP16, menos con cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en precision reducida; A100/H100 para servir con vLLM en produccion con multiples peticiones.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: vLLM con `enable_lora=True`, `max_lora_rank=32` y `limit_mm_per_prompt={"image": 0, "video": 0}`; servidor con `vllm serve Qwen/Qwen3.5-2B --enable-lora --lora-modules kable=xenix278/Kable-Qwen3.5-2B-LoRA --max-lora-rank 32`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exacto (mismo test) | JSON valido | Licencia |
|---|---|---|---|---|---|
| Kable-Qwen3.5-2B-LoRA | 2B (LoRA r32) | no disponible | 67,8% | 95,3% | Apache-2.0 |
| Qwen3.5-2B sin entrenar (few-shot) | 2B | no disponible | 15,0% | 32,2% | Apache-2.0 |
| Reglas sin IA (Kable) | no aplica | no aplica | 56,5% | 100% | no disponible |

No se dispone de comparaciones con otros adaptadores especializados en conversion de sketches a cableado en la informacion proporcionada.

## Limitaciones y advertencias

- Los pines que el codigo nunca nombra (I2C o SPI por defecto, pines internos de librerias) son el fallo mas frecuente.
- Los componentes fuera de los 37 tipos se devuelven como `other`, con menor estructura en la respuesta.
- Solo se entreno con Arduino C++ de un unico fichero para ESP32 DevKit y Arduino Uno; otras placas o estructuras multiproyecto no estan cubiertas.
- El modelo lee codigo, no intencion: codigo incorrecto produce un cableado incorrecto coherente. Hay que verificar antes de alimentar un circuito.
- El modo thinking empeora el resultado (66,8% frente a 67,8% sin el); se recomienda desactivarlo con `enable_thinking: False`.
- El modelo solo esta entrenado en ingles; prompts en otros idiomas no estan soportados de forma oficial.
- Riesgo de alucinacion en pines no presentes en el codigo y en componentes ambiguos.
- Aunque la licencia es Apache-2.0, las licencias de los datos de entrenamiento se detallan en la pagina de Kaggle y deben revisarse para uso comercial.
- Sesgos conocidos: no se documentan sesgos especificos mas alla de la cobertura limitada de placas y componentes.

## Enlaces

- Hugging Face: https://huggingface.co/xenix278/Kable-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio Kable: https://github.com/mgoblimar/kable
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/macxenixoblimar/kable-arduino-sketch-to-wiring
