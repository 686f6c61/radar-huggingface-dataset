# rilixai/Qwen3.5-9B-harness-adapter-AppWorld-Beaker-step125

## Resumen

Qwen3.5-9B harness adapter (AppWorld, Beaker harness, step 125) es un adaptador LoRA entrenado por el usuario rilixai sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (0,3 GB en el repositorio) que modifica el comportamiento del modelo base para mejorar su desempeño como agente en el entorno AppWorld, un benchmark de tareas de agente con APIs y aplicaciones simuladas.

El adaptador se entrena con GRPO (Group Relative Policy Optimization) mediante TRL, dentro de un harness concreto (Beaker) y sobre las 90 tareas del split de entrenamiento de AppWorld. La motivación del autor es comparar la optimización del harness frente al aprendizaje por refuerzo del modelo dentro de un harness fijo, y este checkpoint es el resultado final de la configuración "Harness + RL" de su estudio.

Es relevante porque demuestra una mejora medible en la tasa de finalización de objetivos de agente (TGC) sobre el modelo base en el mismo harness: +0,073 en test_normal y +0,067 en test_challenge, con intervalos de confianza del 95 % que no cruzan cero. El adaptador está pensado para servirse con vLLM junto al modelo base y ejecutarse con el harness específico del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B con proyecciones gated-DeltaNet |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (max_model_len en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, r=32, alpha=64) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64, sin dropout, aplicado sobre las proyecciones de atención, MLP y gated-DeltaNet del modelo base Qwen3.5-9B (revisión c20223623576). El entrenamiento usa TRL 1.18.2 con `AsyncGRPOTrainer`, 8 intentos por tarea, 12 filas empaquetadas en tokens de hasta 65.536 tokens por paso de optimizador, staleness máximo de 3 y sincronización de pesos fusionados a vLLM 0.32.0 sobre 4 GPU H200 (2 para entrenamiento, 2 para vLLM). La tasa de aprendizaje es 2e-5 constante y se ejecutaron 125 pasos sobre las 90 tareas (30 escenarios) del split de entrenamiento de AppWorld.

La función de recompensa combina 0,8 × crédito parcial con compuerta + 0,2 × pass. El crédito parcial es la proporción de comprobaciones objetivo cumplidas multiplicada por la proporción de comprobaciones de salvaguarda mantenidas, de modo que no hacer nada puntúa 0 y la sobremodificación no supera a un progreso cuidadoso. Los grupos cuyos 8 intentos puntuaron igual se descartaron. El split de desarrollo (57 tareas) se usó para monitorizar el entrenamiento y el checkpoint evaluado se fijó antes de ejecutar cualquier intento de test.

## Capacidades

- Ejecución de tareas de agente en entornos con APIs y aplicaciones simuladas (AppWorld).
- Uso de herramientas (tool calling) dentro del harness del autor.
- Razonamiento multi-paso orientado a la finalización de objetivos de escenario.
- Planificación con salvaguardas: el entrenamiento penaliza la sobremodificación de registros.
- Modo sin thinking (el autor indica `enable_thinking: false` en la decodificación de referencia).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Automatización de flujos de trabajo sobre APIs de negocio: el adaptador puede ejecutar tareas multi-paso sobre aplicaciones simuladas tipo AppWorld, encadenando llamadas a herramientas con verificación de objetivos parciales.
- Investigación en aprendizaje por refuerzo para agentes: sirve como referencia reproducible de un adaptador GRPO entrenado sobre un harness fijo, útil para comparar harness optimization frente a RL del modelo.
- Evaluación de agentes en entornos controlados: permite medir la tasa de finalización de objetivos (TGC) y de escenario (SGC) sobre los splits test_normal y test_challenge de AppWorld.
- Prototipado de asistentes que operan sobre CRUD de aplicaciones: el entrenamiento con salvaguardas reduce el riesgo de modificaciones no deseadas en registros, adecuado para tareas donde la integridad de datos importa.
- Benchmarking interno de pipelines de agente: al servirse con vLLM y un LoRA con nombre propio, se puede comparar el rendimiento del adaptador frente al modelo base en el mismo harness.
- Estudio de estabilidad del entrenamiento: el checkpoint final (paso 125, reanudado desde el 75) documenta la evolución del RL en tareas de agente y puede usarse como punto de partida para ajustes posteriores.

