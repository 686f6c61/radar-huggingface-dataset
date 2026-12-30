# Skelletunes/draw-seven-qwen3-4b

## Resumen

draw-seven-qwen3-4b es un ajuste fino de Qwen/Qwen3-4B publicado por el usuario Skelletunes para alimentar [draw-seven](https://github.com/AidanPlayfair/draw-seven), un simulador goldfish de Magic: The Gathering. El modelo traduce el texto de una carta al formato de efectos propietario del simulador (definido en `docs/CARD_SCHEMA.md`) y analiza mazos de Commander: bracket, líneas de victoria, velocidad estimada de la partida, recuento de roles frente al bracket y recomendaciones.

El problema que resuelve es la conversión de lenguaje natural de cartas de MTG a una representación estructurada JSON que el simulador pueda ejecutar. Sin ese paso, el simulador no puede evaluar automáticamente mazos nuevos. El modelo se apoya en la ventana de contexto y las capacidades de generación estructurada de Qwen3-4B, y se ha entrenado con objetivos verificados a mano o por el propio simulador.

El modelo es relevante dentro de un nicho muy concreto (herramientas de análisis de Magic: The Gathering) y se publica bajo licencia Apache 2.0. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de ajuste (RLHF/DPO o SFT). El contenido relacionado con Magic: The Gathering se ampara en la Wizards of the Coast Fan Content Policy, sin aprobación ni respaldo de Wizards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B; no se detalla la arquitectura interna en la model card) |
| Parametros totales | No disponible (el nombre del modelo sugiere ~4B, pero no se confirma en la información proporcionada) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (model card en inglés; no se detalla el conjunto de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (según los tags del repositorio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de Qwen/Qwen3-4B según los tags `base_model:Qwen/Qwen3-4B` y `base_model:finetune:Qwen/Qwen3-4B`. No se documenta el tipo de ajuste (SFT, LoRA, full fine-tuning), el número de pasos ni los hiperparámetros. Tampoco se detalla si hubo RLHF o DPO.

Los objetivos de entrenamiento fueron verificados manualmente o mediante el propio simulador draw-seven. Las tareas de entrenamiento cubren dos dominios: la conversión de cartas al esquema de efectos del simulador (campos como `counters`, `tokens`, `gear`, `etb_counters`, `pump`, `anthem`, entre otros) y el análisis de mazos Commander (bracket, líneas de victoria, velocidad en el turno 8). El repositorio ocupa 8,3 GB.

## Capacidades

- Generación de texto y generación estructurada en JSON conforme al esquema de efectos del simulador draw-seven.
- Conversión de cartas de Magic: The Gathering a la representación interna del simulador (campos como `counters`, `tokens`, `gear`, `pump`, `anthem`, `etb_drain`, `death_drain`, etc.).
- Análisis de mazos de Commander: clasificación de bracket, detección de líneas de victoria, recuento de roles frente al bracket y estimación de velocidad de la partida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo se orienta a tareas de transformación y análisis.
- Capacidades multilingües: no disponibles explícitamente.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Conversión automática de cartas a formato de simulador: dado el texto de una carta de MTG, el modelo genera el JSON de efectos que draw-seven espera. Es el caso de uso principal y el que motivó el ajuste fino.
- Clasificación de bracket en Commander: el modelo analiza una lista de mazo y determina el bracket (el benchmark reporta `bracket_accuracy` de 0,63 frente a 0,21 del Qwen3-4B base), lo que ayuda a validar si un mazo cae dentro del nivel previsto.
- Detección de líneas de victoria: identifica combinaciones de cartas que permiten ganar y las devuelve como estructuras analizables (el benchmark reporta `win_line_recall` de 0,568 frente a 0,342 del base).
- Estimación de velocidad de partida: predice cuándo el mazo suele cerrar la partida (error medio en el turno 8 de 0,118 frente a 0,22 del base), útil para ajustar el ritmo de un mazo en pruebas internas.
- Recuento de roles frente al bracket: el modelo analiza cuántas cartas de interacción, aceleración, robo, etc. tiene un mazo y lo compara con los requisitos del bracket asignado para emitir recomendaciones.
- Asesoramiento constructivo en construcción de mazos: combinando los recuentos de roles y la velocidad estimada, el modelo puede sugerir ajustes concretos a un mazo Commander.
- Integración en pipelines de CI/CD de una herramienta de MTG: el simulador draw-seven puede invocar el modelo para procesar cartas nuevas o mazos aportados por usuarios y validar automáticamente el resultado.

## Benchmarks y rendimiento

Datos de la model card del autor sobre cartas y mazos en held-out:

| Tarea | Metrica | Text readers | Stock Qwen3-4B | Fine-tuned |
|---|---|---|---|---|
| card | f1 | 0,0 | 0,011 | 0,275 |
| card | matters_accuracy | 0,691 | 0,382 | 0,636 |
| card | parsed | 1,0 | 0,673 | 1,0 |
| card | precision | 0,0 | 0,006 | 0,25 |
| card | recall | 0,0 | 0,056 | 0,306 |
| deck | bracket_accuracy | – | 0,21 | 0,63 |
| deck | bracket_calls | – | 0,091 | 0,635 |
| deck | parsed | – | 0,98 | 1,0 |
| deck | turn8_error | – | 0,22 | 0,118 |
| deck | win_line_recall | – | 0,342 | 0,568 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 8,3 GB en safetensors, pero no se detalla el tamaño en parámetros ni la cuantización recomendada; no es posible inferir VRAM con rigor a partir de esos datos.
- GPU recomendadas: no disponible.
- Si cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo basado en Qwen3-4B con pesos safetensors, en principio sería compatible con los runners habituales de la familia Qwen3, pero no se confirma en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| draw-seven-qwen3-4b | No disponible (base Qwen3-4B) | No disponible | Ver tabla de benchmarks específicos de MTG | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | ~4B (según nombre, no confirmado en la información) | No disponible | Menor en las tareas de MTG evaluadas (ver tabla) | Apache 2.0 | Hugging Face |
| Modelos "text readers" (referencia del benchmark) | No disponible | No disponible | `card` parsed 1,0, f1 0,0; resto no disponible | No disponible | No disponible |

No hay modelos comparables documentados en la información proporcionada más allá del propio Qwen3-4B base y la referencia "text readers" del benchmark del autor.

## Limitaciones y advertencias

- Los benchmarks son específicos del dominio MTG y del simulador draw-seven; no dicen nada sobre el rendimiento general del modelo en otras tareas.
- La precisión en extracción de cartas es limitada: `card` precision 0,25 y recall 0,306 en held-out, con `matters_accuracy` de 0,636; el modelo acierta al parsear (1,0) pero no siempre extrae los campos correctos.
- El análisis de mazos es aproximado: `bracket_accuracy` 0,63 y `win_line_recall` 0,568; no debe usarse como veredicto definitivo sin revisión humana.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; se aplican los riesgos habituales de un modelo de 4B ajustado en un dominio estrecho.
- No se documentan limitaciones de idioma ni de contexto.
- Licencia Apache 2.0 para el modelo; el contenido de Magic: The Gathering está amparado en la Wizards of the Coast Fan Content Policy y el proyecto no está aprobado ni respaldado por Wizards of the Coast. Para uso comercial con contenido de MTG deben revisarse las condiciones de dicha política.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- La información sobre arquitectura, contexto, cuantizaciones e idiomas no está publicada; quien lo vaya a desplegar debería verificar esos datos a partir del modelo base o del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Skelletunes/draw-seven-qwen3-4b
- Repositorio draw-seven: https://github.com/AidanPlayfair/draw-seven
- Esquema de cartas del simulador: `docs/CARD_SCHEMA.md` (ruta dentro del repositorio draw-seven)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
