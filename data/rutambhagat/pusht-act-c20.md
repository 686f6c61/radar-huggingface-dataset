# RutamBhagat/pusht-act-c20

## Resumen

pusht-act-c20 es una política de robótica basada en Action Chunking with Transformers (ACT), entrenada mediante aprendizaje por imitación sobre el conjunto de datos lerobot/pusht. Lo desarrolla RutamBhagat y se publica como checkpoint de LeRobot v0.7.1 (act_c20_a8_noaug, paso 50.000), orientado a resolver la tarea PushT: manipular un bloque en forma de T para alinearlo con una zona objetivo mediante un empujador.

El modelo cuenta con 51.578.498 parámetros y ocupa 0,2 GB en el repositorio, con pesos en formato safetensors y una ventana de acción de tipo chunk (chunk_size=20, n_action_steps=8). Es relevante por proponer un punto de referencia reproducible y evaluado a 50 semillas en gym_pusht/PushT-v0, con métricas de éxito y latencia, útil para investigar y comparar políticas de imitación en robótica de bajo coste.

No se han publicado datos sobre arquitectura detallada, cuantizaciones, idiomas, licencia ni formato GGUF en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT) |
| Parametros totales | 51.578.498 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot (v0.7.1) |
| Tarea | robotics (imitation-learning, pushT) |
| Chunk de acciones | chunk_size=20, n_action_steps=8 |
| Dataset de entrenamiento | lerobot/pusht |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking with Transformers), una política de imitación que predice bloques de acciones futuras (chunks) en lugar de una única acción por paso. En este checkpoint, el chunk tiene 20 acciones y se ejecutan 8 por consulta (n_action_steps=8), lo que reduce el número de inferencias necesarias durante la ejecución.

El entrenamiento se realizó sobre lerobot/pusht con batch_size=32, 60.000 pasos, lr=5e-5 y lr_backbone=1e-5, sin transformaciones de imagen. La selección del checkpoint (paso 050000) se hizo con semillas de validación disjuntas (1000..1009). No se especifica el número total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones motoras para control robótico en la tarea PushT (agente plano empujando un bloque en T).
- Aprendizaje por imitación a partir de demostraciones del dataset lerobot/pusht.
- Predicción de chunks de acciones (hasta 20 pasos, 8 ejecutados por consulta).
- Inferencia de baja latencia (2,63 ms p50 en RTX 5080).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Benchmark reproducible de políticas de imitación: ejecutar el checkpoint sobre las 50 semillas del benchmark para comparar con otras políticas ACT o difusoras en PushT.
- Investigación en chunking de acciones: analizar el efecto de chunk_size y n_action_steps sobre la tasa de éxito y la latencia.
- Evaluación de latencia y despliegue: medir la latencia p50/p95 y el rendimiento amortizado por paso en GPU consumer.
- Reproducción de experimentos: reentrenar ACT sobre lerobot/pusht con los mismos hiperparámetros para validar resultados del benchmark.
- Prototipado en robótica de bajo coste: servir el modelo con LeRobot como punto de partida para tareas de empuje en simulador.
- Educación y docencia: usar un caso sencillo de control continuo para ilustrar aprendizaje por imitación con transformers.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Clean Success Rate (50 semillas) | 44,0% [31,2%, 57,7%] IC 95% Wilson |
| Avg Max Reward | 0,8185 (77,8% cobertura media) |
| Near-Miss Rate (>=0.85) | 28,0% |
| Latencia por consulta de chunk (RTX 5080) | 2,63 ms p50 / 2,74 ms p95 |
| Latencia amortizada por paso | 0,69 ms |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; 51,6M de parámetros en FP32 requieren aproximadamente ~0,2 GB de pesos, aunque no se indica el requisito exacto.
- GPU recomendadas: no disponible; se midió latencia en RTX 5080.
- GPU consumer: cabe razonablemente por tamaño de parámetros, pero no está confirmado.
- Opciones de despliegue: LeRobot (librería declarada). No se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,63 ms p50 y 2,74 ms p95 por chunk en RTX 5080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pusht-act-c20 | 51.578.498 | no disponible | 44,0% éxito en PushT | no disponible | Hub, LeRobot |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licence no disponible: no se puede asumir uso comercial.
- Solo se ha evaluado en PushT (gym_pusht/PushT-v0); el rendimiento fuera de esa tarea no está documentado.
- Tasa de éxito del 44,0% con intervalo de confianza amplio [31,2%; 57,7%], lo que indica alta variabilidad entre semillas.
- 28,0% de near-miss, lo que sugiere que parte de los fallos son cercanos al éxito pero no lo completan.
- Sin información sobre sesgos, alucinación o limitaciones multilingües (no es un modelo de lenguaje).
- No se especifica número de tokens de entrenamiento ni composición del dataset más allá de lerobot/pusht.
- El checkpoint es específico de una tarea y un entorno; probablemente no generaliza a otras tareas robóticas.

## Enlaces

- Hugging Face: https://huggingface.co/RutamBhagat/pusht-act-c20
- Dataset: https://huggingface.co/datasets/lerobot/pusht
- Repositorio benchmark: https://github.com/RutamBhagat/pusht-imitation-bench
