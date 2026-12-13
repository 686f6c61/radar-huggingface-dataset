# netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter

## Resumen

El repositorio `netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter` contiene la conversion al formato de adaptadores de mlx-lm de un LoRA entrenado por harness-hub sobre Qwen3.8-27B. El adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL, rango 32, alpha 64) para convertir al modelo en el motor detras de Hermes Agent en tareas de ingenieria de software y terminal. NetProjects se limita a transponer los pesos float32 originales al layout que espera mlx-lm, sin modificar los valores.

La relevancia de esta publicacion es practica: permite ejecutar el LoRA sobre cualquier build MLX de Qwen3.8-27B (por ejemplo, `mlx-community/Qwen3.8-27B-4bit`) y activarlo o desactivarlo sin duplicar el modelo base en disco. El adaptador ocupa 638 MB y se aplica sobre las capas de atencion completa y las capas MLP del transformer, creando exactamente 256 modulos LoRA con escala 2.0.

El modelo base es Qwen3.8-27B (Alibaba Cloud, licencia Apache-2.0), un transformer denso de 27.000 millones de parametros con capacidades multimodales (pipeline image-text-to-text). El checkpoint publicado corresponde al paso 160 de 1000 planificados, por lo que el entrenamiento no esta completo. La verificacion reportada por el autor incluye generacion correcta de tool calls y 3/3 tareas cortas de codigo superadas en un MacBook Pro M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre transformer denso Qwen3.8-27B; rango 32, alpha 64, escala 2.0 |
| Parametros totales | 27B en el modelo base; adaptador de 638 MB (no disponible el numero exacto de parametros del LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en float32; builds merged disponibles en 2.5, 3, 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout mlx-lm (adaptador); builds merged en formato MLX |
| Libreria | mlx-lm >= 0.32.2 |
| Modelo base | harness-hub/Qwen3.8-27B-hermes-adapted (revision 09fb741) sobre Qwen/Qwen3.8-27B |
| Capas con LoRA | q, k, v, o de las 16 capas de atencion completa; gate, up, down de las 64 capas |
| Tamano del repo | 0.7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 (escala 2.0) aplicado sobre las proyecciones q, k, v y o de las 16 capas de atencion completa y sobre gate, up y down de las 64 capas del transformer base Qwen3.8-27B. En total genera 256 modulos LoRA. NetProjects ha transpuesto los pesos float32 originales al layout de mlx-lm manteniendo los valores exactos: la verificacion confirma que cada actualizacion de modulo equivale a `2.0 · B @ A` del fichero original de harness-hub.

El entrenamiento del LoRA original lo realizo harness-hub con aprendizaje por refuerzo, concretamente AsyncGRPO implementado en TRL, orientado a tareas de ingenieria de software y uso de terminal dentro de Hermes Agent. El checkpoint publicado corresponde al paso 160 de los 1000 planificados, lo que indica que el proceso de RL no se completo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens consumidos ni la composicion de las recompensas mas alla de lo indicado en la model card original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno sobre el modelo base Qwen3.8-27B.
- Ejecucion de tareas de agente de codigo: edicion de ficheros, escritura de parches y resolucion de issues de software.
- Uso de terminal y shell: generacion de comandos bash, ejecucion de pipelines y manejo de herramientas de linea de comandos.
- Tool calling y function calling: la verificacion del autor confirma que con la plantilla de chat incluida y thinking desactivado el modelo produce tool calls bien formadas.
- Razonamiento multi-paso orientado a agentes (Hermes Agent), con reduccion del numero de turnos necesarios respecto al modelo base.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text).
- Modo thinking desactivable mediante `enable_thinking` en la plantilla de chat; el adaptador esta optimizado para funcionar con thinking off.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de ingenieria de software autonomo: integrado en Hermes Agent con thinking desactivado, el adaptador resuelve tareas de SWE-bench Pro (hard 51) con una tasa del 43,1% frente al 29,4% del modelo base, usando menos del 40% de los turnos en las tareas que ambos resuelven.
- Automatizacion de terminal y operaciones: el adaptador mejora Terminal-Bench 2.1 del 44,7% al 58,8%, lo que lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos shell.
- Desarrollo local en Apple Silicon: al ejecutarse sobre builds MLX cuantizados (4 bits, 16,3 GB), permite desplegar un agente de codigo en un MacBook con 32 GB o mas de memoria unificada sin GPU dedicada.
- Sustitucion de modelo base con conmutacion de adaptador: mantener un unico checkpoint Qwen3.8-27B en MLX y activar o desactivar el LoRA segun la tarea, reduciendo el espacio en disco frente a mantener builds merged separados.
- Servicio de agente via API local: `mlx_lm.server` con `--adapter-path` expone el modelo adaptado para que Hermes Agent u otros clientes lo consuman por HTTP en una maquina Apple.
- Evaluacion comparativa de tecnicas de RL sobre codigo: el adaptador permite reproducir los resultados publicados de harness-hub sobre el modelo base sin reentrenar, util para investigacion en agentes.
- Generacion de scripts y one-liners: el ejemplo de la model card (contar lineas de todos los ficheros .py con un one-liner bash) ilustra el uso para tareas cortas de shell donde el modelo base requiere mas tokens.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador original, bajo Hermes Agent y con thinking desactivado:

