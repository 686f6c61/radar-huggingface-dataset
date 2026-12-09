# parkjo/Qwen2.5-Math-1.5B_dapo_rollout_8_kl_True_0.001_20260707_232754

## Resumen

Este repositorio contiene checkpoints intermedios de un entrenamiento de aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen2.5-Math-1.5B, un transformer denso de 1.500 millones de parametros especializado en matematicas y desarrollado originalmente por el equipo Qwen de Alibaba. El autor del repositorio, identificado como parkjo, ha publicado los pesos en bruto generados por la libreria verl (Volcengine) durante una ejecucion de RL, sin fusionar ni empaquetar como modelo listo para inferencia.

El nombre del repositorio codifica la configuracion del experimento: la variante de RL empleada es DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization), con 8 rollouts por prompt, con termino de divergencia KL activado y un coeficiente KL de 0,001, ademas de una marca temporal de la ejecucion (20260707_232754). Se conservan los pasos 50, 100, 150, 200 y 250 del entrenamiento.

Es relevante para investigadores que quieran reproducir, auditar o continuar experimentos de RL para razonamiento matematico con verl, pero no es un modelo utilizable directamente: los pesos estan en formato de shards FSDP en fp32 y requieren un paso de fusion previo. No hay model card descriptiva, ni resultados de evaluacion, ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-Math-1.5B) |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Math-1.5B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (los checkpoints se guardan en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | shards FSDP `.pt` (fp32) por paso; requiere fusion con verl.model_merger para obtener pesos Hugging Face |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Math-1.5B, un transformer decoder-only denso de 1.500 millones de parametros afinado por Qwen para tareas de razonamiento matematico. Sobre esta base, el autor ha aplicado un entrenamiento de RL con la libreria verl, usando el algoritmo DAPO con 8 rollouts por prompt y una penalizacion KL de coeficiente 0,001. El entrenamiento se ejecuto con FSDP en un unico nodo (world size 1) y se guardaron cinco checkpoints intermedios (pasos 50 a 250).

Los checkpoints incluyen el estado del actor en fp32, el estado del scheduler de learning rate y del generador aleatorio, la configuracion y el tokenizer en formato Hugging Face, y el estado del dataloader. No se guardo el estado del optimizador, lo que limita la reanudacion exacta del entrenamiento. Para obtener un modelo inferible es necesario ejecutar el fusionador de verl (`python -m verl.model_merger merge --backend fsdp --local_dir global_step_N/actor --target_dir <out>`).

## Capacidades

- Generacion de texto y razonamiento matematico, heredados del modelo base Qwen2.5-Math-1.5B.
- Resolucion de problemas aritmeticos y algebraicos de tipo competicion, presumiblemente reforzada por el entrenamiento RL con DAPO.
- Capacidad de generar cadenas de razonamiento paso a paso (chain-of-thought), segun el comportamiento tipico del modelo base.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el entrenamiento RL con multiples rollouts sugiere enfasis en razonamiento, pero no hay documentacion.
- Capacidades multilingues: no disponible.
- Modo thinking explicito, vision o audio: no disponible.

## Casos de uso

- Investigacion en RL para matematicas: usar los checkpoints para analizar la evolucion del modelo a lo largo de los pasos 50-250 y estudiar el efecto de DAPO con distintos coeficientes KL.
- Reproduccion de experimentos con verl: el repositorio documenta la configuracion exacta (rollouts, KL, pasos) para replicar el pipeline en otros modelos base.
- Punto de partida para fine-tuning posterior: tras fusionar un checkpoint, se puede continuar el ajuste supervisado o RL sobre tareas matematicas especificas.
- Evaluacion comparativa de algoritmos de RL: comparar estos checkpoints DAPO con variantes PPO o GRPO sobre el mismo modelo base para medir diferencias en precision matematica.
- Generacion de datos sinteticos de razonamiento: un checkpoint fusionado puede emplearse para producir soluciones paso a paso que sirvan como datos de entrenamiento para modelos menores.
- Docencia e investigacion academica: estudiar como evoluciona la capacidad de razonamiento de un modelo de 1.500 millones de parametros bajo RL, con checkpoints intermedios disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para estos checkpoints en bruto; para el modelo base de 1.500 millones en fp16 se estiman en torno a 3-4 GB de pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base cuantizado o en fp16; para el entrenamiento RL con verl y FSDP se requiere al menos una GPU con memoria suficiente para el estado del actor en fp32 y los rollouts (tipicamente A100 o H100).
- Cabe en GPU de consumo: si, el modelo base de 1.500 millones cabe en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se cuantice o se use fp16.
- Opciones de despliegue: tras fusionar los checkpoints, vLLM, llama.cpp, Ollama o TGI pueden servir el modelo; los checkpoints en bruto solo se cargan con verl.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| parkjo/Qwen2.5-Math-1.5B_dapo_rollout_8_kl_True_0.001 | 1.500 M | no disponible | no disponible | Checkpoints en bruto, requiere fusion |
| Qwen/Qwen2.5-Math-1.5B | 1.500 M | no disponible en esta ficha | no disponible en esta ficha | Modelo base listo para uso |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | no disponible en esta ficha | no disponible en esta ficha | Modelo destilado listo para uso |

La comparativa se limita a modelos de tamano similar orientados a matematicas; no hay datos de rendimiento publicados para este repositorio que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Los checkpoints no son utilizables directamente: requieren fusion con verl.model_merger y conversion a safetensors o similar.
- No se guardo el estado del optimizador, por lo que no es posible reanudar el entrenamiento de forma exacta.
- No hay licencia declarada, lo que impide asumir derechos de uso comercial.
- No hay model card descriptiva ni evaluacion de sesgos, alucinacion o calidad.
- El modelo base esta especializado en matematicas; su rendimiento en tareas generales de lenguaje puede ser limitado.
- El entrenamiento RL con DAPO puede introducir comportamientos degenerados o sobreajuste a la distribucion de recompensas si no se valida.
- Al ser checkpoints intermedios (pasos 50-250), el rendimiento puede no ser optimo ni estable.
- No hay informacion sobre idiomas soportados; el modelo base esta orientado principalmente a ingles y chino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/parkjo/Qwen2.5-Math-1.5B_dapo_rollout_8_kl_True_0.001_20260707_232754
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Libreria verl: https://github.com/volcengine/verl
