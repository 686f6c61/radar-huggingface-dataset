# xdannys9/Qwen3.5-9B-pi-codemode-adapted

## Resumen

Qwen3.5-9B-pi-codemode-adapted es un conjunto de adaptadores LoRA publicado por el usuario xdannys9 sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un adaptador de tipo PEFT (LoRA con r=32 y alpha=64) entrenado con TRL `AsyncGRPOTrainer` y OpenEnv 0.7.0 para adaptar el modelo base al modo "Codemode" de Pi, un arnés de ejecución que compone llamadas a herramientas (`read`, `write`, `edit`, `bash`) dentro de un único turno de JavaScript ejecutado en QuickJS.

El problema que aborda es la transferencia de tareas en entornos de agentes: el modelo base no sigue de forma fiable el protocolo de composición de herramientas en un solo script JavaScript, y durante el entrenamiento con RL la política tiende a escapar del modo estricto invocando herramientas directas no declaradas. El autor documenta tres etapas (v1 sin restricciones, v2 con una puerta de profundidad de ejecución de 13 líneas y v3 adaptada a repositorios) y evalúa 398 rollouts (396 verificados) sobre cuatro benchmarks: Traj2Envs, Terminal-Bench 2.1, SWE-smith oauthlib y SWE-bench Verified Easy.

