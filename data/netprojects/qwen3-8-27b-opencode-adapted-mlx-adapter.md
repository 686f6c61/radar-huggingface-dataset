# netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter

## Resumen

Este repositorio contiene un adaptador LoRA en formato mlx-lm para el modelo Qwen3.8-27B, derivado del adaptador publicado por harness-hub. El adaptador original fue entrenado mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el motor del agente de programación OpenCode, especializándolo en tareas de ingeniería de software y de terminal. NetProjects (Internet Projects Ltd) se limita a convertir los pesos float32 originales al layout de mlx-lm, transpuestos y sin pérdida, para su uso en Apple Silicon.

El resultado es un fichero de 638 MB con 256 módulos LoRA de rango 32 y escala 2.0 (alpha 64), aplicados sobre las proyecciones q, k, v, o de las 16 capas de atención completa y sobre gate, up, down de las 64 capas del modelo base. Se usa sobre cualquier build MLX de Qwen3.8-27B, lo que permite mantener un único modelo base y activar o desactivar el adaptador según la tarea.

Su relevancia es doble: por un lado, demuestra que el ajuste por RL sobre tareas de agente de código produce mejoras medibles (SWE-bench Pro del 35,3% al 51,0% y Terminal-Bench 2.1 del 46,4% al 52,4%); por otro, ofrece una vía práctica para ejecutar ese comportamiento en portátiles y equipos Mac con memoria unificada, sin necesidad de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen3.8-27B); adaptador en formato mlx-lm |
| Parametros totales | No aplica al adaptador (638 MB); modelo base Qwen3.8-27B: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B, no especificada) |
| Tipos de cuantizacion | El adaptador es float32; se aplica sobre builds MLX de 3, 4, 6, 8 bits y bf16 del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en layout mlx-lm (adaptador LoRA: rank 32, escala 2.0, alpha 64) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con escala 2.0 (alpha 64) aplicado sobre las proyecciones q, k, v y o de las 16 capas de atención completa y sobre gate, up y down de las 64 capas del modelo. Los pesos son los valores float32 originales de harness-hub, transpuestos al layout de mlx-lm sin recuantización, lo que garantiza equivalencia numérica con el adaptador de referencia. En mlx-lm genera exactamente 256 módulos LoRA, y cada actualización equivale a 2.0 · B @ A del fichero original.

El entrenamiento del adaptador original lo realizó harness-hub mediante aprendizaje por refuerzo con AsyncGRPO en TRL, optimizando el comportamiento del modelo como motor del agente OpenCode en tareas de ingeniería de software y de terminal. La model card no detalla el volumen de datos, la composición del dataset ni si hubo fases adicionales de SFT o DPO; esa información se remite a la ficha del adaptador original. La innovación destacable no está en la arquitectura, sino en el método: RL sobre trayectorias de agente reales con el arnés OpenCode, y el hecho de que con el modo de razonamiento desactivado iguala al modelo base con razonamiento a máximo esfuerzo generando aproximadamente una sexta parte de los tokens.

## Capacidades

- Generación de texto conversacional multi-turno sobre el modelo base Qwen3.8-27B.
- Ejecución de tareas de agente de código: edición de ficheros, parches, navegación de repositorios y resolución de incidencias.
- Operación en terminal: ejecución y encadenamiento de comandos de shell para tareas de ingeniería.
- Tool calling y function calling: verificado con el chat template incluido y razonamiento desactivado, produce llamadas a herramientas bien formadas.
- Razonamiento multi-paso dentro del bucle del agente (OpenCode), con modo de razonamiento activable o desactivable mediante el chat template.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación en local sobre macOS: cargar el adaptador sobre `mlx-community/Qwen3.8-27B-4bit` con `mlx_lm.server` y conectarlo a OpenCode permite disponer de un agente de código que edita ficheros y ejecuta comandos sin salir del portátil, con razonamiento desactivado para reducir latencia y coste de tokens.
- Resolución de incidencias en repositorios: el adaptador está optimizado para SWE-bench Pro, de modo que puede emplearse en pipelines internos que reciben un issue, localizan los ficheros afectados y proponen un parche verificable.
- Automatización de tareas de terminal: dado que Terminal-Bench 2.1 es uno de los objetivos de entrenamiento, encaja en flujos que requieren encadenar comandos de shell, interpretar su salida y corregir errores de forma iterativa.
- Prototipado de agentes con un solo modelo base: al ser un adaptador separable, permite mantener una única copia de Qwen3.8-27B en 4 o 6 bits y alternar entre comportamiento general y comportamiento de agente de código según la petición, ahorrando espacio en disco y memoria.
- Evaluación comparativa de métodos de RL para agentes: investigadores pueden reproducir el ajuste activando y desactivando el adaptador sobre el mismo build base para medir el efecto aislado del entrenamiento por refuerzo.
- Asistentes de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon sin llamadas a la nube, es apto para equipos que no pueden enviar código propietario a APIs externas.
- Docencia y demostraciones de tool calling: el adaptador produce llamadas a herramientas bien formadas con razonamiento desactivado, lo que simplifica ejemplos reproducibles en clase o en talleres.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador original, medidos bajo OpenCode con razonamiento desactivado:

