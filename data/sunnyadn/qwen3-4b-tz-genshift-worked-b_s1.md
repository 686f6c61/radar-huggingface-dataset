# sunnyadn/qwen3-4b-tz-genshift-worked-B_s1

## Resumen

El modelo `sunnyadn/qwen3-4b-tz-genshift-worked-B_s1` es un adaptador LoRA de rango 32 construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario sunnyadn en el marco de la competición White Circle Halo (pista de post-entrenamiento `ft-hf`), y su propósito es muy concreto: resolver tareas de programación de reuniones entre husos horarios IANA, razonando paso a paso y devolviendo la respuesta final en formato JSON.

El adaptador especializa al modelo base en un dominio estrecho: calcular la franja de reunión más temprana que encaje con el horario laboral y los días laborables de todos los participantes repartidos por distintas zonas horarias, o determinar que no existe ninguna franja válida. Se entrenó con Halo 1.3.0 sobre una única GPU H100 en Modal, empleando 1.980 filas de un conjunto de 2.000 del dataset `sunnyadn/tz-meeting-genshift` (generador B, semilla 1).

Por su naturaleza es un artefacto de investigación y competición, no un modelo de propósito general: no sustituye al Qwen3-4B-Instruct-2507 original, sino que se carga como adaptador PEFT encima de él. Su relevancia radica en documentar el efecto del "generator shift" (cambio de generador de datos) y del razonamiento paso a paso en tareas de scheduling, más que en ofrecer un modelo desplegable de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre el transformer denso Qwen3-4B-Instruct-2507. El LoRA tiene rango 32 y se entrenó con Halo 1.3.0 sobre una GPU H100 en Modal, con los mismos hiperparámetros que las ejecuciones de respuesta directa: 570 pasos de optimizador durante 3 épocas sobre 1.980 filas de entrenamiento (de un total de 2.000; Halo reservó 20 como held out). Los datos provienen de `sft_worked/B_s1.jsonl`, generador B, semilla de entrenamiento 1.

El entrenamiento es de tipo SFT (supervised fine-tuning) sobre trazas de razonamiento paso a paso seguidas de una respuesta final en JSON. No se documenta en la información disponible el uso de RLHF, DPO ni de innovaciones de decodificación especulativa. El autor indica que se trata de un reentrenamiento del run B_s1 del estudio con `competition/gen_shift/train_worked.sh` y que no es idéntico bit a bit al run original.

## Capacidades

- Razonamiento paso a paso sobre restricciones de horario laboral, días laborables y husos horarios IANA.
- Cálculo de la franja de reunión más temprana que satisface a todos los participantes.
- Detección de imposibilidad: devuelve que no existe franja válida cuando las restricciones no se pueden cumplir.
- Salida estructurada en JSON con la respuesta final tras el razonamiento.
- Generación de hasta 2.048 tokens nuevos por respuesta (valor por defecto de la skill `tz_worked`).
- Herencia de las capacidades generales del modelo base Qwen3-4B-Instruct-2507 (no evaluadas específicamente en este adaptador).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Programación automática de reuniones internacionales: dado un conjunto de participantes con sus husos IANA, horarios laborales y días laborables, el modelo razona paso a paso y devuelve en JSON la primera franja válida, lo que permite integrarlo en un planificador de calendario.
- Asistente de coordinación de equipos distribuidos: al recibir las restricciones de cada miembro, el adaptador calcula una propuesta de slot y permite a un backend validar o presentar la respuesta sin post-procesar texto libre.
- Automatización de respuestas en herramientas de scheduling: la salida JSON facilita el consumo directo por parte de APIs de calendario (Google Calendar, Outlook) que necesiten un slot concreto o un indicador de imposibilidad.
- Evaluación comparativa de estrategias de generación de datos: sirve como artefacto reproducible para estudiar el efecto del "generator shift" (generador B frente a otros) y del razonamiento paso a paso frente a la respuesta directa en tareas de scheduling.
- Docencia e investigación en post-entrenamiento: al ser un LoRA pequeño (0,1 GB) sobre un modelo de 4B, es adecuado para experimentos de fine-tuning supervisado con recursos limitados a una GPU.
- Pruebas de robustez en razonamiento temporal: útil para medir cómo un modelo pequeño maneja restricciones cruzadas de husos horarios, días laborables y márgenes horarios, y para identificar fallos sistemáticos en ese dominio.
- Integración en pipelines de CI para validar adaptadores: el script `eval.sh` de la competición permite reproducir la evaluación con una semilla y volcar resultados a JSON, lo que encaja en un flujo de validación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en safetensors; el modelo base Qwen3-4B-Instruct-2507 debe cargarse aparte.
- VRAM estimada para inferencia: no disponible de forma explícita; depende de la cuantización del modelo base de 4B (orientativamente, un modelo de 4B en FP16 requiere alrededor de 8 GB, y en cuantizaciones de 4 bits puede caber en GPUs de consumo con 6-8 GB, aunque este dato no se confirma en la información proporcionada).
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: el flujo documentado usa el entorno Halo 1.3.0 con `competition/gen_shift/eval.sh`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunnyadn/qwen3-4b-tz-genshift-worked-B_s1 | LoRA r32 sobre 4B | no disponible | Adaptador especializado en scheduling | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo base de propósito general | no disponible en esta ficha | Hugging Face |
| Adaptadores del mismo estudio (runs direct-answer y otros generadores) | LoRA sobre 4B | no disponible | Variantes del mismo experimento | apache-2.0 (presumible) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: solo está entrenado para scheduling con husos horarios IANA; su uso fuera de esa tarea no está validado.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3-4B-Instruct-2507 y el entorno PEFT/Halo para funcionar.
- Reproducibilidad parcial: el autor advierte que este reentrenamiento no es idéntico bit a bit al run original del estudio.
- Riesgo de alucinación en el razonamiento intermedio y en la salida JSON: no se documentan métricas de exactitud ni de validez del esquema de salida.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe específico.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: apache-2.0 en el adaptador, pero conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 antes de un uso comercial.
- Sin descargas ni likes en el momento de la consulta, y sin pipeline declarado: no hay evidencia de uso en producción.
- El límite de 2.048 tokens nuevos por respuesta puede ser insuficiente para escenarios de scheduling muy complejos con muchos participantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnyadn/qwen3-4b-tz-genshift-worked-B_s1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/sunnyadn/tz-meeting-genshift
- Write-up del estudio: https://huggingface.co/spaces/sunnyadn/generator-shift-writeup
- Repositorio Halo (rama ft-genshift): https://github.com/sunnyadn/halo/tree/52fea240
