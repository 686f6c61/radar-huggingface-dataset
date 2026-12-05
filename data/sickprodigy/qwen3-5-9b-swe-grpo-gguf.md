# sickprodigy/Qwen3.5-9B-SWE-GRPO-GGUF

## Resumen

Qwen3.5-9B-SWE-GRPO es un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9B) especializado en tareas de ingenieria de software (SWE, *software engineering*), afinado mediante GRPO (*Group Relative Policy Optimization*) por el autor mliu444. Esta ficha concreta corresponde a la conversion a formato GGUF publicada por el usuario sickprodigy, orientada a inferencia local con llama.cpp. El modelo se distribuye bajo licencia Apache-2.0 y esta etiquetado como compatible con endpoints conversacionales.

La relevancia de esta publicacion radica en que traslada un checkpoint afinado para resolucion de problemas de codigo a un formato cuantizado Q5_K_M de 6,49 GB, lo que permite ejecutarlo en hardware de consumo. La model card documenta una ventana de contexto embebida de 262.144 tokens, aunque la evaluacion local realizada por el autor de la conversion se limita a 65.536 tokens con el agente Hermes y Gitea.

El modelo base no ha sido entrenado por el autor de esta conversion: sickprodigy solo realiza la cuantizacion. No se dispone de informacion sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle de variante no disponible) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens embebidos; evaluado a 65.536 tokens en la prueba local |
| Tipos de cuantizacion | Q5_K_M (unico artefacto publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (6.494.706.208 bytes; SHA-256 `9bd64e9fc599dbbc6f6961460ecc802709b7ff8e8e6f91c8e807b2f2d90445a1`) |

## Arquitectura y entrenamiento

La informacion disponible solo confirma que el modelo base fue afinado con GRPO, una tecnica de aprendizaje por refuerzo que optimiza la politica comparando respuestas dentro de un grupo de muestras, sin necesidad de un modelo critico separado. El objetivo declarado del afinado es el trabajo en tareas de ingenieria de software (SWE), lo que sugiere entrenamiento sobre problemas de reparacion de codigo y resolucion de issues. No se especifica la arquitectura exacta del transformer subyacente, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO.

La conversion a GGUF se realizo con llama.cpp en el commit `abca69200`, usando un intermedio en FP32. La model card indica que el modelo base es `mliu444/qwen3.5-9b-swe-grpo` y que los autores originales entrenaron los pesos, mientras que sickprodigy solo ejecuta la cuantizacion. El nombre del checkpoint sugiere una base de la familia Qwen 3.5, pero no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto orientada a codigo y reparacion de errores (*bug fixing*).
- Razonamiento multi-paso en tareas de ingenieria de software, segun el caso de uso evaluado con el agente Hermes.
- Integracion con agentes y herramientas externas, demostrada con el agente Hermes y Gitea en la prueba de repetibilidad.
- Compatibilidad con endpoints conversacionales (etiqueta `endpoints_compatible`).
- Inferencia local mediante llama.cpp en formato GGUF.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reparacion automatica de issues en repositorios: el modelo puede recibir el contexto de un fallo y proponer un parche, como demuestra la prueba con Gitea en la que completo dos reparaciones.
- Revision de pull requests en pipelines de CI: integrado como agente, puede abrir PRs con correcciones, aunque la prueba documenta que en un caso abrio un segundo PR no deseado en una tarea de seguimiento.
- Asistente de codigo en local para desarrolladores con GPU de consumo: la cuantizacion Q5_K_M de 6,49 GB permite ejecutarlo sin depender de APIs externas.
- Automatizacion de tareas de mantenimiento de software con contexto largo: la ventana de 262.144 tokens embebidos permite cargar arboles de repositorio extensos, si bien la evaluacion practica se realizo a 65.536 tokens.
- Agente autonomo con acceso a herramientas: la combinacion con Hermes Agent y Gitea muestra su uso en flujos donde el modelo consulta el repositorio y aplica cambios.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, el codigo no sale de la infraestructura del usuario.
- Prototipado de asistentes de programacion conversacionales: la compatibilidad con endpoints conversacionales facilita su integracion en interfaces de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion documentada es una prueba de repetibilidad local con el agente Hermes y Gitea a 65.536 tokens de contexto, en la que la conversion supero dos de cuatro intentos: completo dos reparaciones, pero abrio un segundo PR en una tarea de seguimiento y no detecto un caso limite de configuracion en otra.

| Prueba | Resultado |
|---|---|
| Repetibilidad con Hermes Agent y Gitea a 64K | 2 de 4 intentos superados |
| Reparaciones completadas | 2 |
| Fallos documentados | PR duplicado en un seguimiento; caso limite de configuracion no detectado |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB solo para los pesos en Q5_K_M; con cache KV cuantizada (`-ctk q4_0 -ctv q4_0`) y contexto de 65.536 tokens, el consumo adicional depende del hardware.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo con 8-12 GB de VRAM o mas.
- Cabe en GPU de consumo: si, con al menos 8 GB de VRAM en Q5_K_M y contexto moderado; contextos de 64K requieren margen adicional.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extension del formato GGUF, otras herramientas compatibles como Ollama o llama-cpp-python (no confirmadas por el autor).
- Comando de referencia documentado por el autor: `llama-server -m Qwen3.5-9B-SWE-GRPO-Q5_K_M.gguf --ctx-size 65536 --parallel 1 --jinja -ngl auto --fit on --fit-target 768 --fit-ctx 65536 --flash-attn on -ctk q4_0 -ctv q4_0 -t 6 --seed 4271`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| Qwen3.5-9B-SWE-GRPO (esta conversion) | ~9B | 262.144 (evaluado a 65.536) | Apache-2.0 | GGUF Q5_K_M | no disponibles |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La prueba de repetibilidad documentada supero solo 2 de 4 intentos, con un PR duplicado y un caso limite de configuracion no detectado; el modelo no es fiable para automatizacion sin supervision.
- No hay informacion sobre sesgos, composicion del dataset ni idiomas soportados, lo que impide evaluar riesgos de sesgo.
- Riesgo de alucinacion en generacion de codigo: no se han publicado evaluaciones formales de correccion.
- La ventana embebida es de 262.144 tokens, pero la evaluacion practica se limita a 65.536; el rendimiento mas alla de ese limite no esta verificado.
- Solo se publica una cuantizacion (Q5_K_M); no hay variantes Q4, Q8 ni FP16 en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la conversion no es el entrenador original y no ofrece garantias adicionales.
- El modelo base `mliu444/qwen3.5-9b-swe-grpo` no ha sido verificado de forma independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sickprodigy/Qwen3.5-9B-SWE-GRPO-GGUF
- Modelo base: https://huggingface.co/mliu444/qwen3.5-9b-swe-grpo/tree/d33b26f5e3018007840818958caa5cccb2be43e0
- Resultados de la prueba de repetibilidad: https://github.com/SickProdigy/llama.cpp/blob/main/evaluations/2026-12-03-hermes-models/repeatability-64k.md
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/abca6920035ed77c1d80eaf23d066e9d3a7c5b23