## Benchmarks y rendimiento

Resultados del autor en los splits de test de AppWorld, 4 intentos por tarea, temperatura 0,8, thinking desactivado. Pass es la tasa de finalización de objetivos de tarea (TGC) y SGC la de escenario, promediadas sobre los 4 intentos.

| Modelo | Harness | test_normal pass | test_normal SGC | test_challenge pass | test_challenge SGC |
|---|---|---|---|---|---|
| Baseline: Qwen3.5-9B | seed | 0,406 | 0,161 | 0,223 | 0,094 |
| RL only: seed-harness adapter, step 125 | seed | 0,749 | 0,540 | 0,612 | 0,397 |
| Harness only: Qwen3.5-9B | Beaker | 0,708 | 0,482 | 0,535 | 0,299 |
| Harness + RL: Beaker-harness adapter, step 125 | Beaker | 0,781 | 0,621 | 0,602 | 0,385 |

Mejora frente al modelo base en el mismo harness, emparejada por tarea con intervalos del 95 % por bootstrap sobre escenarios: test_normal +0,073 [+0,036, +0,113]; test_challenge +0,067 [+0,040, +0,095]. El autor advierte que son medias sobre intentos muestreados, no ejecuciones greedy únicas, por lo que no son directamente comparables con la tabla de clasificación de AppWorld.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; requiere cargar el modelo base Qwen3.5-9B completo para inferencia.
- Entrenamiento realizado en 4 GPU H200 (2 para entrenamiento con TRL y 2 para vLLM 0.32.0).
- VRAM estimada para inferencia: depende de la cuantización del modelo base de 9B; no disponible un valor concreto en la información proporcionada.
- GPU recomendadas: el autor no especifica requisitos mínimos de inferencia; el entrenamiento usó H200.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules harness-adapter=./adapter --max-model-len 65536`.
- Parámetros de muestreo de referencia: temperatura 0,8, top_p 1,0, top_k desactivado, max_tokens 8192, `enable_thinking: false`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | test_normal pass | test_challenge pass | Licencia |
|---|---|---|---|---|---|
| Este adaptador (Harness + RL, Beaker) | LoRA sobre Qwen3.5-9B | 65.536 | 0,781 | 0,602 | Apache 2.0 |
| RL only: seed-harness adapter, step 125 | LoRA sobre Qwen3.5-9B | no disponible | 0,749 | 0,612 | no disponible |
| Harness only: Qwen3.5-9B | Modelo base con harness Beaker | 65.536 | 0,708 | 0,535 | Apache 2.0 (modelo base) |
| Baseline: Qwen3.5-9B | Modelo base con harness seed | 65.536 | 0,406 | 0,223 | Apache 2.0 |

La comparativa se limita a las variantes del propio estudio del autor, ya que no se proporcionan datos de otros adaptadores o modelos de agente comparables.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado dentro de un harness concreto (rama `appworld-arm-c-run2` de beaker-cookbook, aún no pública); los resultados solo son válidos para ese harness.
- No es un modelo autónomo: requiere el modelo base Qwen3.5-9B y el harness específico para reproducir los resultados.
- Los resultados son medias sobre intentos muestreados a temperatura 0,8 y no son comparables directamente con la tabla de clasificación de AppWorld.
- El modo de referencia usa thinking desactivado; no se documenta el comportamiento con thinking activado.
- Idiomas soportados no documentados; el entrenamiento se centra en tareas de AppWorld, probablemente en inglés.
- Riesgo de alucinación y sesgos: no documentados por el autor.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base Qwen3.5-9B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa independiente.
- El harness de evaluación no es público, lo que limita la reproducibilidad completa de las cifras.

## Enlaces

- Hugging Face: https://huggingface.co/rilixai/Qwen3.5-9B-harness-adapter-AppWorld-Beaker-step125
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog del autor "Does your agent really need RL?": https://www.withbeaker.ai/blog/do-you-really-need-rl
- Beaker: https://www.withbeaker.ai
- Blog "harness adapters at scale": https://huggingface.co/blog/harness-adapters-at-scale
- Repositorio del harness (no público): https://github.com/rilixai/beaker-cookbook
- AppWorld: https://appworld.dev
