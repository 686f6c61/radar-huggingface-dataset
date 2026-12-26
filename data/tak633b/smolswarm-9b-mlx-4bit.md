# tak633b/SmolSwarm-9B-MLX-4bit

## Resumen

SmolSwarm-9B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo HuggingFaceSwarms/SmolSwarm-9B, publicado por el usuario tak633b. El modelo original esta basado en Qwen3.5-9B y ha sido auto-destilado por Hugging Face para trabajar en equipos multi-agente con pizarra compartida (shared blackboard). Esta version cuantizada pesa 4,7 GB en disco y esta pensada para inferencia nativa en Apple Silicon mediante `mlx-lm` o ForkMind.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B orientado a colaboracion multi-agente en Macs con 16 GB de memoria unificada, con una velocidad de decodificacion de 96,2 tok/s en un Apple M5 Max. El modelo hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3.5-9B) |
| Parametros totales | 9B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit, group_size=64, 4,501 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B parte de Qwen3.5-9B y ha sido auto-destilado por Hugging Face para tareas de cooperacion multi-agente con pizarra compartida. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion MLX 4-bit con group_size=64 reduce el peso a 4,501 bits por parametro, lo que da un total de 4,7 GB en disco. El autor recomienda ejecutar el modelo con el modo de razonamiento desactivado (`enable_thinking=False`, etiquetas think desactivadas) para obtener la mejor velocidad y colaboracion en modo swarm.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento matematico de competicion (verificado en el benchmark HARD_10).
- Generacion y ejecucion razonada de codigo Python.
- Colaboracion multi-agente mediante pizarra compartida (shared blackboard) en modo swarm.
- Resolucion de tareas abstractas de razonamiento (ARC-AGI-1).
- Compatible con servidor OpenAI a traves de `mlx_lm.server`.
- Soporte de chat template con control de modo thinking (desactivado por recomendacion del autor).
- No se dispone de informacion sobre soporte de tool calling, vision, audio u otros idiomas.

## Casos de uso

- Equipos multi-agente en local: el modelo puede desplegarse con ForkMind en configuraciones de varios agentes que comparten pizarra, aprovechando el modo swarm para tareas de razonamiento complejo en Macs con 16 GB.
- Resolucion de problemas matematicos de competicion: en el benchmark HARD_10, el equipo de 4 agentes con shared blackboard paso de 1/5 a 5/5 en problemas de matematicas de competicion, lo que lo hace adecuado para tutorizacion o resolucion asistida de problemas.
- Generacion y ejecucion de codigo Python: el modelo resuelve tareas de codigo con ejecucion verificada localmente (4/5 en modo solo, 5/5 en equipo en el benchmark HARD_10).
- Razonamiento abstracto tipo ARC-AGI: con 4/20 en ARC-AGI-1 public eval en modo equipo, puede servir para prototipado de tareas de razonamiento visual-estructurado.
- Servidor de inferencia local compatible con OpenAI: mediante `python -m mlx_lm.server --model tak633b/SmolSwarm-9B-MLX-4bit --port 18943` puede integrarse en pipelines que consuman la API de OpenAI.
- Prototipado de flotas de agentes en Apple Silicon: con ForkMind v2.0, el modelo se integra en flotas multi-modelo de una sola orden, util para experimentacion con orquestacion de agentes.
- Inferencia en Macs de 16 GB: el peso de 4,7 GB y la carga en 0,72 s permiten uso interactivo en portatiles Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Solo (1 agente) | Team@4 Shared Blackboard (Think=OFF) |
|---|---:|---:|
| HARD_10 (5 math + 5 Python exec) | 5/10 (math 1/5, code 4/5) | 10/10 (math 5/5, code 5/5) |
| ARC-AGI-1 Public Eval (20 tareas) | no disponible | 4/20 (20%) |
| BigCodeBench-Hard (20 tareas) | no disponible | 2/20 (3/20 con juez Neutrino-2; 6/20 junto a Qwen4-35B en ForkMind preset="code") |

| Metrica de rendimiento (Apple M5 Max) | Resultado |
|---|---:|
| Tiempo de carga del modelo | 0,72 s |
| Velocidad de decodificacion solo (enable_thinking=False) | 96,2 tok/s |
| Huella en disco / memoria unificada | 4,7 GB |

## Requisitos de hardware

- Memoria unificada estimada: 4,7 GB para los pesos en cuantizacion MLX 4-bit, mas overhead de KV cache y activaciones; cabe en Macs de 16 GB.
- GPU recomendadas: Apple Silicon (verificado en Apple M5 Max; compatible con cualquier Mac Apple Silicon con suficiente memoria unificada).
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas. No esta pensado para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (libreria principal), `mlx_lm.server` (servidor compatible con OpenAI) y ForkMind v2.0.
- Latencia y throughput: 96,2 tok/s en decodificacion solo en M5 Max; tiempo de carga de 0,72 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolSwarm-9B-MLX-4bit | 9B (sin verificar) | no disponible | Apache 2.0 | MLX 4-bit | Cuantizacion del base; optimizado para Apple Silicon |
| HuggingFaceSwarms/SmolSwarm-9B | 9B | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar |
| Qwen3.5-9B | 9B | no disponible | no disponible en la informacion | no disponible | Modelo del que parte SmolSwarm-9B |

## Limitaciones y advertencias

- Recuento de parametros sin verificar: el tamano de 9B procede del nombre del modelo, no de un recuento confirmado.
- El autor recomienda desactivar el modo thinking para obtener el mejor rendimiento en modo swarm; en otro modo el comportamiento puede degradarse.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- La cuantizacion MLX 4-bit puede introducir perdida de precision frente al modelo base; no se han publicado comparativas de calidad frente al original.
- Formato MLX exclusivo para Apple Silicon: no es directamente usable en CUDA ni en otras plataformas sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de Qwen3.5.
- Los benchmarks publicados son verificaciones locales del autor con conjuntos de evaluacion pequenos (10-20 tareas), por lo que la significacion estadistica es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/SmolSwarm-9B-MLX-4bit
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Repositorio ForkMind: https://github.com/tak633b/forkmind
