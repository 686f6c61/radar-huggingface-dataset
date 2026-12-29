# Sposborn/llm-course-ch11-smollm2-sft-lora

## Resumen

`Sposborn/llm-course-ch11-smollm2-sft-lora` es un ajuste supervisado (SFT) con LoRA del modelo `HuggingFaceTB/SmolLM2-135M-Instruct`, publicado por el usuario Sposborn como material del capitulo 11 de un curso de LLM. El modelo parte de la familia SmolLM2 de Hugging Face, disenada para ejecucion en dispositivos con recursos muy limitados, y aplica un ajuste adicional sobre plantillas de chat ChatML antes de fusionar los adaptadores LoRA en los pesos finales para permitir inferencia autonoma.

El ajuste reduce la perplejidad de 103,02 a 33,371, lo que indica una adaptacion efectiva al formato conversacional y al corpus del curso. Al tratarse de un ejercicio educativo con la configuracion LoRA indicada (`r=8`, `lora_alpha=16`, `target_modules="all-linear"`), su interes principal es demostrar el flujo completo de SFT con `trl` y `transformers`. No es un modelo destinado a produccion ni cuenta con evaluaciones de benchmarks publicadas.

Es relevante ahora como ejemplo reproducible de fine-tuning ligero sobre un modelo base de 135 millones de parametros, una categoria de modelos que se ha popularizado para prototipado en local, pruebas de pipelines de entrenamiento y despliegue en CPU o GPU de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia SmolLM2), ajuste LoRA fusionado |
| Parametros totales | no disponible (modelo base SmolLM2-135M-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo basado en `HuggingFaceTB/SmolLM2-135M-Instruct`. Sobre ese punto de partida se aplico un ajuste supervisado (SFT) con `SFTTrainer` de `trl` y LoRA con `r=8`, `lora_alpha=16` y `target_modules="all-linear"`. Los datos de entrenamiento se formatearon con plantillas de chat ChatML. Tras el entrenamiento, los adaptadores LoRA se fusionaron en los pesos del modelo base para obtener un checkpoint autonomo listo para inferencia con `transformers`.

La metrica reportada por el autor es la perplejidad: 103,02 antes del SFT y 33,371 despues. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles.
- Conversacion multi-turno en formato ChatML (etiquetas de rol de ChatML, no etiquetas think).
- Razonamiento basico y respuesta a instrucciones heredadas de la version Instruct del modelo base.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; las capacidades de un modelo de 135 millones de parametros en este ambito son muy limitadas.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Practicas de fine-tuning con `trl` y LoRA: el checkpoint sirve como referencia reproducible en talleres y cursos para comparar la perplejidad antes y despues del SFT con plantillas ChatML.
- Prototipado de chatbots conversacionales en local: el formato ChatML y el tamano reducido permiten iterar rapidamente sobre dialogos de prueba en equipos sin GPU dedicada.
- Pruebas de integracion de pipelines de inferencia: al cargarse con `transformers` y exponerse con `text-generation-inference` (tag `endpoints_compatible`), es util para validar endpoints, plantillas de chat y flujos de despliegue antes de migrar a modelos mayores.
- Generacion de texto en dispositivos de borde o entornos con memoria limitada: al proceder de un modelo de 135 millones de parametros, es viable en CPU o en GPUs de consumo para demos y aplicaciones de bajo trafico.
- Evaluacion de tecnicas de adaptacion eficiente de parametros: la configuracion LoRA publicada (`r=8`, `alpha=16`, `all-linear`) permite reproducir y comparar variantes de rango y modulos objetivo.
- Generacion de datos sinteticos a pequena escala en ingles: util en tareas de aumento de datos para clasificadores o para generar borradores de dialogos que luego se revisan manualmente.

## Benchmarks y rendimiento

| Metrica | Antes del SFT | Despues del SFT |
|---|---|---|
| Perplejidad | 103,02 | 33,371 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Al derivar de un modelo de 135 millones de parametros, el checkpoint en safetensors ocupa aproximadamente 0,5 GB (tamano del repo), por lo que la inferencia en FP32 o FP16 cabe en cualquier GPU moderna y en memoria de sistema para CPU.
- GPUs recomendadas: cualquier GPU de consumo es suficiente; no se publican mediciones especificas. Modelos como RTX 3060, RTX 4090, A100 o H100 estarian sobredimensionados para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag `endpoints_compatible`), y en funcion del soporte de `llama.cpp`/Ollama para la arquitectura SmolLM2, aunque esto no se garantiza en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado del ajuste |
|---|---|---|---|---|
| `Sposborn/llm-course-ch11-smollm2-sft-lora` | 135M (base) | no disponible | apache-2.0 | SFT + LoRA fusionado, perplejidad 33,371 |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135M | no disponible | apache-2.0 | Modelo base Instruct original |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360M | no disponible | apache-2.0 | Version mayor del mismo modelo base como referencia de escalado |
| Otros checkpoints de cursos similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de 135M parametros: capacidad de razonamiento, generacion de codigo y adherencia a instrucciones muy limitada en comparacion con modelos de mayor tamano.
- Solo ingles: no hay evidencia de capacidades multilingues.
- Sin benchmarks publicados: no existe evaluacion objetiva de calidad mas alla de la perplejidad reportada.
- Perplejidad reportada por el autor en un dataset de curso, no necesariamente representativa de cargas reales de produccion.
- Riesgo de alucinacion alto por el tamano reducido del modelo y la ausencia de alineamiento adicional (RLHF/DPO) documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Checkpoint educativo con 0 descargas y 0 likes: no ha sido validado por la comunidad; debe considerarse experimental.
- No se documenta la longitud de contexto real maxima ni las plantillas exactas de chat, lo que puede provocar inconsistencias en integrands que esperen otro formato.
- El repositorio ocupa 0,5 GB: verificar la consistencia de los pesos antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Sposborn/llm-course-ch11-smollm2-sft-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
