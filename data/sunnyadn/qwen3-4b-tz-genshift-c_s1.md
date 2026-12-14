# sunnyadn/qwen3-4b-tz-genshift-C_s1

## Resumen

El modelo `sunnyadn/qwen3-4b-tz-genshift-C_s1` es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario sunnyadn para la competición White Circle Halo (pista de post-entrenamiento `ft-hf`). Resuelve una tarea muy concreta: dado un conjunto de participantes con sus husos horarios IANA, horarios laborales y días laborables, devolver directamente en JSON el primer hueco de reunión que encaje para todos, o indicar que no existe ninguno. El adaptador se entrenó con 2.000 ejemplos del generador C del dataset `sunnyadn/tz-meeting-genshift` con semilla 1.

El interés del artefacto no reside en su rendimiento absoluto, sino en su valor metodológico: forma parte de un estudio sobre el sesgo de generador (*generator shift*), que demuestra que las ganancias medidas sobre los ítems del propio generador de entrenamiento sobrestiman las ganancias sobre ítems de otros generadores. El adaptador fue reentrenado con el `train.sh` de la submission en Modal (una H100) porque el clúster con los pesos originales no era accesible en el momento del envío; misma data, hiperparámetros y semilla, pero no es idéntico bit a bit.

Se trata de un adaptador PEFT de aproximadamente 0,1 GB, con licencia Apache 2.0, que no reemplaza al modelo base sino que se carga sobre él. No es un modelo de propósito general: es un especialista de una sola tarea con formato de salida fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer decoder-only (Qwen3-4B-Instruct-2507) |
| Parametros totales | no disponible (adaptador de ~0,1 GB; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 acoplado a Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con Halo 1.3.0 sobre 2.000 ítems del generador C del dataset `sunnyadn/tz-meeting-genshift`, con semilla de entrenamiento 1. La tarea es de respuesta directa en JSON: calcular el primer hueco de reunión compatible con las horas y días laborables de todos los participantes en sus respectivos husos IANA, o determinar que no existe.

El adaptador se reentrenó en Modal con una H100 usando el `train.sh` de la submission, con los mismos datos, hiperparámetros y semilla que la ejecución original, pero no es bit-idéntico a ella. El estudio asociado se centra en el *generator shift*: mide cuánto de la mejora observada en los ítems del generador de entrenamiento se transfiere a ítems de otros generadores. No se documentan en la información disponible detalles sobre composición del dataset, número de tokens, RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Generación de respuestas estructuradas en JSON para una tarea concreta de planificación horaria entre husos IANA.
- Cálculo de intersección de horarios laborales y días laborables entre múltiples participantes.
- Detección de inexistencia de hueco compatible (la mayor parte de la ganancia reportada proviene de reconocer correctamente que no hay slot).
- Razonamiento multi-paso acotado a la resolución del problema de scheduling.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking propias del adaptador; el base Qwen3-4B-Instruct-2507 las aporta, pero el autor reporta una regresión ligera en tool use tras el ajuste.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Planificación automática de reuniones entre equipos distribuidos: el adaptador recibe los husos IANA, horarios y días laborables de cada participante y devuelve en JSON el primer hueco válido, lo que permite integrarlo directamente en un backend de calendario.
- Automatización de agendas en herramientas de productividad: al devolver JSON estructurado, encaja en pipelines que crean eventos sin post-procesado complejo.
- Detección de conflictos insalvables: cuando no existe hueco, el modelo lo indica explícitamente, lo que permite al sistema proponer alternativas (por ejemplo, relajar horarios) en lugar de fallar silenciosamente.
- Evaluación de metodologías de post-entrenamiento: sirve como artefacto de referencia para estudiar el sesgo de generador en benchmarks sintéticos, replicando el protocolo con `eval.sh`.
- Investigación sobre especialización con LoRA: al ser un adaptador pequeño (rank 32, ~0,1 GB) sobre un base de 4B, es útil para experimentos de bajo coste sobre ajuste fino selectivo.
- Base para fine-tuning adicional en dominios de scheduling: el adaptador puede servir como punto de partida para tareas relacionadas (reserva de salas, turnos de guardia) con datos propios.
- Docencia y reproducción de experimentos: el repositorio incluye instrucciones de evaluación reproducibles dentro de la imagen Halo 1.3.0.

## Benchmarks y rendimiento

Resultados reportados por el autor (exact match, 500 ítems por conjunto, decodificación greedy):

| Conjunto de test | Modelo base | Este adaptador |
|---|---|---|
| A | 5 | 49 |
| B | 2 | 70 |
| C (generador propio de entrenamiento) | 258 | 385 |
| H (nunca usado en entrenamiento) | 8 | 45 |
| Total (4 conjuntos, de 2.000) | 273 | 549 |

Impacto en capacidades generales del base, según el autor: BFCL parallel −3,0; parallel-multiple −4,5; irrelevance −2,1 puntos; IFEval sin caída; MMLU de 76,8 a 76,7.

## Requisitos de hardware

- El adaptador pesa ~0,1 GB; el coste real de inferencia lo determina el base Qwen3-4B-Instruct-2507.
- VRAM estimada para el base en FP16: en torno a 8-9 GB; en cuantización de 4 bits, aproximadamente 2,5-3,5 GB (estimación orientativa, no reportada por el autor).
- GPU recomendadas: H100 (usada por el autor para el reentrenamiento); para inferencia, A100, L40S o RTX 4090 son suficientes para el base de 4B.
- Cabe en GPU de consumo: sí, el base de 4B en cuantización de 4 bits entra en tarjetas de 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4090).
- Opciones de despliegue: el autor documenta la evaluación dentro de la imagen Halo 1.3.0 con `eval.sh`; al ser PEFT, puede cargarse con transformers + peft, y el base admite vLLM, TGI, llama.cpp u Ollama (estos últimos requiriendo fusión o conversión del adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunnyadn/qwen3-4b-tz-genshift-C_s1 | LoRA r32 sobre 4B | no disponible | Especialista en scheduling con husos IANA | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Propósito general, instrucciones | apache-2.0 | Hugging Face |
| Adaptadores LoRA equivalentes de otros generadores del mismo estudio | no disponible | no disponible | Misma tarea, distinto generador de datos | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado para una única tarea y formato de salida; no debe usarse como modelo de propósito general.
- Sesgo de generador: las ganancias sobre el generador de entrenamiento (C: 258 → 385) sobrestiman las ganancias sobre otros generadores (A: 5 → 49; B: 2 → 70; H: 8 → 45), tal como documenta el propio autor.
- Regresión en tool use: BFCL parallel −3,0, parallel-multiple −4,5 e irrelevance −2,1 puntos respecto al base.
- Reproducibilidad parcial: el adaptador fue reentrenado y no es bit-idéntico al run original.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de scheduling, una salida JSON incorrecta puede producir reservas erróneas.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera del dominio de entrenamiento.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnyadn/qwen3-4b-tz-genshift-C_s1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/sunnyadn/tz-meeting-genshift
- Write-up del estudio: https://huggingface.co/spaces/sunnyadn/generator-shift-writeup
- Repositorio Halo (rama ft-genshift): https://github.com/sunnyadn/halo/tree/ft-genshift
