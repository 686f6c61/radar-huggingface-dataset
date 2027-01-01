# rl-rollouts/Qwen3-1.7B-Base-KnK-MaxRL

## Resumen

Checkpoint final (paso 1000) de un ajuste fino por refuerzo del modelo Qwen3-1.7B-Base, publicado por el usuario `rl-rollouts`. Se trata de la politica final de un entrenamiento online con MaxRL sobre la tarea de logica "Knights and Knaves" (caballeros y escuderos), llevado a cabo como parte del trabajo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*. El modelo deriva directamente de `Qwen/Qwen3-1.7B-Base`, el modelo base denso de 1,7 mil millones de parametros de la familia Qwen3, con arquitectura transformer causal y licencia Apache 2.0.

Su interes no es tanto como modelo de proposito general, sino como artefacto experimental reproducible de investigacion en RL: permite examinar como cambia un modelo base pequeno tras 1000 pasos de optimizacion de politica sobre una tarea de razonamiento restringida. Incluye el conjunto de rollouts asociados para replicar analisis. Con 1.720.574.976 parametros de pesos completos y un repositorio de 3,5 GB, es un modelo ligero y desplegable en consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (heredada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la hereda de Qwen3-1.7B-Base; no se indica en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; cuantificacion posterior no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 1.720.574.976 parametros, resultado de aplicar un ajuste fino por refuerzo online (MaxRL) sobre el modelo base Qwen3-1.7B-Base. El checkpoint corresponde al `global_step_1000/actor/huggingface` exportado desde un entrenamiento gestionado con verl, y representa el ultimo paso reportado en el articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*.

El dominio de entrenamiento es la tarea "Knights and Knaves", un clasico problema de razonamiento logico en el que los agentes deben deducir identidades a partir de enunciados. No se documentan en la informacion proporcionada el numero de tokens, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO. La innovacion tecnica destacable es el propio algoritmo MaxRL en modo online, junto con la publicacion de todos los rollouts asociados para permitir analisis reproducibles del proceso de aprendizaje.

## Capacidades

- Generacion de texto y razonamiento logico basico, heredados del modelo base Qwen3-1.7B-Base.
- Capacidad reforzada especificamente en la tarea de "Knights and Knaves", donde el ajuste por refuerzo busca mejorar la precision en deduccion de identidades.
- Generacion autoregresiva estandar mediante la API de `transformers` (`AutoModelForCausalLM`).
- Soporte de tool calling, agentes, modo thinking o vision: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion academica de experimentos de RL: sirve como politica final de referencia para replicar los resultados de MaxRL y comparar curvas de aprendizaje.
- Analisis de trayectorias de entrenamiento: junto con el dataset `Qwen3-1.7B-Base-KnK-MaxRL-rollouts`, permite estudiar el efecto de los rollouts sobre las decisiones del modelo en tareas logicas.
- Investigacion en razonamiento logico: permite evaluar como un modelo de 1,7B afronta problemas de "Knights and Knaves" tras 1000 pasos de RL.
- Prototipado de algoritmos de RL en entornos ligeros: su tamano reduzca el coste computacional para iterar sobre recompensas, exploration strategies o filtros de rollouts.
- Estudio de deriva de comportamiento: comparar el modelo base con esta version para medir cambios de distribucion y posibles efectos colaterales de la optimizacion.
- Base para ajustes posteriores especificos: al estar en formato safetensors compatible con `transformers`, puede reutilizarse como punto de partida para nuevas etapas de ajuste fino supervisado o RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) puede requerir del orden de 4-6 GB; en fp16/bf16 aproximadamente 3,5-4 GB; con cuantizacion de 8 bits o 4 bits, en torno a 1,5-2,5 GB (valores estimados a partir del numero de parametros; no publicados por el autor).
- GPU recomendadas: destaca especialmente en GPUs de consumo como RTX 3060 (12 GB), RTX 4070/4090, y GPUs de datacenter como A10G, A100 o H100 si se buscan mayores tasas de throughput.
- Cabe en GPU de consumo: si, en GPUs con al menos 8 GB en fp16 y en GPUs desde 6 GB usando cuantizacion.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte oficial documentado en la model card); compatibilidad con vLLM, llama.cpp u Ollama no esta documentada, aunque al ser compatible con safetensors y arquitectura Qwen3 puede exportarse a GGUF y cargarse en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad en HF | Rendimiento |
|---|---|---|---|---|---|
| rl-rollouts/Qwen3-1.7B-Base-KnK-MaxRL | 1.720.574.976 | no disponible | apache-2.0 | si | no disponible |
| Qwen/Qwen3-1.7B-Base | ~1.720 millones | no disponible en la informacion extraida | apache-2.0 | si | benchmarks oficiales de Qwen3 no consultados en esta ficha |
| Otros modelos densos de ~1,7B en la familia Qwen3 | arquitectura similar | heredada | apache-2.0 | si | no disponible |

Nota: el modelo solo ha recibido ajuste RL sobre "Knights and Knaves", por lo que su comportamiento general puede diferir del modelo base. No se dispone de comparativas cuantitativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion; no se garantiza su robustez en dominios distintos al de entrenamiento.
- Al derivar de Qwen3-1.7B-Base, puede heredar sesgos y tasas de alucinacion propias del modelo base.
- Capacidades multilingues y de idioma no documentadas; se recomienda validar antes de usar en produccion.
- Sin benchmarks oficiales: no se puede afirmar mejora de capacidades generales mas alla de la tarea especifica.
- Riesgo de sobreespecializacion al haber entrenado con recompensa sobre una unica tarea.
- Licencia Apache 2.0, permite uso comercial; debe cumplirse la atribucion de la licencia.
- No se ha documentado compatibilidad cuantizada ni soporte en vLLM/Ollama; deberia validarse antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-KnK-MaxRL
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-KnK-MaxRL-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
