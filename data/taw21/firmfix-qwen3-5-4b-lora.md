# taw21/firmfix-qwen3.5-4b-lora

## Resumen

FirmFix Qwen3.5-4B LoRA es un adaptador LoRA sobre el checkpoint Qwen/Qwen3.5-4B (revisión 851bf6e8) especializado en depuración y generación de pruebas para drivers en C de sistemas embebidos. Lo desarrolla el usuario taw21 en el marco de la White Circle Halo Competition (pista ft-hf) y se entrenó con la herramienta Halo 1.3.0. El adaptador resuelve cinco tareas concretas sobre drivers que corren contra un periférico de microcontrolador simulado: corregir un bug inyectado a partir de un síntoma de fallo, escribir un fichero de test unitario que detecte copias con bugs, clasificar un fault de Cortex-M desde un volcado de registros, dar valores de registro para una configuración de periférico y corregir una sección crítica ausente que permite una carrera de interrupción.

La relevancia del modelo está en su enfoque de evaluación: cada respuesta se valida compilando bajo ASan/UBSan y ejecutando tests ocultos, o por coincidencia exacta en las tareas de clasificación y configuración. Sobre 418 tareas de 100 drivers reservados, el adaptador eleva el pass@1 global del 9,35 % del modelo base al 54,50 %, y el macro de las tareas T1-T4 del 11,68 % al 68,12 %.

Arquitectura y tamaño corresponden al modelo base Qwen3.5-4B, un checkpoint de visión-lenguaje de 4 mil millones de parámetros; el adaptador añade únicamente los pesos LoRA (r 64, α 128). El repositorio ocupa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B (checkpoint vision-lenguaje, con proyecciones Gated DeltaNet) |
| Parametros totales | 4 mil millones (modelo base); adaptador LoRA r 64, α 128, dropout 0,05 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estándar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un checkpoint de visión-lenguaje que el autor carga con `AutoModelForImageTextToText`. Los módulos LoRA se insertan en las proyecciones de atención, MLP y Gated DeltaNet del modelo base. El entrenamiento se realizó con Halo 1.3.0 (`scripts/training/sft.py`) sobre el dataset taw21/firmfix-sft, con 6.823 filas, durante 2 épocas, learning rate 1e-4 con decaimiento coseno, batch 2 con acumulación de gradiente 2, filas empaquetadas de 8.192 tokens y semilla 0. El total fue de 1.364 pasos en 38 minutos sobre una única GPU B200.

El modo de razonamiento debe estar desactivado (`enable_thinking=False`): el modelo se entrenó y evaluó así. Las respuestas se emiten en bloques `<diagnosis>` y `<file name="...">` para las tareas T1, T2 y T5, y en un bloque `<answer>{json}</answer>` para T3 y T4. No se documenta el uso de RLHF o DPO; el proceso descrito es un SFT supervisado.

## Capacidades

- Corrección de bugs en drivers C de sistemas embebidos a partir de un síntoma de fallo (tarea T1).
- Generación de ficheros de test unitario que detectan versiones con bugs del driver (tarea T2).
- Clasificación de faults de Cortex-M desde un volcado de registros (tarea T3).
- Cálculo de valores de registro para configurar un periférico (tarea T4).
- Corrección de secciones críticas ausentes que provocan carreras con interrupciones (tarea T5).
- Generación de texto y conversación multi-turno mediante plantilla de chat.
- Salida estructurada en bloques XML y JSON según lo pida el prompt.
- Capacidades de visión heredadas del checkpoint base (no evaluadas en el adaptador).
- Soporte de tool calling y agentes: no documentado en la información disponible.

## Casos de uso

