# rilixai/Qwen3.5-9B-harness-adapter-AppWorld-seed-step125

## Resumen

El modelo `rilixai/Qwen3.5-9B-harness-adapter-AppWorld-seed-step125` es un adaptador LoRA entrenado sobre el modelo base `Qwen/Qwen3.5-9B` (revision `c20223623576`) mediante GRPO con la librería TRL. Lo desarrolla el usuario rilixai en el contexto de un estudio comparativo sobre optimización de agentes publicado por Beaker, titulado "Does your agent really need RL?". El adaptador está diseñado específicamente para mejorar el comportamiento de un agente dentro de un harness fijo de AppWorld, un entorno de evaluación de agentes que interactúa con APIs de aplicaciones simuladas.

El problema que aborda es la mejora del rendimiento de un agente en tareas de uso de herramientas y APIs sin modificar el harness subyacente. El adaptador se entrena con recompensas que combinan crédito parcial con guardarraíles, de modo que el agente aprenda a completar objetivos sin provocar mutaciones excesivas del estado. Según la model card, el adaptador eleva la tasa de finalización de objetivos (TGC) en `test_normal` del 0,406 del modelo base al 0,749, y en `test_challenge` del 0,223 al 0,612, siempre dentro del mismo harness semilla.

El adaptador es ligero (0,3 GB en el repositorio) y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que demuestra que el ajuste por RL de un modelo dentro de un harness fijo puede competir con, e incluso superar en algunos escenarios, la optimización del propio harness, lo que tiene implicaciones directas para el diseño de sistemas de agentes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3.5-9B con proyecciones gated-DeltaNet |
| Parametros totales | no disponible (adaptador LoRA r=32 sobre modelo base de 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurada en entrenamiento y despliegue) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, con dropout 0, aplicado sobre las proyecciones de atención, MLP y gated-DeltaNet del modelo base Qwen3.5-9B. El entrenamiento utiliza `AsyncGRPOTrainer` de TRL 1.18.2 con un learning rate constante de 2e-5. Se emplean 8 intentos por tarea, 12 filas empaquetadas en tokens de hasta 65.536 tokens por paso de optimizador, con una staleness máxima de 3 y sincronización de pesos fusionada a vLLM 0.32.0 sobre 4 GPUs H200 (2 para entrenamiento, 2 para vLLM). Los grupos cuyos 8 intentos obtenían la misma puntuación se descartaban.

La función de recompensa por intento combina 0,8 × crédito parcial con puerta y 0,2 × éxito. El crédito parcial es la proporción de comprobaciones objetivo cumplidas multiplicada por la proporción de comprobaciones de guardarraíl mantenidas (por ejemplo, "no se modificaron otros registros"), de modo que no hacer nada puntúa 0 y la sobremutación no supera al progreso cuidadoso. El entrenamiento se realizó durante 125 pasos sobre las 90 tareas (30 escenarios) del split de entrenamiento de AppWorld, usando el split de desarrollo (57 tareas) para monitorizar. El checkpoint evaluado se fijó antes de ejecutar cualquier intento sobre test.

## Capacidades

