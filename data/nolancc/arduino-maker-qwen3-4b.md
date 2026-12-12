# NolanCC/arduino-maker-qwen3-4b

## Resumen

Arduino Maker Qwen3-4B es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 orientado a la escritura y correccion de sketches de Arduino y ESP32. Lo desarrolla el usuario NolanCC y se distribuye bajo licencia Apache-2.0. El modelo resuelve un problema muy concreto: la generacion de codigo embebido que compile correctamente para placas concretas y que corrija errores tipicos de programacion en C++ para microcontroladores (falta de `pinMode`, uso de `int` para `millis()`, desajustes de baud rate, etc.).

Se trata de un fine-tuning mediante LoRA (rango 16, alpha 32) sobre el modelo base de 4.022 millones de parametros, con un conjunto de datos propio de 4.767 ejemplos conversacionales. El resultado declarado por el autor es un salto en la tasa de acierto sobre un conjunto de evaluacion de 184 tareas: del 57,6 % del modelo base al 92,9 % tras el ajuste, con una tasa de compilacion del 97,8 %.

Su relevancia radica en la especializacion: frente a modelos generalistas, este modelo esta entrenado para el dominio del hardware abierto y los microcontroladores, un nicho donde los modelos generales fallan con frecuencia por desconocimiento de APIs de placa, limites de pines y convenciones del ecosistema Arduino. El contexto, la cuantizacion y los idiomas soportados no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA en `lora-adapter/` (~130 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros, y se ajusta mediante LoRA con TRL `SFTTrainer`. La configuracion del adaptador es rango 16, alpha 32, dropout 0,05 y aplicacion a todas las capas lineales. El entrenamiento usa el split de entrenamiento de `arduino-maker-sft` (4.767 ejemplos de chat), 190 pasos con 16 ejemplos por paso (aproximadamente 0,64 epochs), tasa de aprendizaje 2e-4 con schedule coseno y 3 % de warmup, precision bf16, longitud maxima de 4.096 tokens y gradient checkpointing. Se ejecuto en una unica NVIDIA A40 durante 70 minutos.

El resultado del entrenamiento reportado es una perdida en el split de test de 0,127 y una precision de token del 96,8 %. No se menciona RLHF ni DPO; el ajuste es puramente supervisado sobre datos conversacionales de dominio. La innovacion principal no es arquitectonica sino de especializacion: el conjunto de datos cubre tareas de escritura de sketches, correccion de errores de compilacion y correccion de errores de logica, con verificacion automatica mediante `arduino-cli`.

## Capacidades

- Generacion de sketches de Arduino para placas Uno, Nano y ESP32, incluyendo codigo C++ especifico del ecosistema Arduino.
- Correccion de errores de compilacion: identifica y repara fallos de sintaxis, APIs mal usadas y problemas de tipos.
- Correccion de errores de logica: detecta fallos como `pinMode` ausente, uso de `int` para `millis()`, desajustes de baud rate y problemas de temporizacion.
- Generacion de codigo sin `delay()` cuando se solicita, con patrones de temporizacion no bloqueante.
- Conversacion multi-turno mediante plantilla de chat (chat template de Qwen3).
- Compatibilidad con tool calling y function calling heredada del modelo base, aunque no se documenta de forma especifica para este ajuste.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de prototipado rapido: el modelo genera sketches completos para Uno, Nano o ESP32 a partir de una descripcion en lenguaje natural, lo que acelera la iteracion en fases de prueba de concepto.
- Correccion automatica de errores de compilacion en editores: integrado en un IDE o plugin, recibe el mensaje de error de `arduino-cli` y devuelve el sketch corregido, reduciendo el ciclo de prueba y error.
- Deteccion de errores de logica en revision de codigo: el modelo identifica patrones problematicos (falta de `pinMode`, `int` para `millis()`, baud rate incorrecto) que un revisor humano podria pasar por alto.
- Generacion de ejemplos didacticos: util para crear material de formacion con sketches funcionales y comentados para placas concretas.
- Automatizacion de tareas de mantenimiento: actualizacion de sketches antiguos a practicas no bloqueantes o a APIs mas recientes, con verificacion de compilacion.
- Integracion en pipelines de CI para proyectos de firmware: comprobacion automatica de que los sketches generados compilan para la placa objetivo antes de fusionar cambios.
- Asistencia en documentacion tecnica: generacion de explicaciones y comentarios en ingles sobre el codigo embebido producido.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluacion `arduino-maker-sft` (config `eval`, 184 tareas), con decodificacion greedy y hasta 2.048 tokens nuevos. Cada tarea se evalua extrayendo el sketch, compilandolo con `arduino-cli` para la placa objetivo y ejecutando las comprobaciones de la tarea.

| Slice | Tareas | Pass base | Pass ajustado | Compile base | Compile ajustado |
|---|---|---|---|---|---|
| Todas | 184 | 57,6 % | 92,9 % | 74,5 % | 97,8 % |
| Escribir sketch | 70 | 57,1 % | 92,9 % | 85,7 % | 100,0 % |
| Corregir error de compilacion | 69 | 72,5 % | 94,2 % | 72,5 % | 94,2 % |
| Corregir error de logica | 45 | 35,6 % | 91,1 % | 60,0 % | 100,0 % |
| Arduino Uno | 111 | 58,6 % | 91,0 % | 74,8 % | 96,4 % |
| ESP32 | 73 | 56,2 % | 95,9 % | 74,0 % | 100,0 % |

La mayor mejora se produce en la correccion de errores de logica (del 35,6 % al 91,1 %). El autor advierte que las tareas de evaluacion estan reservadas respecto al entrenamiento pero provienen de las mismas plantillas, por lo que la metrica mide la asimilacion del estilo de tarea y no el rendimiento en preguntas reales desordenadas. Aprobar significa que el sketch compila y supera comprobaciones textuales, no que se haya probado en hardware real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4.022 millones de parametros en bf16 se requieren aproximadamente 8 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits el requisito baja a rangos de 4-6 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor entreno en una NVIDIA A40; para inferencia son adecuadas A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16, y en tarjetas de 4-6 GB con cuantizacion (estimacion orientativa).
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM (`vllm serve NolanCC/arduino-maker-qwen3-4b`) y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documenta soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arduino Maker Qwen3-4B | 4.022 M | no disponible | Sketches Arduino/ESP32 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Modelos generalistas de codigo de ~4B | variable | variable | Codigo general | variable | Hugging Face |

La comparacion mas directa y documentada es con el modelo base: en el conjunto de evaluacion, el ajuste eleva la tasa de acierto del 57,6 % al 92,9 % y la de compilacion del 74,5 % al 97,8 %. No se dispone de comparaciones con otros modelos especializados en Arduino o embebidos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo conoce mejor las placas Uno, Nano y ESP32; otras placas y librerias menos comunes pueden dar resultados mas debiles.
- Las metricas de evaluacion provienen de plantillas similares a las de entrenamiento, por lo que la mejora en preguntas reales y desordenadas sera menor que la reportada.
- Aprobar la evaluacion significa compilar y superar comprobaciones textuales, no haber sido probado en hardware real.
- Riesgo de alucinacion en numeros de pin, voltajes y limites de corriente: el autor recomienda verificar siempre contra los componentes propios antes de cablear.
- Idiomas soportados limitados al ingles; no se documenta soporte de castellano.
- Longitud de contexto no documentada; el entrenamiento uso 4.096 tokens como maximo.
- Hereda las limitaciones y sesgos del modelo base Qwen3-4B-Instruct-2507.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantias del autor.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NolanCC/arduino-maker-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/NolanCC/arduino-maker-sft
