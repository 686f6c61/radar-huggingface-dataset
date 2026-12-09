# pinklab-art/pl2m-experiment-checkpoints

## Resumen

pl2m-experiment-checkpoints es un repositorio de checkpoints de experimentos del proyecto PL-2 M, publicado por el usuario pinklab-art. No se trata de un modelo unico, sino de una coleccion de 31 directorios, cada uno correspondiente al ultimo checkpoint de una ejecucion de entrenamiento que no se ha publicado como repositorio independiente. Los pesos y configuraciones se distribuyen en formato safetensors, sin estado de optimizador, scheduler ni RNG.

El contenido se divide en dos familias. Por un lado, los directorios `groot_*` son fine-tunes del modelo `nvidia/GR00T-N1.7-3B`, un modelo de vision-lenguaje-accion (VLA) de NVIDIA orientado a robotica, sujeto a la NVIDIA Open Model License. Por otro, los directorios `act_*` son politicas ACT (Action Chunking Transformer) del ecosistema LeRobot, con licencia CC BY-NC 4.0. Ademas, hay directorios `ro*` y `scratch_ro3` cuyo contenido exacto no se detalla en la informacion disponible.

La relevancia de este repositorio es fundamentalmente de trazabilidad y reproducibilidad para el proyecto PL-2 M: permite acceder a los checkpoints intermedios y variantes de experimentos de robotica que no justificaron un repositorio propio. No es un modelo para uso general, sino material de investigacion en aprendizaje por imitacion y politicas roboticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los `groot_*` derivan de GR00T-N1.7-3B, VLA; los `act_*` son politicas ACT) |
| Parametros totales | no disponible (GR00T-N1.7-3B tiene 3B por su nombre, pero no se confirma en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (runs `groot_*`); CC BY-NC 4.0 (runs `act_*`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de los checkpoints. Los directorios `groot_*` son fine-tunes de `nvidia/GR00T-N1.7-3B`, un modelo de vision-lenguaje-accion de NVIDIA, lo que implica una arquitectura multimodal que combina percepcion visual, comprension del lenguaje y generacion de acciones motoras. Los directorios `act_*` corresponden a politicas ACT (Action Chunking Transformer) del ecosistema LeRobot, que predicen secuencias de acciones (chunks) a partir de observaciones visuales y estado del robot.

No se especifican en la informacion el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Los nombres de los directorios sugieren variantes experimentales: sufijos como `_cued`, `_masked`, `_annealed`, `_scratch_checkpoint-90000_annealed` o `_w78k`/`_w120k` apuntan a configuraciones de enmascarado, senales de cue, annealing de learning rate y ventanas de entrenamiento de 78k o 120k pasos, respectivamente. Los checkpoints publicados han eliminado el estado de optimizador, scheduler y RNG, por lo que solo permiten inferencia o reanudacion parcial, no una reanudacion exacta del entrenamiento.

## Capacidades

- Generacion de acciones roboticas: los checkpoints `groot_*` y `act_*` estan disenados para control de robots a partir de observaciones visuales.
- Percepcion visual-lenguaje: los modelos derivados de GR00T-N1.7-3B integran entrada visual y lenguaje para condicionar el comportamiento.
- Aprendizaje por imitacion: las politicas ACT predicen chunks de acciones a partir de demostraciones.
- Experimentacion con enmascarado y cue: las variantes `_masked` y `_cued` sugieren capacidades de condicionamiento especifico durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible para uso general.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): vision en el contexto de robotica; el resto no disponible.

## Casos de uso

- Investigacion en aprendizaje por imitacion: usar los checkpoints `act_*` como linea base reproducible en experimentos de politicas ACT con LeRobot, comparando variantes enmascaradas frente a no enmascaradas.
- Fine-tuning de modelos VLA roboticos: partir de los checkpoints `groot_*` para adaptar GR00T-N1.7-3B a nuevas tareas de manipulacion, aprovechando que ya incorporan ajustes previos del proyecto PL-2 M.
- Reproduccion de experimentos: los directorios `ro*` y `scratch_ro3` permiten auditar y reproducir las ejecuciones del proyecto sin depender de registros externos.
- Evaluacion comparativa de variantes: los sufijos `_w78k` y `_w120k` permiten comparar el efecto de distintas ventanas de entrenamiento sobre el rendimiento final de la politica.
- Estudio de annealing y curriculum: los checkpoints `_annealed` y `_scratch_checkpoint-90000_annealed` sirven para analizar el impacto del annealing del learning rate en la convergencia.
- Transferencia a nuevos robots: las variantes `openarm_v2` y `moving` sugieren adaptaciones a plataformas concretas que pueden reutilizarse como punto de partida en despliegues similares.
- Docencia y formacion: como material didactico para ilustrar el ciclo de vida de experimentos en robotica con aprendizaje por imitacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Para los `groot_*`, al derivar de un modelo de 3B, se puede estimar en el orden de 6-8 GB en FP16, pero es una estimacion no confirmada por la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; previsiblemente si para los `groot_*` en cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot para las politicas `act_*`; el resto no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pl2m-experiment-checkpoints | no disponible | no disponible | NVIDIA Open Model License / CC BY-NC 4.0 | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3B (por nombre) | no disponible | NVIDIA Open Model License | Hugging Face |
| Politicas ACT de LeRobot | no disponible | no disponible | Apache 2.0 (LeRobot) | Hugging Face / GitHub |

La comparacion con alternativas de la misma categoria no esta disponible en la informacion proporcionada mas alla de la relacion de dependencia con GR00T-N1.7-3B y LeRobot.

## Limitaciones y advertencias

- No es un modelo de proposito general: son checkpoints de experimentos de robotica, no un modelo conversacional ni de generacion de texto.
- Licencia mixta: los `groot_*` estan bajo NVIDIA Open Model License y los `act_*` bajo CC BY-NC 4.0, que prohibe el uso comercial. Verificar la licencia de cada subdirectorio antes de cualquier despliegue.
- Sin estado de optimizador ni RNG: no es posible reanudar el entrenamiento de forma exacta desde estos checkpoints.
- Sin datos de benchmarks ni evaluacion publicada: no hay evidencia cuantitativa de rendimiento.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Riesgo de sobreajuste a las tareas del proyecto PL-2 M: los checkpoints estan entrenados para tareas especificas (`moving`, `sort`, `openarm`) y pueden no generalizar.
- Sin pipeline declarado en Hugging Face: la integracion con herramientas estandar puede requerir configuracion manual.
- Fecha de creacion en 2026: verificar la vigencia y el mantenimiento del repositorio antes de basar produccion en el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pinklab-art/pl2m-experiment-checkpoints
- Modelo publicado relacionado: https://huggingface.co/pinklab-art/pl2m-moving-groot
- Modelo base de los `groot_*`: https://huggingface.co/nvidia/GR00T-N1.7-3B
- LeRobot (ecosistema de las politicas `act_*`): https://github.com/huggingface/lerobot