- Uso de herramientas y APIs: el adaptador está especializado en la interacción con APIs de aplicaciones simuladas dentro del entorno AppWorld.
- Razonamiento multi-paso orientado a objetivos: entrenado para completar tareas que requieren secuencias de llamadas a herramientas con verificación de guardarraíles.
- Planificación con restricciones: la recompensa penaliza la sobremutación del estado, fomentando acciones precisas y conservadoras.
- Ejecución de agentes en harness fijo: el adaptador asume el harness semilla de AppWorld (commit `0c95472`, huella del código del agente `867067f2789a9b7c`).
- Modo de pensamiento: el entrenamiento y la evaluación usan etiquetas think desactivadas (`enable_thinking: false`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling genérico fuera de AppWorld: no disponible; el adaptador está entrenado y evaluado exclusivamente dentro de ese harness.

## Casos de uso

- Automatización de tareas sobre APIs de aplicaciones: el adaptador puede gestionar secuencias de llamadas a APIs simuladas para completar objetivos concretos, gracias a su entrenamiento específico en AppWorld con recompensas por crédito parcial y guardarraíles.
- Evaluación comparativa de estrategias de agentes: sirve como referencia de "RL only" frente a optimización de harness o combinaciones de ambas, útil para equipos que investigan dónde invertir esfuerzo en el diseño de agentes.
- Investigación en aprendizaje por refuerzo para agentes: el adaptador y su receta de entrenamiento (GRPO con recompensa gated) son reproducibles y sirven de base para experimentos con otros entornos y harness.
- Prototipado de agentes con restricciones de integridad: la función de recompensa que penaliza la sobremutación lo hace adecuado para escenarios donde los efectos secundarios sobre el estado deben minimizarse.
- Despliegue con vLLM y LoRA dinámico: puede servirse junto al modelo base mediante `--enable-lora` y `--max-lora-rank 32`, permitiendo comparar el adaptador con el modelo base en el mismo servidor.
- Benchmarking de agentes en entornos controlados: útil para medir la mejora atribuible exclusivamente al RL del modelo dentro de un harness fijo, con intervalos de confianza calculados por bootstrap sobre escenarios.

## Benchmarks y rendimiento

Resultados en los splits de test de AppWorld, 4 intentos por tarea a temperatura 0,8 y thinking desactivado. Pass es la tasa de finalización de objetivos de tarea (TGC) y SGC la de escenario, promediadas sobre los 4 intentos.

| Modelo | Harness | test_normal pass | test_normal SGC | test_challenge pass | test_challenge SGC |
|---|---|---|---|---|---|
| Baseline: Qwen3.5-9B | seed | 0,406 | 0,161 | 0,223 | 0,094 |
| RL only: seed-harness adapter, step 125 | seed | 0,749 | 0,540 | 0,612 | 0,397 |
| Harness only: Qwen3.5-9B | Beaker | 0,708 | 0,482 | 0,535 | 0,299 |
| Harness + RL: Beaker-harness adapter, step 125 | Beaker | 0,781 | 0,621 | 0,602 | 0,385 |

La tasa de éxito frente al modelo base en el mismo harness, emparejada por tarea con intervalos del 95 % por bootstrap sobre escenarios, es de +0,342 [+0,266, +0,418] en `test_normal` y +0,388 [+0,339, +0,438] en `test_challenge`. Estas cifras son medias sobre intentos muestreados, no ejecuciones únicas greedy, por lo que no son directamente comparables con la tabla de clasificación de AppWorld.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA ocupa 0,3 GB, pero requiere cargar el modelo base Qwen3.5-9B completo.
- GPUs recomendadas: el entrenamiento usó 4×H200 (2 para entrenamiento y 2 para vLLM). Para inferencia del modelo base de 9B se requiere una GPU con memoria suficiente para el modelo completo y el contexto de 65.536 tokens.
- Cabe en GPU de consumo: no disponible en la información proporcionada; depende de la cuantización del modelo base y de la longitud de contexto efectiva.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 32 --lora-modules harness-adapter=./adapter --max-model-len 65536`. El adaptador se sirve junto al modelo base `Qwen/Qwen3.5-9B`.
- Muestreo recomendado: temperatura 0,8, top_p 1,0, top_k desactivado, max_tokens 8192 y `chat_template_kwargs={"enable_thinking": false}`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Contexto | test_normal pass | test_challenge pass | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (RL only, seed harness) | Qwen3.5-9B + LoRA | 65.536 | 0,749 | 0,612 | apache-2.0 | Hugging Face |
| Qwen3.5-9B (baseline, seed harness) | Qwen3.5-9B | 65.536 | 0,406 | 0,223 | no disponible | Hugging Face |
| Beaker-harness adapter (harness + RL) | Qwen3.5-9B + LoRA | 65.536 | 0,781 | 0,602 | no disponible | Hugging Face |
| Qwen3.5-9B con harness Beaker (harness only) | Qwen3.5-9B | 65.536 | 0,708 | 0,535 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados solo son válidos dentro del harness semilla concreto (commit `0c95472`, huella `867067f2789a9b7c`); fuera de ese harness el rendimiento puede degradarse de forma significativa.
- Las métricas son medias sobre intentos muestreados a temperatura 0,8, no ejecuciones greedy únicas, por lo que no son directamente comparables con la tabla de clasificación de AppWorld.
- El adaptador está entrenado y evaluado exclusivamente en AppWorld; no hay evidencia publicada de su comportamiento en otros entornos de agentes o tool calling genérico.
- Riesgo de alucinación: no evaluado ni documentado en la información proporcionada.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; el adaptador hereda las capacidades del modelo base, pero no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El checkpoint evaluado se fijó antes de ejecutar los tests, pero el adaptador es el resultado de un único run de RL con 125 pasos; no se documenta variabilidad entre semillas.
- El adaptador requiere cargar el modelo base completo; el repositorio de 0,3 GB solo contiene los pesos LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/rilixai/Qwen3.5-9B-harness-adapter-AppWorld-seed-step125
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog "Does your agent really need RL?": https://www.withbeaker.ai/blog/do-you-really-need-rl
- Blog sobre harness adapters: https://huggingface.co/blog/harness-adapters-at-scale
- Beaker: https://www.withbeaker.ai
- Repositorio beaker-cookbook (rama appworld-harness-adapters, commit 0c95472): https://github.com/rilixai/beaker-cookbook/tree/appworld-harness-adapters/appworld
- AppWorld: https://appworld.dev
