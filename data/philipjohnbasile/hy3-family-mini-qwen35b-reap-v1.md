# philipjohnbasile/hy3-family-mini-qwen35b-reap-v1

## Resumen

hy3-family-mini-qwen35b-reap-v1 es una variante podada del modelo Qwen/Qwen3.6-35B-A3B, publicada por Wisp Science Lab (cuenta de Hugging Face philipjohnbasile). Se trata de un artefacto de cuantizacion y ablacion: parte del checkpoint intermedio hy3-family-mini-qwen35b-v1 y le aplica una poda de expertos guiada por saliencia mediante la tecnica REAP (arXiv:2510.13999), eliminando el 25% de los expertos del componente mixture-of-experts (de 256 a 192), sin aplicar despues un "heal" con LoRA.

El modelo conserva la arquitectura Qwen3.5 MoE del modelo base, con 26.602.304.128 parametros totales reportados en safetensors, y se distribuye en formato MLX de 4 bits para Apple Silicon. Su relevancia practica es doble: por un lado demuestra que la poda REAP sin heal puede mantener o mejorar ligeramente el rendimiento en una suite de evaluacion propia (82,6% frente a 80,4% del base sin podar), y por otro reduce el footprint de 18 GB a 14 GB y eleva la velocidad de decodificacion de 58,5 a 82,2 tok/s (+40%) en el mismo entorno de medida.

Es, por tanto, un modelo orientado a inferencia local en Mac con Apple Silicon, enfocado a tareas de agente, tool calling y generacion de codigo en ingles, con licencia Apache 2.0 heredada del upstream. No es un modelo de proposito general ni un lanzamiento oficial de Qwen: es un experimento reproducible de poda y cuantizacion con evidencia limitada a una suite de 46 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (Qwen3.5 MoE), poda REAP de expertos |
| Parametros totales | 26.602.304.128 (26,6 B) |
| Parametros activos | no disponible (el base es A3B; el artefacto no declara activos tras poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX); el autor advierte que 2 bits rompe el modelo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en directorio MLX (4 bits), 14,97 GB en raiz |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 MoE del upstream Qwen/Qwen3.6-35B-A3B, un transformer con capa de mezcla de expertos. Sobre esa base, Wisp Science Lab aplico una poda REAP con ratio 0,25: se eliminan 64 de los 256 expertos, conservando 192. El criterio de saliencia es la media de gate multiplicado por la norma de la salida del experto, calculada sobre tokens de calibracion enrutados (460 prompts), con proteccion de facetas de dominio (coding, math, science, security, design, fullstack, gamedev, legacy, music, art, perfumery).

No se aplico "heal" posterior con LoRA: el autor reporta que el control prune-only supero al variante healed (82,6% frente a 71,7% de tasa de acierto), atribuido a verbosidad inducida por el heal y deriva en la calibracion de parada. El checkpoint se empaqueta como directorio MLX independiente, sin corrupcion estructural segun las pruebas de humo del autor. No se documentan en la informacion disponible el numero de tokens de entrenamiento del upstream, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y resolucion de tareas de codigo, matematicas y ciencia, con expertos protegidos en esas facetas durante la poda.
- Soporte de tool calling y function calling heredado del base (sin ejecucion de herramientas integrada: el modelo emite las llamadas, no las ejecuta).
- Capacidades de agente y razonamiento multi-paso, evaluadas en la suite propia del autor (agent-repair, planning, json-schema).
- Generacion de JSON estructurado, con la advertencia de fijar `repeat_penalty: 1.0` explicitamente para salida estricta.
- Modo thinking configurable mediante `enable_thinking=False` pasado como kwarg directo a `apply_chat_template` (la forma anidada y `/no_think` se ignoran).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint esta empaquetado para MLX y se lanza con `mlx_lm.chat` o `mlx_lm.server`, lo que permite ejecutarlo en un equipo de sobremesa o portatil Apple sin GPU dedicada, con un footprint de 14 GB.
- Servidor compatible con OpenAI: `mlx_lm.server --port 8080` expone un endpoint `/v1` que permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI, sin reescribir el cliente.
- Asistente de codigo en local: los expertos de coding se conservan protegidos durante la poda, y el modelo mantiene capacidad de generar y reparar codigo en un flujo de agente, adecuado para entornos donde no se quiere enviar codigo a la nube.
- Generacion de JSON y salida estructurada: con `repeat_penalty: 1.0` fijado, el modelo puede producir esquemas JSON validos para pipelines de extraccion de datos o rellenado de formularios, aunque el autor advierte de un incidente previo del base que motiva esta precaucion.
- Agente de reparacion y planificacion multi-paso: la suite de evaluacion del autor incluye casos de agent-repair y planning, por lo que el modelo esta pensado para bucles de agente donde el modelo propone acciones y corrige errores a partir de observaciones.
- Prototipado de research en poda de modelos: al ser un artefacto de ablacion con receta y "receipts" publicos en el repositorio hy3-demolition-mlx, sirve como referencia reproducible para estudiar el efecto de REAP sin heal sobre un MoE de 35B.
- Despliegue en estaciones de trabajo con memoria unificada: los 14,97 GB de safetensors encajan en configuraciones de Apple Silicon con 32 GB o mas de memoria unificada, lo que permite servir el modelo junto con otras cargas del sistema.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la suite propia del autor (46 casos: coding, tool-calls, agent-repair, json-schema, planning, souls, hard, brutal). No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar en la informacion disponible.