- Depuración automatizada de drivers de periféricos: dado un fallo reproducido en un simulador de registros, el modelo propone el parche en un bloque `<diagnosis>` y el fichero corregido, lo que encaja en un pipeline de integración que compile y ejecute tests bajo ASan/UBSan.
- Generación de suites de test de regresión: el adaptador escribe ficheros de test que fallan contra copias con bugs inyectados, útil para ampliar la cobertura de drivers CAN, DMA o watchdog en un repositorio de firmware.
- Triaje de faults en producción embebida: a partir de un volcado de registros de Cortex-M, clasifica el tipo de fault con un 95,56 % de acierto en la evaluación, lo que permite automatizar la primera línea de diagnóstico en sistemas de telemetría.
- Asistencia a configuración de periféricos: genera los valores de registro necesarios para una configuración dada con un 78,33 % de acierto, adecuado como borrador que el ingeniero revisa antes de flashear.
- Revisión de concurrencia en código de interrupciones: detecta secciones críticas ausentes que permiten carreras, un patrón frecuente en drivers de microcontroladores.
- Formación y evaluación de equipos de firmware: al ejecutarse sobre un simulador a nivel de registro, sirve como entorno de prácticas y como banco de pruebas reproducible sin hardware.
- Integración en asistentes de código para C embebido: el adaptador puede envolverse en un servicio de generación con plantilla de chat y modo thinking desactivado para sugerencias de parche en el IDE.

## Benchmarks y rendimiento

Resultados de taw21/firmfix-eval: 418 tareas de 100 drivers reservados (incluye familias CAN, DMA y watchdog no vistas en entrenamiento). pass@1 en %, media ± desviación típica sobre semillas 0, 1 y 2, temperatura 0,6, top_p 0,95, thinking desactivado, backend transformers sobre una B200.

| Modelo | Global | Macro T1-T4 | T1 | T2 | T3 | T4 | T5 |
|---|---|---|---|---|---|---|---|
| Qwen3.5-4B | 9,35 ± 0,15 | 11,68 | 42,71 | 0,68 | 1,11 | 2,22 | 0 |
| + FirmFix LoRA | 54,50 ± 1,23 | 68,12 | 80,90 | 17,69 | 95,56 | 78,33 | 0 |

El intervalo de confianza bootstrap al 95 % del macro T1-T4 tras el entrenamiento es 62,95-72,33. La tarea T5 cuenta con una sola tarea, por lo que su resultado de 0 no es concluyente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4 mil millones en bfloat16 requiere aproximadamente 8-10 GB solo para pesos, más overhead de activaciones y caché KV; el adaptador añade una fracción pequeña (repositorio de 0,3 GB).
- GPU recomendadas: B200 (usada en entrenamiento y evaluación), A100 40/80 GB, H100; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para el base en bfloat16 o cuantizado.
- Cabe en GPU consumer de 24 GB con holgura; en 16 GB conviene cuantizar el base.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM y TGI si soportan el adaptador LoRA; llama.cpp/Ollama requerirían fusionar el adaptador y convertir a GGUF (no documentado).
- Latencia y throughput: no disponibles; el autor solo reporta el coste de entrenamiento (38 minutos, 1.364 pasos en una B200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FirmFix Qwen3.5-4B LoRA | 4B (base) + LoRA | no disponible | Depuración de drivers C embebidos | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B base | 4B | no disponible | Modelo general vision-lenguaje | no disponible en la información | Hugging Face |
| Alternativas especializadas en código embebido | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la única comparación publicada es contra el propio modelo base.

## Limitaciones y advertencias

- Los drivers evaluados son pequeños, de un solo fichero y corren sobre un simulador a nivel de registro, no sobre hardware ni una HAL real; las habilidades pueden no transferirse a bases de código grandes.
- La tarea T2 sigue siendo difícil: solo el 17,69 % de las suites superan el umbral de mutación.
- No se midió la regresión en tareas generales tras el ajuste, por lo que puede haber degradado capacidades del modelo base.
- La receta de datos se eligió sobre el conjunto de test, ya que no existía partición de desarrollo durante el desarrollo; los resultados pueden estar optimistas.
- El modo thinking debe estar desactivado; con thinking activo el comportamiento no está validado.
- Idiomas soportados no documentados; el entrenamiento se centra en prompts en inglés sobre código C.
- Riesgo de alucinación en valores de registro y diagnósticos no cubiertos por el simulador; conviene validar con compilación y tests antes de usar en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taw21/firmfix-qwen3.5-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/taw21/firmfix-sft
- Dataset de evaluación: https://huggingface.co/datasets/taw21/firmfix-eval
- Herramienta Halo: https://github.com/whitecircle/halo
- Código del autor (rama `work`): https://github.com/tawheedrony/halo
