# tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1

## Resumen

Hy-Embodied-Apexio-1.0-s-rynn1.1 es un checkpoint preentrenado del modelo de robotica Hy-Embodied-Apexio-1.0, desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team. Se trata del nucleo PerAction de la familia, en su variante de tamano `s`, acoplado a un VLM de cognicion (Cognition-Sys1) basado en RynnBrain1.1-2B. El modelo resuelve el problema de la generalizacion entre morfologias roboticas: se entrena desde cero sobre un espacio compartido de estado-accion de 100 dimensiones denominado `pose100`, que cubre cuerpo completo, de modo que sirve como punto de partida para postentrenar en un robot concreto.

La arquitectura combina un Mixture-of-Transformers con expertos diferenciados de percepcion, accion y prediccion (1.46B parametros en el nucleo PerAction) y un VLM de 2B que se lee como 32 tokens de registro en secuencia. El modelo total pesa unos 3.39B parametros y ocupa 6.9 GB en el repositorio (bf16). Su relevancia actual radica en que separa la cognicion (fuera del bucle de control, con los goal tokens cacheados) de la accion rapida (17.5 ms de latencia por accion), lo que permite despliegues de control en tiempo real.

La licencia es Apache-2.0 y el formato de pesos es safetensors (bf16, format_version 4). No es un modelo de proposito general: es un modelo de robotica orientado a postentrenamiento, no a inferencia directa sin adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (nucleo PerAction) + VLM Cognition-Sys1 (RynnBrain1.1-2B) |
| Parametros totales | 3.394.456.072 (3,39B) |
| Parametros activos | 1,46B en el nucleo PerAction (no se especifica el regimen de activacion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, format_version 4) |

## Arquitectura y entrenamiento

El nucleo PerAction es un Mixture-of-Transformers de anchura 1024 y profundidad 28 (16 cabezas de atencion), con expertos de Percepcion, Accion y Prediccion y multiplicadores de FFN de 4, 6 y 2 respectivamente, sumando 1.46B parametros. La componente Cognition-Sys1 es el VLM RynnBrain1.1-2B, que se lee como 32 tokens de registro dentro de la secuencia; se entrena con el embedding de vocabulario congelado y una tasa de aprendizaje de 0,1x, y sus goal tokens se cachean fuera del bucle de control.

El modelo se entrena desde cero sobre el espacio de estado-accion `pose100` de 100 dimensiones compartido por todas las morfologias de preentrenamiento. El autor indica que emplea flow-matching (etiqueta `flow-matching` en la model card) y que el checkpoint es preentrenado, con las cabezas de lectura inicializadas de cero para el postentrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El proceso de postentrenamiento en un robot concreto se realiza recortando las proyecciones de 100 dimensiones al cuerpo del robot (`apexio-peraction checkpoint init --embodiment`) y entrenando con demostraciones en formato LeRobot v3.

## Capacidades

