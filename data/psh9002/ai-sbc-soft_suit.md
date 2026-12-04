# psh9002/ai-sbc-soft_suit

## Resumen

`ai-sbc-soft_suit` es un conjunto de checkpoints de políticas de locomoción para el robot humanoide SOMA23, entrenados con el framework ProtoMotions (commit upstream `ad3be4d`) sobre el backend de simulación Newton 1.0.0. No se trata de un modelo de lenguaje ni de un modelo generativo de propósito general, sino de pesos de control motor (control policies) pensados para ser cargados por el motor de inferencia de ProtoMotions y ejecutados en simulación física.

El repositorio contiene dos políticas diferenciadas. La primera, bajo `tracker/`, es un motion tracker basado en la red `mimic/mlp.py` de ProtoMotions, entrenado hasta el epoch 13030, cuyo objetivo es replicar movimientos de referencia. La segunda, bajo `steer_amp_fwd/`, implementa una política de seguimiento de comandos de velocidad y dirección combinando el módulo `steering/mlp.py` con un kernel de recompensa propio (`somawalk_ext/`) que añade un término de avance en el eje −Y, entrenada hasta el epoch 1530.

El interés de esta publicación es acotado: sirve como referencia reproducible de entrenamiento de políticas de locomoción con ProtoMotions y Newton, pero carece de model card estándar de Hugging Face (sin pipeline, idiomas ni licencia declarados), no incluye los ficheros de movimiento necesarios para la inferencia y su tamaño de repositorio (0,3 GB) corresponde a los checkpoints, no a pesos de red neuronal convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas MLP de control motor sobre ProtoMotions (motion tracker `mimic/mlp.py` y steering `steering/mlp.py`); no es un transformer |
| Parametros totales | no disponible (no se declara el recuento de parámetros de las MLP) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`last.ckpt`) acompañados de `resolved_configs.json` y `experiment_config.py` |

## Arquitectura y entrenamiento

Las dos políticas son perceptrones multicapa (MLP) definidos en el código upstream de ProtoMotions: `mimic/mlp.py` para el motion tracker y `steering/mlp.py` para la política de steering. El entrenamiento se realizó con el simulador Newton 1.0.0 como único backend (`--simulator newton`), sobre el robot SOMA23, con Python 3.11, torch 2.7.0+cu128, `warp-lang==1.12.0` y `mujoco==3.5.0`. El tracker alcanzó el epoch 13030 y la política de steering con AMP el epoch 1530, lo que sugiere un régimen de entrenamiento mucho más largo en la tarea de imitación que en la de seguimiento de comandos.

La innovación destacable es el kernel de recompensa propio incluido en `somawalk_ext/`, que añade al objetivo de steering un término de avance en el eje −Y. La política `steer_amp_fwd` combina comandos de velocidad y dirección con AMP (Adversarial Motion Priors), de modo que el comportamiento resultante se ajusta a las distribuciones de movimiento de referencia. No se documentan en la información disponible el número de tokens, la composición de dataset ni fases de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Seguimiento de movimiento de referencia (motion tracking) para el humanoide SOMA23 mediante la política `tracker/`.
- Locomoción dirigida por comandos de velocidad y dirección mediante `steer_amp_fwd/`, con recompensa de avance en el eje −Y.
- Ejecución en simulación física con el backend Newton 1.0.0 a través de `protomotions/inference_agent.py`.
- Evaluación headless con `--headless --full-eval` y ejecución paralela con `--num-envs` (16 entornos en el ejemplo de la model card).
- No soporta tool calling, function calling, razonamiento multi-step, capacidades multilingües ni modalities de texto, visión o audio.

## Casos de uso

- Investigación en locomoción de humanoides: cargar `tracker/last.ckpt` con un MotionLib `.pt` de marcha hacia delante para reproducir y analizar el comportamiento del robot SOMA23 en simulación.
- Evaluación comparativa de backends de simulación: usar las políticas como referencia reproducible para contrastar Newton 1.0.0 frente a otros simuladores en tareas de tracking.
- Desarrollo de recompensas personalizadas: tomar `somawalk_ext/` como base para experimentar con kernels de recompensa que modifiquen la dirección preferente de avance.
- Benchmarking de control dirigido por comandos: emplear `steer_amp_fwd/` para medir la respuesta del robot ante consignas de velocidad y dirección en 16 entornos paralelos.
- Reproducción de experimentos: reentrenar o afinar las políticas partiendo de `resolved_configs.json` y `experiment_config.py`, que son requisito para cargar los checkpoints.
- Docencia y formación en RL para robótica: ilustrar el flujo completo de ProtoMotions (entrenamiento, checkpointing, inferencia headless) con un caso concreto y versiones de dependencias fijadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de MLP de control y no de un modelo de lenguaje, el consumo vendrá dominado por el simulador Newton y el número de entornos paralelos, no por los pesos.
- GPU recomendadas: no disponible en la información; se requiere una GPU compatible con torch 2.7.0+cu128 y con Newton 1.0.0.
- Viabilidad en GPU de consumo: no confirmada; depende de los requisitos de Newton y `warp-lang`, no declarados en la model card.
- Opciones de despliegue: `protomotions/inference_agent.py` con `--simulator newton`; no se contemplan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; el ejemplo de la model card usa `--num-envs 16`, pero no se aportan cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de ProtoMotions para SOMA23 ni referencias a otros checkpoints con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier uso fuera del control motor en simulación es inadecuado.
- Los checkpoints requieren los ficheros `resolved_configs.json` y `experiment_config.py` de la misma carpeta para poder cargarse.
- No se incluyen los ficheros de movimiento: es necesario aportar un MotionLib `.pt` de marcha hacia delante para SOMA23, que el autor no distribuye.
- Dependencias muy específicas y fijadas (ProtoMotions `ad3be4d`, Newton 1.0.0, `warp-lang==1.12.0`, `mujoco==3.5.0`, torch 2.7.0+cu128); desviarse de ellas puede romper la carga o el comportamiento.
- Licencia no declarada: no puede asumirse permiso de uso comercial ni redistribución.
- Sin pipeline, idiomas ni métricas declaradas; no hay evidencia publicada de robustez fuera del entorno de entrenamiento (simulación Newton).
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validación externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psh9002/ai-sbc-soft_suit