| Metrica | Este checkpoint (prune-only) | Base sin podar | Variante healed |
|---|---|---|---|
| Tasa de acierto (46 casos) | 82,6% (38/46) | 80,4% (37/46) | 71,7% |
| Velocidad de decodificacion | 82,2 tok/s | 58,5 tok/s | no disponible |
| Footprint | 14 GB | 18 GB | no disponible |

El autor advierte explicitamente que una diferencia de un solo caso no implica superioridad general del modelo. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 14,97 GB de safetensors en raiz; el pico de RAM no esta declarado y es superior al tamano de fichero.
- Entorno objetivo: Apple Silicon con MLX; se recomienda memoria unificada de 32 GB o mas para dejar margen al runtime y al contexto.
- GPU dedicadas: no se documenta soporte para CUDA en este artefacto (formato MLX). Para NVIDIA habria que reconvertir a otro formato, no cubierto por la model card.
- Cabe en consumer GPU: si, en el sentido de que cabe en equipos Apple Silicon de gama alta; no se confirma en GPUs consumer NVIDIA por el formato.
- Opciones de despliegue: `mlx_lm.chat`, `mlx_lm.server` (endpoint compatible con OpenAI), y el script `scripts/08_serve_mlx.py` del proyecto para pasar argumentos de plantilla de chat.
- Latencia y throughput: 82,2 tok/s de decodificacion medidos por el autor en su entorno; no se especifica el hardware exacto de la medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hy3-family-mini-qwen35b-reap-v1 | 26,6 B (MoE podado, 192 expertos) | no disponible | 82,6% en suite propia (46 casos), 82,2 tok/s | Apache 2.0 | MLX, 4 bits |
| Qwen/Qwen3.6-35B-A3B (base) | 35 B (MoE, 256 expertos) | no disponible | 80,4% en la misma suite, 58,5 tok/s | Apache 2.0 (upstream) | safetensors originales |
| philipjohnbasile/hy3-family-mini-qwen35b-v1 | no disponible | no disponible | no disponible | Apache 2.0 | MLX |

La comparativa se limita a los modelos que el propio autor usa como referencia. No se dispone de datos frente a otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se basa en una suite propia de 46 casos; no hay benchmarks estandar que permitan comparar con el resto del ecosistema.
- El modelo esta enfocado a ingles y a tareas de agente; no se declaran capacidades multilingues.
- No tiene ejecucion de herramientas integrada: emite llamadas pero no las ejecuta.
- Cuantizacion: 4 bits es el suelo real de este checkpoint. El autor reporta que bajar a 2 bits en expertos rompe el modelo (6/46 aciertos, corrupcion de contenido). No recuantizar por debajo de 4 bits.
- Para JSON estricto hay que fijar `repeat_penalty: 1.0` explicitamente; el autor lo advierte por un incidente previo del base.
- El modo thinking requiere pasar `enable_thinking=False` como kwarg directo a `apply_chat_template`; las formas anidadas y `/no_think` se ignoran.
- Un intento posterior de inyeccion de capacidad (77 ejemplos destilados de profesor sobre la faceta agentica debil, con heal LoRA) resulto neutro y no se publico como variante.
- Riesgo de alucinacion y sesgos: los mismos caveats que el modelo base, no cuantificados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero los pesos derivan de Qwen/Qwen3.6-35B-A3B y aplican los terminos del upstream.
- El checkpoint tiene 27 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo con validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-reap-v1
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint intermedio: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-v1
- Repositorio de receta y receipts: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- Writeup de ablaciones (what-doesnt-work.md): https://github.com/PhilipJohnBasile/data-model-brain
- Guia del modelo (Space): https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Perfil del autor: https://huggingface.co/philipjohnbasile
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- Paper REAP: arXiv:2510.13999