- Generacion de acciones de control para robots en un espacio de estado-accion de 100 dimensiones (`pose100`) de cuerpo completo.
- Razonamiento perceptual y de objetivos mediante el VLM Cognition-Sys1 (RynnBrain1.1-2B), con goal tokens cacheados fuera del bucle de control.
- Control de baja latencia: 17.5 ms por accion en la variante `s`.
- Prediccion de estados futuros mediante el experto de Prediccion (FFN multiplier 2).
- Postentrenamiento y adaptacion a morfologias concretas mediante recorte de proyecciones (`--embodiment`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generica de texto; el diseno es de agente encarnado.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales: modelo encarnado de cuerpo completo, con arquitectura de expertos separados para percepcion, accion y prediccion.

## Casos de uso

- Postentrenamiento en un robot manipulador de proposito general: se recortan las proyecciones de 100 dimensiones al cuerpo del robot con `apexio-peraction checkpoint init --embodiment` y se entrena con demostraciones propias en LeRobot v3, aprovechando el preentrenamiento sobre `pose100` para reducir el volumen de datos necesario.
- Manipulacion bimanual en simulacion (RoboTwin 2.0): el repositorio incluye la receta de postentrenamiento para `robotwin_joint14`, de modo que el modelo sirve como inicializacion para tareas de manipulacion en el simulador antes de transferir a hardware real.
- Control en bucle cerrado de baja latencia: con 17.5 ms por accion en la variante `s`, el nucleo PerAction es adecuado para bucles de control en tiempo real donde la cognicion (goal tokens) se cachea y no se recalcula en cada paso.
- Robotica de cuerpo completo: el espacio `pose100` cubre cuerpo entero, por lo que el modelo es aplicable a robots humanoides o con extremidades articuladas, no solo a brazos manipuladores.
- Investigacion en world models encarnados: el experto de Prediccion permite estudiar la anticipacion de estados futuros y su uso en planificacion de acciones.
- Evaluacion comparativa de arquitecturas de cognicion: la familia ofrece variantes con distintos Cognition-Sys1 (HY-Embodied-0.5, RynnBrain1.1-2B, UMT5-small-trim32k) sobre el mismo nucleo PerAction, lo que permite aislar el efecto del componente de cognicion en el rendimiento final.
- Prototipado de agentes encarnados interactivos: el diseno "always-on" y la separacion cognicion/accion facilitan experimentos de operacion interactiva continua con un VLM como planificador de alto nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6.9 GB en bf16 (3,39B parametros). En bf16 se requieren aproximadamente 7 GB de pesos mas overhead de activaciones; no se proporcionan cifras de activaciones.
- GPU recomendadas: no disponibles en la informacion. El ejemplo de carga usa `device="cuda"` y `dtype=torch.bfloat16`, y el postentrenamiento se lanza con `torchrun --nproc_per_node 8`, lo que implica un nodo de 8 GPU para entrenamiento.
- Cabe en GPU de consumo: probablemente si en GPU con 12-16 GB o mas en bf16, pero no se confirma en la informacion disponible.
- Opciones de despliegue: paquete propio `apexio-peraction` (`pip install -e "packages/apexio-peraction[train]"`) desde el repositorio GitHub de Hy-Embodied-Apexio-1.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17.5 ms por accion para la variante `s` (dato de la tabla de familia). No se informa de throughput.
- Dependencia adicional: el encoder DINOv3 es un repositorio con acceso restringido (gated) que requiere iniciar sesion con `hf auth login` desde una cuenta con acceso concedido por Meta.

## Comparativa con modelos similares

| Modelo | Tier | Cognition-Sys1 | Parametros PerAction | Latencia de accion | Licencia |
|---|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 | nano | HY-Embodied-0.5 (entrenado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | HY-Embodied-0.5 (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 (este) | s | RynnBrain1.1-2B (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | UMT5-small-trim32k (congelado) | 0,47B | 7,8 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-s-umt5 | s | UMT5-small-trim32k (entrenado) | 1,46B | 17,5 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-umt5 | m | UMT5-small-trim32k (congelado) | 3,26B | 28,1 ms | Apache-2.0 |
| Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin | m | HY-Embodied-0.5 (entrenado) | 3,26B | 28,1 ms | Apache-2.0 |

La comparativa con modelos de robotica de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo listo para inferencia directa: las cabezas de lectura se inicializan de cero y requiere postentrenamiento en el robot objetivo antes de usarse en produccion.
- El espacio de accion es `pose100` (100 dimensiones de cuerpo completo); si el robot tiene una morfologia distinta es imprescindible recortar las proyecciones con `apexio-peraction checkpoint init --embodiment`.
- La longitud de contexto no esta disponible, por lo que no se puede evaluar su comportamiento en secuencias largas.
- Los idiomas soportados no estan disponibles; no se puede asumir cobertura multilingue.
- No se han publicado benchmarks en la informacion disponible, lo que impide verificar el rendimiento frente a alternativas.
- Dependencia de un repositorio con acceso restringido (DINOv3 de Meta): sin acceso concedido no se puede ejecutar el pipeline completo.
- Riesgo de alucinacion del componente VLM (RynnBrain1.1-2B) en la generacion de objetivos: los goal tokens se cachean fuera del bucle de control, pero errores en esa fase pueden propagarse a la politica de accion.
- El postentrenamiento de referencia se lanza con 8 GPU (`torchrun --nproc_per_node 8`), lo que implica requisitos de computo elevados para el ajuste.
- La licencia Apache-2.0 permite uso comercial, pero el acceso al encoder DINOv3 puede estar sujeto a los terminos de Meta.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni si hubo RLHF/DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-rynn1.1
- Coleccion de la familia: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Paper (arXiv): https://arxiv.org/abs/2612.13810
- Repositorio de codigo: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Documentacion de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
- Pagina del proyecto: https://tairos.tencent.com/openSourceModels/hy-embodied-apexio-1.0
- Checkpoint hermano s-hy05: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-s-hy05
- Checkpoint postentrenado RoboTwin: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-m-hy05-RoboTwin
