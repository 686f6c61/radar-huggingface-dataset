# Xiaolongtao/WebGen-RL-Qwen3.5-9B-pgpo-vanilla-sim09-step9-fsdp

## Resumen

WebGen-RL-Qwen3.5-9B-pgpo-vanilla-sim09-step9-fsdp es un checkpoint intermedio de entrenamiento por refuerzo (RL) publicado por el usuario Xiaolongtao en Hugging Face. No es un modelo listo para inferencia, sino una copia de seguridad de los estados de entrenamiento (pesos del actor, del optimizador y estado extra) en formato FSDP, destinada a reanudar un experimento de RL llamado WebGen-RL a partir del paso global 9 de 20.

El modelo subyacente es Qwen3.5-9B, sobre el que se aplica una variante de policy optimization denominada PGPO en su configuración "vanilla" con una función de recompensa basada en similitud de observación pura con umbral mayor o igual a 0,9 (etiqueta `pgpo_vanilla_sim09`). El repositorio ocupa 109,6 GB, coherente con un checkpoint FSDP con sharding en 8 rangos que almacena pesos, estados del optimizador y datos auxiliares.

Su relevancia es operativa: permite a otros equipos reproducir o continuar el entrenamiento de WebGen-RL sin volver a ejecutar los primeros 9 pasos. Para desarrolladores que buscan un modelo desplegable, este repositorio no es el artefacto adecuado; es material de investigación y reanudación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 9B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint está en formato FSDP sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint FSDP distribuido en 8 rangos (`model_world_size_8_rank_{0..7}.pt`, `optim_world_size_8_rank_{0..7}.pt`, `extra_state_world_size_8_rank_{0..7}.pt`, `data.pt`) |

## Arquitectura y entrenamiento

El repositorio contiene un checkpoint de entrenamiento FSDP (Fully Sharded Data Parallel) del experimento `WebGen-Qwen3.5-9B-pgpo_vanilla_sim09-20261231-101714-191754`, en el paso global 9 de un total de 20. El particionado en 8 rangos (`world_size_8`) indica un entrenamiento distribuido en 8 procesos, con sharding de pesos del actor y de los estados del optimizador.

La metodología de ajuste es PGPO (policy optimization, aparentemente una variante de policy gradient) en configuración "vanilla", con una recompensa basada en similitud de observación pura (`>= 0.9`). La card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas adicionales como RLHF o DPO. El nombre "WebGen" sugiere un entorno de generación web, pero no se detalla en la información disponible.

## Capacidades

- No se documentan capacidades de inferencia específicas en la model card; al tratarse de un checkpoint FSDP intermedio, no está pensado para uso directo.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo o modo de razonamiento explícito.
- Capacidad operativa confirmada: reanudación de entrenamiento RL con `trainer.resume_mode=auto` desde el paso 9.

## Casos de uso

- Reanudación de experimentos RL: cargar el checkpoint en la estructura de directorios del experimento original (`outs/MultiTurn-Experiment/WebGen-Qwen3.5-9B-pgpo_vanilla_sim09-20261231-101714-191754`) y continuar el entrenamiento con `trainer.resume_mode=auto` desde el paso 9.
- Reproducibilidad de investigación: permite a terceros inspeccionar los estados del actor y del optimizador en un punto intermedio para estudiar la dinámica de PGPO.
- Análisis de trayectorias de entrenamiento: los ficheros `optim_*.pt` y `extra_state_*.pt` permiten examinar la evolución de gradientes y estados del optimizador en el paso 9.
- Transferencia de experimentos entre clústeres: el formato FSDP con `world_size_8` facilita migrar el entrenamiento a otro entorno con 8 GPUs.
- Auditoría de la recompensa de similitud: al estar etiquetado con `sim09`, permite verificar el efecto de un umbral de similitud de 0,9 en el comportamiento del actor.
- Base para variantes de PGPO: reutilizar los pesos del actor como inicialización de experimentos con otras funciones de recompensa o hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, ya que es un checkpoint de entrenamiento FSDP; para inferencia habría que consolidar los shards del actor (tamaño aproximado del modelo base: 9B parámetros, lo que supone unos 18 GB en fp16, no confirmado).
- GPU recomendadas: el entrenamiento FSDP con `world_size_8` sugiere 8 GPUs de gama alta (A100 o H100) para reanudar el experimento en su configuración original.
- ¿Cabe en GPU consumer?: no en su formato FSDP; el repositorio completo ocupa 109,6 GB. Como modelo consolidado de 9B sí podría caber en GPUs consumer con cuantización (no se ofrecen ficheros cuantizados).
- Opciones de despliegue: no disponibles para inferencia directa; el checkpoint está pensado para entrenamiento FSDP. No hay pesos GGUF, safetensors consolidados ni integración con vLLM, llama.cpp, Ollama o TGI documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Uso principal |
|---|---|---|---|---|
| WebGen-RL-Qwen3.5-9B-pgpo-vanilla-sim09-step9-fsdp | 9B (según nombre) | No disponible | apache-2.0 | Checkpoint RL FSDP para reanudar entrenamiento |
| Qwen3.5-9B (modelo base) | 9B | No disponible | No disponible en la información | Modelo de inferencia general |
| Otros checkpoints RL de 9B | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables dentro de la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de inferencia: contiene shards FSDP de actor, optimizador y estado extra, sin pesos consolidados ni ficheros cuantizados.
- El repositorio de 109,6 GB requiere descarga y almacenamiento considerables.
- La model card no documenta idiomas, contexto, dataset ni composición del entrenamiento.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- La licencia apache-2.0 se hereda del metadata de Hugging Face; la card no detalla restricciones adicionales del modelo base ni del experimento upstream.
- El checkpoint está en el paso 9 de 20, por lo que el actor puede no estar convergido; usarlo como modelo final es una decisión que requiere validación propia.
- No hay descargas ni likes previos, ni ejemplos de uso más allá del comando de reanudación.

## Enlaces

- Hugging Face: https://huggingface.co/Xiaolongtao/WebGen-RL-Qwen3.5-9B-pgpo-vanilla-sim09-step9-fsdp
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