| Benchmark | Modelo base | Con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% |
| Terminal-Bench 2.1 | 44,7% | 58,8% |

Datos de calidad de cuantizacion de los builds merged de NetProjects (referencia bf16):

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens | RAM de Mac sugerida |
|---|---|---|---|---|---|---|
| 6 bits (recomendado) | 23,1 GB | 98,5% | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| 8 bits | 30,0 GB | 99,2% | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| 4 bits | 16,3 GB | 96,1% | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| 3 bits | 13,8 GB | 91,7% | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| 2,5 bits | 11,8 GB | 85,4% | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |
| bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completo) para el adaptador en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 638 MB y se suma a la memoria del modelo base MLX sobre el que se aplique.
- VRAM/RAM unificada estimada segun build merged: 13,8 GB (2,5 bits), 14,6 GB (3 bits), 17,1 GB (4 bits), 23,4 GB (6 bits), 29,7 GB (8 bits), 53,4 GB (bf16) para prompts de 8K tokens.
- Mac recomendadas: 24 GB+ para 2,5 y 3 bits; 32 GB+ para 4 bits; 36 GB+ para 6 bits; 48 GB+ para 8 bits; 96 GB+ para bf16.
- Verificado en MacBook Pro M5 Max de 128 GB con mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.
- No aplica a GPU NVIDIA: el formato es exclusivo de MLX (Apple Silicon). Para CUDA seria necesario el adaptador original de harness-hub en formato PEFT.
- Despliegue: `mlx_lm.generate`, API Python de `mlx_lm` (`load` con `adapter_path`) y `mlx_lm.server` con `--adapter-path`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que los builds merged son "ligeramente mas rapidos" que usar el adaptador por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.8-27B + LoRA hermes) | 27B + LoRA r32 | no disponible | Agente de codigo y terminal via RL | Apache-2.0 | MLX (Apple Silicon) |
| Qwen3.8-27B base | 27B | no disponible | Modelo generalista multimodal | Apache-2.0 | Multiples formatos |
| Builds merged de NetProjects (2,5 a 8 bits) | 27B | no disponible | Mismo adaptador fusionado | Apache-2.0 | MLX |
| Adaptador original harness-hub | 27B + LoRA r32 | no disponible | Mismo LoRA en formato PEFT | Apache-2.0 | PEFT/TRL |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint corresponde al paso 160 de 1000 planificados: el entrenamiento por RL esta incompleto y el rendimiento podria mejorar con checkpoints posteriores.
- Formato exclusivo MLX: no es utilizable en GPU NVIDIA, TPU ni en entornos CUDA sin reconvertir o usar el adaptador original de harness-hub.
- Requiere `mlx-lm >= 0.32.2`; versiones anteriores pueden no cargar correctamente el layout del adaptador.
- El adaptador esta optimizado para thinking desactivado; con thinking activado no se han publicado resultados y el comportamiento puede degradarse.
- Riesgo de alucinacion heredado del modelo base, especialmente en tareas de codigo donde el agente puede inventar APIs o rutas de ficheros inexistentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3.8-27B.
- Idiomas soportados no documentados en esta ficha; la model card no especifica cobertura linguistica.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador se publica sin garantias y el autor declara no estar afiliado a Hugging Face, harness-hub ni Alibaba.
- Los resultados de SWE-bench Pro y Terminal-Bench 2.1 son los reportados por harness-hub para su adaptador original; NetProjects no los ha reproducido de forma independiente, solo ha verificado la equivalencia numerica de los pesos y 3/3 tareas cortas de codigo.
- Uso en produccion: al ser un adaptador sobre un modelo de 27B, la latencia en Apple Silicon puede ser alta para cargas concurrentes; no hay datos de throughput publicados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Adaptador original de harness-hub: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6 bits (recomendado): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build MLX 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Build MLX 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Build MLX 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Build MLX bf16: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Hermes Agent (NousResearch): https://github.com/NousResearch/hermes-agent
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
