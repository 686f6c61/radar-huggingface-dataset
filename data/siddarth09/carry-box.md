# Siddarth09/Carry-Box

## Resumen

Carry-Box es una política de control mediante aprendizaje por refuerzo (PPO) para el robot humanoide Unitree G1 de 29 grados de libertad, equipado con manos de goma y sin pinza. El modelo resuelve una tarea de locomoción y manipulación combinada (loco-manipulation): recoger, transportar y depositar una caja de 0,336 × 0,336 × 0,340 m y entre 1,5 y 4,5 kg mediante un abrazo corporal, en el que manos, antebrazos y torso presionan la caja contra el cuerpo. Lo desarrolla Siddarth09 y se entrena en mjlab sobre MuJoCo Warp.

El modelo es una política de seguimiento de movimiento (motion tracking) que consume una observación de 175 dimensiones —incluyendo la referencia de movimiento, la pose de la caja y el estado propioceptivo del robot— y produce 29 acciones de posición articular a 50 Hz. Se distribuye principalmente como `policy.onnx` (actor con normalizador de observaciones integrado) y `actor.pt` (pesos del actor en formato RSL-RL 5.2). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia no está declarada.

Es relevante como ejemplo de política de manipulación de cuerpo completo para humanoides con contacto no prensil, un problema difícil por la necesidad de mantener la caja estable contra el torso mientras se camina. No obstante, se trata de un artefacto de investigación: la política usa estado privilegiado de simulación, no se ha destilado a un estudiante desplegable en hardware y no se ha validado en un robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (actor 175 → 1024 → 512 → 256 → 128 → 29, activación ELU); crítico asimétrico de 340 entradas; entrenamiento PPO con RSL-RL 5.2 |
| Parámetros totales | no disponible (el tamaño del repositorio es de 0,0 GB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible; exportación a ONNX en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), PyTorch (`actor.pt`, RSL-RL 5.2 `MLPModel`) y JSON de configuración (`io_layout.json`, `params/`) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa que mapea una observación de 175 dimensiones a 29 acciones articulares. La observación incluye el comando de referencia (58 dimensiones con posiciones y velocidades articulares de referencia), la orientación del torso de referencia (6), la velocidad angular de la base (3), posiciones y velocidades articulares relativas al estado por defecto (29 + 29), la acción previa (29), la gravedad proyectada en el marco de la base (3), la pose de referencia de la caja en el marco del cuerpo (9) y la pose real de la caja en el marco del cuerpo (9), esta última privilegiada porque proviene del estado exacto del simulador. La acción se convierte en consigna articular mediante `q_target = default_joint_pos + action_scale * action`, en el orden de `io_layout.json`, a 50 Hz y con actuadores PD.

El entrenamiento usa PPO con RSL-RL 5.2 sobre 4096 entornos paralelos, con 43.500 iteraciones repartidas en cuatro ejecuciones consecutivas con warm-start, aproximadamente 55 horas en una GPU de portátil RTX 5060. El crítico es asimétrico (340 entradas, incluyendo fuerzas de contacto de brazos y torso). El modelo del G1 emplea actuadores de pierna identificados por sistema y escalas de ganancia en los brazos, con cintura nominal. La aleatorización de dominio cubre ganancias PD, armature, pérdida por fricción y amortiguación, retardos de actuador de 0 a 20 ms, fricción de pies, brazos y caja, masa de la caja con currículo hasta 1,5–4,5 kg, desplazamiento del centro de masas de la pelvis y empujones de velocidad cada 1–3 s. El 30 % de los episodios comienzan a mitad de transporte con la caja en brazos; el resto empieza antes del agarre, con la caja desplazada ±0,10 m y rotada ±15°.

## Capacidades

