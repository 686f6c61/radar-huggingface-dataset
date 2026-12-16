# TurboFreeze/inkling-2-mini-lookup-sft

## Resumen

Inkling 2 Mini lookup SFT es un adaptador LoRA (PEFT) publicado por el usuario TurboFreeze sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador se ha entrenado mediante supervisión fina (SFT) con el framework Halo sobre un conjunto de datos sintético de búsqueda multi-salto (`TurboFreeze/inkling-multihop-lookup`), y funciona como punto de partida (warm start) para un adaptador posterior entrenado con GRPO.

El modelo resuelve una tarea muy concreta: la evaluación de búsqueda multi-salto, puntuando el siguiente token tras un prefijo `Answer:` con el esfuerzo de razonamiento a cero. Se trata de un checkpoint del paso 125, empaquetado como adaptador LoRA que debe cargarse sobre una revisión específica del modelo base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`).

Su relevancia es acotada pero clara: es un artefacto de competición (White Circle Halo competition, pista ft-inkling) que documenta una metodología reproducible de SFT + GRPO sobre tareas de lookup sintético. No es un modelo generalista, sino un adaptador especializado y de tamaño mínimo (repo de 0.0 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parámetros totales | No disponible (adaptador LoRA; el repo ocupa 0.0 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantización | No disponible (formato safetensors del adaptador; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA (Low-Rank Adaptation) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, cargado a través de la librería `peft`. El entrenamiento se realizó con el framework Halo en modalidad de supervisión fina (SFT) sobre el dataset sintético `TurboFreeze/inkling-multihop-lookup`, diseñado para tareas de búsqueda multi-salto. El checkpoint publicado corresponde al paso 125.

La metodología forma parte de la competición White Circle Halo (pista ft-inkling), donde este adaptador actúa como warm start para un checkpoint posterior afinado con GRPO (Group Relative Policy Optimization). La evaluación se realiza puntuando el siguiente token tras un prefijo `Answer:` con el esfuerzo de razonamiento configurado a cero, lo que sugiere una tarea de recuperación exacta de respuestas en cadenas de lookup. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni hiperparámetros del LoRA.

## Capacidades

- Búsqueda multi-salto sobre datos sintéticos: el adaptador está especializado en resolver cadenas de lookup encadenadas.
- Evaluación de siguiente token tras prefijo `Answer:` con esfuerzo de razonamiento cero.
- Punto de partida para entrenamiento con GRPO (warm start).
- Capacidades generales heredadas del modelo base `thinkingmachines/Inkling-2-Mini`: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (más allá de la tarea específica de multi-hop lookup).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en búsqueda multi-salto: el adaptador sirve como referencia reproducible para estudiar cómo el SFT sobre datos sintéticos de lookup mejora la recuperación encadenada antes de aplicar RL (GRPO).
- Reproducción de experimentos de la competición White Circle Halo: permite replicar el checkpoint del paso 125 y continuar el entrenamiento GRPO desde ese punto.
- Evaluación de pipelines de reasoning con esfuerzo cero: útil para medir el rendimiento del modelo base en tareas de respuesta directa sin cadena de pensamiento explícita.
- Baseline para comparativas de adaptadores LoRA: al ser un adaptador pequeño y con licencia Apache 2.0, sirve como punto de comparación frente a otros métodos de fine-tuning (full fine-tuning, otros rangos LoRA).
- Estudio de sobreajuste en datasets sintéticos: el dataset de multi-hop lookup permite analizar cómo el adaptador generaliza o memoriza cadenas de recuperación.
- Integración en pipelines de evaluación de modelos pequeños: combinado con el modelo base `Inkling-2-Mini`, puede desplegarse en entornos con recursos limitados para tareas de recuperación estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un adaptador LoRA sobre `Inkling-2-Mini`, los requisitos vienen determinados por el modelo base, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base).
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`, usando el processor del modelo base. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para búsqueda multi-salto sobre modelos pequeños).

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en la tarea de búsqueda multi-salto sintética; no debe esperarse un comportamiento generalista.
- Requiere cargarse sobre la revisión exacta del modelo base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); otras revisiones pueden producir resultados incorrectos.
- La evaluación se define con el esfuerzo de razonamiento a cero y un prefijo `Answer:`; variaciones en el formato de prompt pueden degradar el rendimiento.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben verificarse.
- El repo ocupa 0.0 GB y tiene 39 descargas y 0 likes; es un artefacto de competición con validación comunitaria limitada.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TurboFreeze/inkling-2-mini-lookup-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/TurboFreeze/inkling-multihop-lookup
- Write-up de la competición: https://huggingface.co/spaces/TurboFreeze/inkling-lookup-space
