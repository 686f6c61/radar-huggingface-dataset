# netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA en formato mlx-lm para el modelo Qwen3.8-27B, derivado del adaptador publicado por harness-hub. El adaptador original fue entrenado mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir a Qwen3.8-27B en el motor del agente de programación pi, orientado a tareas de ingeniería de software y operación de terminal. NetProjects (Internet Projects Ltd) se limita a convertir esos pesos a la disposición de mlx-lm, conservando los valores originales en float32.

El interés práctico del artefacto es que permite mantener una única copia del modelo base en formato MLX y activar o desactivar el adaptador según convenga, sin necesidad de descargar una build fusionada. El adaptador ocupa 638 MB (el repositorio completo, 0,7 GB) y se aplica sobre cualquier build MLX de Qwen/Qwen3.8-27B, como por ejemplo mlx-community/Qwen3.8-27B-4bit.

La relevancia es doble: por un lado, demuestra el flujo de trabajo de adaptadores LoRA portables entre ecosistemas (de TRL a mlx-lm) sobre Apple Silicon; por otro, documenta una mejora sustancial del agente pi en dos benchmarks de referencia, con reducción del número de llamadas a herramientas por tarea. No se dispone de información sobre idiomas soportados ni sobre la composición del dataset de entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.8-27B (adaptador, no modelo completo) |
| Parametros totales | no disponible (el adaptador pesa 638 MB; el modelo base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantizacion | adaptador en float32; builds fusionadas MLX en 2.5, 3, 4, 6 y 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | adaptador mlx-lm (LoRA, rank 32, escala 2.0, alpha 64) |
| Rango LoRA | 32 (alpha 64, escala 2.0) |
| Modulos adaptados | q, k, v, o de las 16 capas de atencion completa; gate, up, down de las 64 capas |
| Numero de modulos LoRA | 256 |
| Libreria | mlx (mlx-lm >= 0.32.2) |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se compone de 256 modulos LoRA de rango 32 con escala 2.0, aplicados sobre las proyecciones de atención (q, k, v, o) de las 16 capas de atención completa y sobre las proyecciones del FFN (gate, up, down) de las 64 capas del transformer Qwen3.8-27B. Los pesos se han transpuesto a la disposición que espera mlx-lm, manteniendo los valores originales en float32; la verificación realizada por el autor confirma que la actualización de cada módulo equivale exactamente a 2.0 · B @ A del fichero original de harness-hub.

El entrenamiento del adaptador original lo llevó a cabo harness-hub mediante aprendizaje por refuerzo con AsyncGRPO en TRL, con el objetivo de optimizar el comportamiento del agente pi en tareas de ingeniería de software y terminal. No se detalla en la información disponible el número de tokens, la composición del dataset ni si hubo fases adicionales de SFT o DPO. La conversión a MLX no introduce entrenamiento adicional: es puramente un cambio de formato y disposición de pesos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.8-27B.
- Ejecución de tareas de agente de programación: edición de código, navegación de repositorios y operación de terminal, optimizadas específicamente por el adaptador.
- Tool calling y function calling: la verificación del autor confirma que, con la plantilla de chat incluida y thinking desactivado, el modelo produce llamadas a herramientas bien formadas.
- Razonamiento multi-paso orientado a agentes, con reducción del número de llamadas a herramientas por tarea (55-64 % menos según los resultados publicados).
- Procesamiento image-text-to-text, según el pipeline declarado en el repositorio.
- Modo thinking configurable mediante la plantilla de chat (enable_thinking); los resultados publicados corresponden a thinking desactivado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación en local sobre Apple Silicon: cargar el adaptador sobre una build MLX de Qwen3.8-27B y servir el modelo con mlx_lm.server para que el agente pi lo consuma vía API compatible con OpenAI, manteniendo los datos en la máquina.
- Automatización de tareas de terminal: el adaptador está entrenado para reducir llamadas a herramientas, lo que abarata la ejecución de flujos de shell repetitivos (recuento de líneas, búsquedas en repositorios, refactorizaciones menores) en entornos de desarrollo.
- Evaluación comparativa de adaptadores: al poder activar y desactivar el LoRA sobre el mismo modelo base, resulta útil para medir el impacto del adaptador en tareas propias sin duplicar descargas.
- Integración en pipelines de CI/CD con presupuesto de tokens ajustado: la reducción de tool calls por tarea disminuye el coste y la latencia en agentes que resuelven incidencias de código.
- Prototipado de agentes de ingeniería de software en portátiles: las builds fusionadas de 4 y 6 bits (16,3 y 23,1 GB) permiten ejecutar el modelo en equipos con memoria unificada de 32-64 GB.
- Investigación sobre transferencia de adaptadores entre ecosistemas: sirve como ejemplo reproducible de conversión de un LoRA entrenado con TRL al formato mlx-lm, con verificación numérica de equivalencia.

## Benchmarks y rendimiento

Los resultados publicados por harness-hub, bajo el agente pi y con thinking desactivado, comparan el modelo base con el modelo más el adaptador:

| Benchmark | Modelo base | Con adaptador | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |

Además, se reporta una reducción del 55-64 % en el número de llamadas a herramientas por tarea. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar para este adaptador.

Calidad de las builds fusionadas MLX respecto a bf16 (según la model card):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| MLX-6bit (recomendada) | 23,1 GB | 99,0 % | 0,0015 |
| MLX-8bit | 30,0 GB | 99,1 % | 0,0004 |
| MLX-4bit | 16,3 GB | 95,6 % | 0,0201 |
| MLX-3bit | 13,8 GB | 91,4 % | 0,0884 |
| MLX-2.5bit | 11,8 GB | 85,5 % | 0,2363 |
| MLX-bf16 | 55,6 GB | referencia | referencia |

## Requisitos de hardware

- VRAM/memoria unificada: el adaptador solo requiere 638 MB adicionales sobre la build del modelo base elegida. Con la build de 4 bits (16,3 GB) el conjunto cabe en equipos de 24-32 GB de memoria unificada; con la de 6 bits (23,1 GB) se recomienda 32-48 GB; con bf16 (55,6 GB) hacen falta al menos 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia. La verificación se realizó en un MacBook Pro M5 Max de 128 GB. No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) porque el formato es específico de MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 32 GB o más usando las builds de 4 o 6 bits.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate`, API Python `mlx_lm.load` y servidor `mlx_lm.server`). Requiere mlx-lm >= 0.32.2. Para el agente pi se recomienda thinking desactivado y `"api": "openai-completions"`.
- Latencia y throughput: no disponible. La model card solo indica que las builds fusionadas son «ligeramente más rápidas» que cargar base más adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter | Adaptador sobre 27B | no disponible | Agente de programación (LoRA MLX) | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted | Adaptador sobre 27B | no disponible | Agente de programación (LoRA original) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Builds fusionadas de NetProjects (4/6/8 bits) | 27B | no disponible | Mismo adaptador ya fusionado | Apache-2.0 | Hugging Face |

La comparación con otros agentes de programación de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el adaptador; no es ejecutable por sí solo y requiere una build MLX del modelo base Qwen3.8-27B.
- El formato es específico de MLX y Apple Silicon; no es utilizable directamente en vLLM, TGI, llama.cpp ni en GPU NVIDIA sin conversión adicional.
- Los resultados publicados (Terminal-Bench 2.1 y SWE-bench Pro) corresponden a thinking desactivado; el rendimiento con thinking activado no está documentado.
- El adaptador está especializado en tareas de agente de programación y terminal; su uso como modelo generalista puede degradar el comportamiento respecto al modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables los del modelo base Qwen3.8-27B.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La verificación del autor se limita a comprobar la equivalencia numérica de los módulos LoRA y a 3 tareas cortas de programación; no constituye una validación exhaustiva.
- Licencia Apache-2.0, que permite uso comercial, pero el aviso NOTICE exige mantener la atribución a harness-hub y al equipo de Qwen (Alibaba Cloud). NetProjects no está afiliado a Hugging Face, harness-hub ni Alibaba.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build fusionada 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build fusionada 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build fusionada 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build fusionada 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build fusionada 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build fusionada bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Agente pi: https://github.com/earendil-works/pi
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