- Seguimiento de movimiento de referencia para el Unitree G1 de 29 grados de libertad con manos de goma y sin pinza.
- Agarre de tipo abrazo corporal (bear hug): manos, antebrazos y torso presionan la caja contra el cuerpo.
- Recogida, transporte y depósito de una caja de 0,336 × 0,336 × 0,340 m y entre 1,5 y 4,5 kg.
- Locomoción con carga mientras se mantiene la sujeción no prensil.
- Robustez a perturbaciones simuladas: empujones de velocidad cada 1–3 s, retardos de actuador de 0 a 20 ms y variaciones de fricción y masa.
- Inferencia determinista (media de la acción) exportable a ONNX con normalizador de observaciones integrado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en loco-manipulación de humanoides: sirve como política de referencia para estudiar el contacto no prensil entre torso, brazos y objeto en simuladores como MuJoCo Warp.
- Desarrollo de pipelines de destilación: al ser una política maestra con estado privilegiado, es el punto de partida natural para entrenar un estudiante que use solo observaciones disponibles en hardware.
- Evaluación de robustez en simulación: los parámetros de aleatorización de dominio documentados permiten reproducir barridos de fricción, masa y retardo para medir márgenes de estabilidad.
- Benchmarking de controladores para el Unitree G1: la interfaz ONNX de 175 a 29 dimensiones facilita comparar políticas sobre la misma plataforma simulada.
- Generación de datos sintéticos de manipulación: los rollouts en MuJoCo pueden alimentar el entrenamiento de modelos de percepción o de mundo para tareas de carga.
- Docencia en robótica con refuerzo: el repositorio incluye la configuración resuelta del entrenamiento (`params/`) y un vídeo de rollout, lo que facilita reproducir el experimento con `pixi run play boxcarry_policy/actor.pt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de entrenamiento (no una evaluación independiente), medidas en las últimas 100 iteraciones con aleatorización activa y solo sobre episodios que comenzaron antes del agarre:

| Métrica | Valor |
|---|---|
| Pasos con la caja separada del suelo (esquina más baja > 10 cm) | 0,374 |
| Episodios con elevación exitosa y mantenimiento de 1 s | 0,520 |
| Pasos con ≥ 2 eslabones no manuales sobre la caja elevada | 0,339 |
| Error de seguimiento de posición corporal | 3,2 cm |

El autor indica que aún no se ha ejecutado una evaluación de 500 episodios sobre el sujeto reservado (intervalos de confianza de Wilson al 95 %, taxonomía de fallos, ablación de la observación de caja y segunda semilla).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor es una MLP pequeña (entrada 175, salida 29) y el repositorio ocupa 0,0 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer, aunque no se publica una cifra concreta.
- GPU recomendadas para inferencia: cualquiera compatible con ONNX Runtime o PyTorch; no se especifican modelos.
- GPU para entrenamiento: el autor reporta aproximadamente 55 horas en una RTX 5060 de portátil con 4096 entornos paralelos.
- Cabe en GPU consumer: sí, según el tamaño del artefacto; no se detalla el consumo exacto.
- Opciones de despliegue: ONNX Runtime (`policy.onnx`) o PyTorch/RSL-RL (`actor.pt`); la simulación se ejecuta con el repositorio del autor mediante `pixi run play boxcarry_policy/actor.pt`.
- Latencia y throughput: no disponibles; la política opera a 50 Hz en simulación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de loco-manipulación para el Unitree G1 ni datos que permitan una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La política usa estado privilegiado de simulación (pose exacta de la caja) no disponible en hardware real.
- No se ha realizado destilación a un estudiante desplegable en el robot físico.
- No hay validación en hardware: todos los resultados son de simulación.
- Las métricas publicadas son de entrenamiento, no una evaluación independiente; la evaluación de 500 episodios sobre el sujeto reservado está pendiente.
- Depende de una referencia de movimiento (clip de DiPLO anclado a la caja); sin ella la política no opera.
- El dataset de referencia DiPLO está restringido (gated) y su licencia no se declara; los archivos derivados no se incluyen en el repositorio.
- La licencia del propio modelo no está disponible, por lo que no puede confirmarse el uso comercial.
- Riesgo de sobreajuste al simulador: la transferencia a hardware no está demostrada y los parámetros de aleatorización no garantizan robustez física.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/Siddarth09/Carry-Box
- Dataset DiPLO: https://huggingface.co/datasets/Atarilab/diplo-dataset
- Repositorio de código y entrenamiento: el enlace figura en la model card como `<GITHUB_REPO_URL>` y no está resuelto en la información disponible.
- Vídeo de rollout: `media/heldout_sub7_model_43499.mp4` dentro del repositorio de Hugging Face.