| Benchmark | Modelo base | Base + adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% |
| Terminal-Bench 2.1 | 46,4% | 52,4% |

Calidad de las builds MLX fusionadas publicadas por NetProjects, medidas frente a bf16:

| Build | Tamano | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 98,7% | 0,0014 |
| MLX-8bit | 30,0 GB | 99,2% | 0,0004 |
| MLX-4bit | 16,3 GB | 96,7% | 0,0203 |
| MLX-3bit | 13,8 GB | 93,4% | 0,0812 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks del propio adaptador en formato mlx-lm más allá de la verificación funcional descrita en la model card.

## Requisitos de hardware

- El adaptador ocupa 638 MB y se suma a la memoria del modelo base; no requiere VRAM propia significativa.
- Modelo base en 4 bits: aproximadamente 16,3 GB de pesos; en 6 bits, 23,1 GB; en 8 bits, 30,0 GB; en bf16, 55,6 GB. Añadir margen para caché KV y contexto.
- Verificado en un MacBook Pro M5 Max con 128 GB de memoria unificada (mlx 0.32.4, mlx-lm 0.32.2). Con 32 GB de memoria unificada es viable la build de 4 bits; con 64 GB, la de 6 u 8 bits.
- No está pensado para GPUs NVIDIA: el formato es específico de MLX y Apple Silicon. Para CUDA habría que usar el adaptador original de harness-hub en formato PEFT.
- Despliegue mediante `mlx_lm.generate`, la API de Python de `mlx_lm` o `mlx_lm.server` (compatible con OpenCode). Requiere mlx-lm >= 0.32.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.8-27B + LoRA OpenCode, MLX) | LoRA de 638 MB sobre base de 27B | No disponible | Agente de código y terminal | Apache-2.0 | Hugging Face, formato MLX |
| harness-hub/Qwen3.8-27B-opencode-adapted | LoRA sobre base de 27B | No disponible | Agente de código y terminal | Apache-2.0 | Hugging Face, formato PEFT |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | 27B fusionado, 6 bits | No disponible | Agente de código y terminal | Apache-2.0 | Hugging Face, 23,1 GB |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |

La diferencia principal frente al adaptador original es el formato (MLX frente a PEFT) y el público objetivo (Apple Silicon frente a CUDA). Frente a las builds fusionadas de NetProjects, el adaptador separable permite reutilizar un único modelo base a cambio de un ligero coste de rendimiento.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base Qwen3.8-27B en formato MLX no es utilizable.
- Solo funciona en Apple Silicon con mlx-lm; no es portable a CUDA, ROCm ni a llama.cpp/Ollama.
- El comportamiento está especializado en tareas de agente de código y terminal; su uso como asistente general puede degradarse respecto al modelo base.
- El entrenamiento por RL sobre trayectorias de agente puede introducir sesgos hacia los formatos y convenciones de OpenCode, con menor robustez ante otros arneses.
- Riesgo de alucinación inherente al modelo base, especialmente en la generación de parches y comandos; se recomienda sandboxing y validación automática antes de aplicar cambios.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe más allá de la del modelo base.
- La model card recomienda mantener el razonamiento desactivado para el uso previsto; activarlo incrementa el consumo de tokens sin mejora demostrada en estas tareas.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene revisar los términos del modelo base y del adaptador original, y conservar los ficheros LICENSE y NOTICE incluidos.
- Publicado por NetProjects sin afiliación con Hugging Face, harness-hub ni Alibaba; el soporte y las actualizaciones no están garantizados.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Adaptador original de harness-hub: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build fusionada de 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build fusionada de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build fusionada de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build fusionada de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Build fusionada en bf16: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- OpenCode: https://opencode.ai
- NetProjects en Hugging Face: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
