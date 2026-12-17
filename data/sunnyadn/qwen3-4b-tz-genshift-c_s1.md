# sunnyadn/qwen3-4b-tz-genshift-C_s1

## Resumen

`sunnyadn/qwen3-4b-tz-genshift-C_s1` es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sunnyadn para la competición White Circle Halo (pista de post-entrenamiento `ft-hf`). Su propósito es muy específico: dado un conjunto de participantes con sus franjas horarias y días laborables expresados en zonas horarias IANA, el modelo devuelve una respuesta JSON con la primera franja de reunión que encaja con la disponibilidad de todos, o indica que no existe ninguna.

El adaptador se entrenó con Halo 1.3.0 sobre 1.980 de los 2.000 elementos del generador C (semilla de entrenamiento 1), dejando 20 elementos en reserva para evaluación. El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente los pesos del adaptador en formato safetensors, no el modelo completo. Se trata de un modelo de respuesta directa, utilizado como comparación frente a un adaptador alternativo con razonamiento paso a paso en un estudio sobre cambio de generador (generator shift).

Su relevancia radica en que demuestra una mejora sustancial sobre el modelo base en una tarea estructurada de planificación horaria: el modelo base acertó 261 de 1.986 preguntas y el adaptador 535, aunque la mayor parte de la ganancia provino de responder "no hay franja" con más frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador sobre un modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un modelo de lenguaje de 4.000 millones de parámetros con arquitectura transformer. No se modifica la arquitectura del modelo base; el adaptador añade matrices de bajo rango entrenables que se fusionan o aplican en tiempo de inferencia mediante la librería PEFT.

El entrenamiento se realizó con Halo 1.3.0 sobre 1.980 ejemplos del dataset `sunnyadn/tz-meeting-genshift` (generador C, semilla 1), con 20 ejemplos reservados por Halo para evaluación. El adaptador fue reentrenado con el `train.sh` de la propuesta en Modal sobre una H100, con los mismos datos, hiperparámetros y semilla que la ejecución original, aunque los pesos resultantes difieren de los de aquella ejecución. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de respuestas en formato JSON estructurado con la primera franja de reunión compatible.
- Razonamiento sobre zonas horarias IANA, días laborables y franjas de disponibilidad de múltiples participantes.
- Detección de casos sin solución ("no hay franja disponible") dentro de la lógica de la tarea.
- Respuesta directa, sin cadena de razonamiento explícita (a diferencia del adaptador hermano con razonamiento paso a paso).
- Capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507, aunque el adaptador está especializado en la tarea de planificación horaria.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada para este adaptador.

## Casos de uso

- Programación automática de reuniones entre equipos distribuidos: el adaptador recibe las zonas horarias IANA y los días laborables de cada participante y devuelve en JSON la primera franja compatible, lo que permite integrarlo en asistentes de calendario o bots de coordinación.
- Automatización de agendas en herramientas de productividad: se puede invocar desde un backend que traduzca las preferencias de los usuarios a la estructura de entrada esperada y consuma la salida JSON para crear el evento.
- Evaluación de investigación sobre cambio de generador: el adaptador sirve como referencia de respuesta directa en estudios que comparan el comportamiento de modelos entrenados con distintos generadores de datos sintéticos.
- Filtrado previo de solicitudes de reunión: en un flujo de atención interna, el modelo puede descartar rápidamente solicitudes sin franja viable antes de escalar a un humano.
- Benchmarking de post-entrenamiento: al estar entrenado con Halo y un dataset público, permite reproducir experimentos de ajuste fino con LoRA sobre Qwen3-4B en tareas estructuradas.
- Prototipado de asistentes de coordinación multi-zona: su tamaño reducido (adaptador de 0,1 GB sobre un modelo de 4B) facilita desplegarlo en entornos con recursos limitados para validar la lógica de planificación antes de pasar a producción.

## Benchmarks y rendimiento

| Modelo | Aciertos (de 1.986) | Aciertos tras limpieza (de 2.000) |
|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 261 | 273 |
| sunnyadn/qwen3-4b-tz-genshift-C_s1 | 535 | 549 |

Tras la evaluación se eliminaron 14 preguntas del generador C que coincidían con entradas de entrenamiento al ignorar los nombres de los participantes. La mayor parte de la mejora se debió a que el adaptador respondió "no hay franja" en 985 de las 1.304 preguntas resolubles fuera del generador C.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre un modelo de 4B, los requisitos son los del modelo base Qwen3-4B-Instruct-2507 más el pequeño overhead del adaptador (0,1 GB).
- GPU recomendadas: el entrenamiento se realizó en una H100 según la model card; para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: PEFT (librería declarada), Halo 1.3.0 mediante el script `competition/gen_shift/eval.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunnyadn/qwen3-4b-tz-genshift-C_s1 | Adaptador LoRA sobre 4B | No disponible | 535/1.986 (549/2.000 tras limpieza) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 261/1.986 (273/2.000 tras limpieza) | Apache 2.0 | Hugging Face |
| sunnyadn/qwen3-4b-tz-genshift-worked-B_s1 | Adaptador LoRA sobre 4B | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea (planificación de reuniones con zonas horarias IANA), por lo que su uso fuera de ese dominio no está validado.
- La mayor parte de la mejora sobre el modelo base proviene de responder "no hay franja" con más frecuencia (985 de 1.304 preguntas resolubles fuera del generador C), lo que sugiere un posible sesgo hacia la respuesta negativa y riesgo de falsos negativos en casos sí resolubles.
- Los pesos del adaptador difieren de los de la ejecución original de entrenamiento, según indica la propia model card.
- No se especifican idiomas soportados, longitud de contexto, cuantizaciones ni requisitos de hardware para inferencia.
- Riesgo de alucinación en la salida JSON: no se documentan mecanismos de validación de esquema en la información disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen3-4B-Instruct-2507.
- El adaptador se entrenó sobre 1.980 ejemplos de un único generador (C) y semilla (1), lo que limita la generalización a otros generadores o distribuciones de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnyadn/qwen3-4b-tz-genshift-C_s1
- Dataset de entrenamiento: https://huggingface.co/datasets/sunnyadn/tz-meeting-genshift
- Adaptador con razonamiento paso a paso: https://huggingface.co/sunnyadn/qwen3-4b-tz-genshift-worked-B_s1
- Write-up del estudio: https://huggingface.co/spaces/sunnyadn/generator-shift-writeup
- Repositorio Halo (rama ft-genshift): https://github.com/sunnyadn/halo/tree/ft-genshift
- Mediciones por generador: https://github.com/sunnyadn/halo/tree/ft-genshift/competition/gen_shift/measurements
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