Es relevante ahora porque cuantifica empíricamente la transferencia de recompensa entre el entrenamiento y benchmarks fuera de distribución, y porque documenta un resultado negativo concreto (omisión de `return` antes de `await tools.read/bash(...)` al inspeccionar repositorios desconocidos) que corrige en la etapa v3. El repositorio ocupa 2,1 GB e incluye el adaptador raíz y los checkpoints de las tres etapas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5; r=32, alpha=64 |
| Parámetros totales | no disponible (adaptador; el modelo base Qwen3.5-9B tiene 9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó `max_model_len=16384` |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-9B mediante LoRA de rango 32 y alpha 64, usando el `AsyncGRPOTrainer` de TRL con el entorno OpenEnv 0.7.0. El objetivo es que el modelo componga llamadas a herramientas dentro de un único script JavaScript ejecutado en QuickJS (`await tools.read/write/edit/bash(...)`), en lugar de emitir llamadas directas a herramientas en el nivel superior del turno. El entrenamiento se organiza en tres etapas: v1 sin restricciones (12 pasos, 48 tareas de entrenamiento), v2 con una puerta de profundidad de ejecución (`depth === 0`) implementada en `extensions/strict-codemode.ts` y el guardián `pi-codemode-guard`, y v3 con warm-start desde v2/checkpoint-12 durante 12 pasos (17 min 48 s en 1× A100 de 80 GB en BF16, `lr=1.5e-5`, `max_model_len=16384`) sobre 14 tareas de SWE-smith oauthlib filtradas para tener cero solapamiento de líneas cambiadas con los 30 parches dorados de COMBINE30.

La innovación principal es el protocolo de Harness Adapters, que mide por separado la transferencia de recompensa de tarea y la transferencia de interfaz del arnés. La recompensa de v3 combina `has_script_output`, `loc_hit` y F2P con puerta de regresión. La etapa v2 reveló que las tareas de entrenamiento de Traj2Envs eran construcciones desde cero donde `await tools.write(...)` no devolvía valor, lo que provocó que la política omitiera `return` antes de `await tools.read/bash(...)`; v3 corrige esa brecha mediante el warm-start sobre tareas de repositorio real.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.5-9B.
- Composición de llamadas a herramientas en un único turno de JavaScript vía QuickJS (`await tools.read/write/edit/bash(...)`).
- Ejecución de scripts con llamadas anidadas (0,94 llamadas anidadas por script en la evaluación de SWE-bench Verified Easy).
- Inspección y localización de archivos en repositorios de código (66,7% de localización exacta de archivo en SWE-smith oauthlib con v3).
- Resolución de tareas de ingeniería de software (parches F2P) en entornos tipo SWE-bench y SWE-smith.
- Ejecución en terminal y tareas de modernización (Terminal-Bench 2.1, casos `cancel-async-tasks` y `cobol-modernization`).
- Soporte de tool calling bajo el protocolo estricto de Codemode con puerta de profundidad.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de resolución de incidencias en repositorios: el adaptador v3 permite inspeccionar un repositorio desconocido, localizar el archivo relevante y generar un parche, con 25,0% de resolución completa en SWE-bench Verified Easy-12 y 33,3% de localización exacta, lo que lo hace adecuado para triaje automatizado de issues con revisión humana posterior.
- Automatización de tareas de terminal: en Terminal-Bench 2.1 resolvió tareas como `cancel-async-tasks` y `cobol-modernization`, útil para pipelines de mantenimiento que requieren ejecutar comandos y verificar su salida dentro de un script controlado.
- Composición de herramientas en un solo turno: al agrupar `read`, `write`, `edit` y `bash` en un script JavaScript, reduce el número de turnos de agente y el coste de orquestación en flujos multi-paso.
- Entrenamiento e investigación en RL para agentes: sirve como referencia reproducible de AsyncGRPO con OpenEnv y del protocolo Harness Adapters, con checkpoints de las tres etapas para estudiar la transferencia de recompensa.
- Evaluación de arneses de agente: los 398 rollouts y las métricas de cuota de llamadas Codemode permiten comparar arneses (base sin restricciones, base con guardián, v1, v2, v3) sobre los mismos benchmarks.
- Corrección de parches con puerta de regresión: la recompensa de v3 incluye una puerta de regresión sobre F2P, útil en pipelines de CI que necesitan descartar parches que rompen tests existentes.
- Localización de archivos para revisión de código: el 66,7% de localización exacta en SWE-smith oauthlib permite usar el adaptador como primer filtro para asignar revisiones al archivo correcto.

## Benchmarks y rendimiento

| Benchmark | Modelo / etapa | Métrica | Resultado |
|---|---|---|---|
| Traj2Envs (n=10, held-out) | base | recompensa media | 0,000 |
| Traj2Envs (n=10, held-out) | v2 paso 0 → 4 → 8 → 12 | recompensa media | 0,000 → 0,044 → 0,074 → 0,144 |
| Traj2Envs (n=10) | v2 paso 0 → 4 → 8 → 12 | finalización de script QuickJS | 33,3% → 41,2% → 92,3% → 70,4% |
| Terminal-Bench 2.1 (n=12, E2B) | base → v1 paso 12 | tasa de resolución completa | 0,0% (0/12) → 16,7% (2/12) |
| SWE-smith oauthlib (n=30, local) | base → v1 paso 12 | recompensa F2P media | 0,287 → 0,313 |
| SWE-smith oauthlib (n=30) | base → v1 paso 12 | resolución completa | 10,0% (3/30) → 13,3% (4/30) |
| SWE-smith oauthlib (n=30) | base → v1 paso 12 | localización exacta de archivo | 63,3% → 70,0% |
| SWE-bench Verified Easy (n=12, E2B) | base → v1 paso 12 | resolución completa | 0,0% (0/12) → 8,3% (1/12) |
| SWE-smith oauthlib COMBINE30 (n=30) | v2 paso 12 → v3 paso 4 → 8 → 12 | F2P | 0,000 → 0,000 → 0,019 → 0,299 |
| SWE-smith oauthlib COMBINE30 (n=30) | v3 paso 12 | resolución completa / progreso parcial / localización exacta | 10,0% (3/30) / 46,7% (14/30) / 66,7% (20/30) |
| SWE-smith oauthlib COMBINE30 (n=30) | v3 paso 12 | cuota Codemode / finalización JS | 89,6% / 79,1% |
| SWE-bench Verified Easy-12 (n=12, E2B) | base sin restricciones / base con guardián / v1 / v2 | resolución completa | 0,0% / 0,0% / 8,3% / 0,0% |
| SWE-bench Verified Easy-12 (n=12, E2B) | v3 paso 12 | recompensa media / resolución completa | 0,250 / 25,0% (3/12) |
| SWE-bench Verified Easy-12 (n=12, E2B) | v3 paso 12 | `mean_f2p_frac` / localización exacta / cuota Codemode / finalización JS | 0,333 / 33,3% / 87,5% / 86,7% |

## Requisitos de hardware

- El adaptador LoRA ocupa 2,1 GB en el repositorio; requiere cargar el modelo base Qwen3.5-9B (9B parámetros) además del adaptador.
- Entrenamiento documentado: 1× A100 de 80 GB en BF16, `max_model_len=16384`, 12 pasos en 17 min 48 s para la etapa v3.
- VRAM de inferencia estimada: no disponible en la información proporcionada; para un modelo de 9B en BF16 se sitúa en torno a 18-20 GB, y en cuantizaciones de 4 bits en torno a 6-7 GB, aunque el autor no publica cifras.
- GPU recomendadas: A100 u H100 para entrenamiento; para inferencia, GPU con al menos 24 GB (RTX 3090, RTX 4090) en BF16 o GPUs de consumo con cuantización, sin datos confirmados por el autor.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser un adaptador PEFT, requiere cargarse junto al modelo base con la librería `peft`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-pi-codemode-adapted (este) | 9B (base) + LoRA r=32 | 16.384 en entrenamiento | Adaptador de arnés para Codemode/QuickJS | apache-2.0 | Hugging Face, 149 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista sin adaptación a Codemode | no disponible | Hugging Face |
| base_strict_guard (Qwen3.5-9B + guardián, sin RL) | 9B | no disponible | Mismo arnés con puerta de profundidad, sin entrenamiento | apache-2.0 (aquí) | Referencia interna del autor |
| v1-unconstrained / v2-strict-codemode | 9B + LoRA | 16.384 | Etapas intermedias del mismo entrenamiento | apache-2.0 | Incluidas en el repositorio |

No se dispone de comparación con otros adaptadores de arnés de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen3.5-9B y la librería `peft` para cargarse.
- La model card no declara idiomas soportados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación de herramientas: en v2 se documentaron 15 llamadas a la herramienta `code` inexistente en Terminal-Bench 2.1, reducidas a 0 tras el entrenamiento.
- Resultado negativo documentado: la política v2 omitía `return` antes de `await tools.read/bash(...)` al inspeccionar repositorios desconocidos, produciendo observaciones `[undefined]`; solo se corrige en v3 y sobre tareas de repositorio de SWE-smith oauthlib.
- Las tasas de resolución completa son bajas en términos absolutos (25,0% en SWE-bench Verified Easy-12; 10,0% en SWE-smith COMBINE30), por lo que no es apto para automatización sin revisión humana.
- El adaptador está especializado en el arnés Pi Codemode; fuera de ese protocolo de ejecución su comportamiento no está evaluado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia apache-2.0 declarada para el adaptador; el uso comercial del modelo base Qwen3.5-9B depende de su propia licencia, no detallada aquí.
- El autor no publica cifras de latencia, throughput ni requisitos de VRAM para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/xdannys9/Qwen3.5-9B-pi-codemode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentación de Pi Codemode: https://docs.pi.dev/latest/codemode
- Blog de Harness Adapters: https://huggingface.co/blog/harness-hub/harness-adapters
- Guardián pi-codemode-guard: https://github.com/tychenjiajun/pi-codemode-guard
