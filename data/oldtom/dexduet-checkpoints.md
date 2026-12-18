# oldTOM/dexduet-checkpoints

## Resumen

DexDuet checkpoints es un repositorio de politicas entrenadas para manipulacion bimanual diestra, publicado por el usuario oldTOM en Hugging Face. Los checkpoints corresponden al trabajo "DexDuet: Learning Contact-Preserving Bimanual Dexterity from Human Demonstrations" (arXiv 2611.30495), que entrena politicas de aprendizaje por refuerzo a partir de demostraciones humanas en el simulador Genesis. El paquete incluye 140 ejecuciones de la suite DexMachina (cuatro manos: Inspire, Allegro, XHand y Schunk, sobre siete tareas y cinco semillas) y 126 ejecuciones adicionales de ablaciones con la mano Inspire.

El repositorio no contiene un modelo de lenguaje ni pesos de red neuronal en formato safetensors o GGUF, sino checkpoints de politicas en formato `.pth` (PyTorch) empaquetados en dos archivos ZIP que suman unos 2,3 GB. Su relevancia radica en que permite reproducir los resultados experimentales del articulo sin necesidad de reentrenar, verificando la integridad de cada archivo mediante sumas SHA-256. Es un recurso orientado a investigacion en robotica, no a despliegue de inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de aprendizaje por refuerzo para manipulacion robotica bimanual (no se detalla la arquitectura de red en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento, formato `.pth`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (con restricciones de uso derivadas de ARCTIC y MANO, ver advertencias) |
| Formato de pesos | `.pth` (PyTorch), empaquetados en ZIP con manifiestos SHA-256 |

## Arquitectura y entrenamiento

Las politicas se entrenan mediante aprendizaje por refuerzo sobre siete demostraciones de ARCTIC en la suite DexMachina, ejecutada en el simulador Genesis. El articulo propone el metodo DexDuet para aprender destreza bimanual preservando el contacto a partir de demostraciones humanas. El repositorio distribuye los checkpoints evaluados de cada ejecucion, junto con archivos de configuracion (`agent.yaml`, `env.yaml`, `initialization.json`), un registro de seleccion de checkpoint (`final_checkpoint.json`) y metadatos de la ejecucion (`RUN_INFO.json`) que incluyen el sha256, el tamano y las metricas de tabla.

La estructura de carpetas es `dexduet/<hand>/<task>/seed<S>/` para la suite principal y `ablations/row_<b..g>/inspire_hand/<task>/seed<S>/` para las ablaciones. La fila (e) de ablacion, correspondiente a la politica unificada de DexMachina, carece de `initialization.json` y de `final_checkpoint.json`. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO, dado que no se trata de un modelo de lenguaje.

## Capacidades

- Generacion de politicas de control para manipulacion bimanual diestra en simulacion (Genesis).
- Soporte para cuatro modelos de mano robotica: Inspire, Allegro, XHand y Schunk.
- Evaluacion sobre siete tareas de demostracion de la suite DexMachina.
- Reproducibilidad de resultados experimentales mediante checkpoints con sumas SHA-256 verificables.
- Ejecucion de ablaciones (filas b a g) para analizar componentes del metodo.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados del articulo: cargar los checkpoints de `dexduet_dexmachina_suite.zip` y ejecutar las evaluaciones en Genesis para verificar las metricas de las tablas 1, 2 y 3 (fila a) del paper.
- Investigacion en manipulacion bimanual: usar las politicas entrenadas como linea base para comparar nuevos metodos de aprendizaje por refuerzo sobre las mismas siete tareas y manos.
- Analisis de ablaciones: emplear `dexduet_ablations.zip` para estudiar el efecto de cada componente (filas b a g) sobre el rendimiento en la mano Inspire con tres semillas.
- Transferencia entre morfologias de mano: comparar el comportamiento de una misma tarea entre Inspire, Allegro, XHand y Schunk para estudiar la generalizacion entre efectores.
- Validacion de pipelines de simulacion: integrar los checkpoints en el codigo de `github.com/HaoranZhangumich/DexDuet` y usar `scripts/stage_release_run.py` para apuntar las rutas `<REPO>` a la copia local.
- Docencia y formacion: utilizar los checkpoints y sus manifiestos como ejemplo practico de verificacion de integridad y organizacion de experimentos de RL en robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a las tablas 1, 2 y 3 del articulo arXiv 2611.30495 para las metricas, pero los valores numericos no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de cada politica y del simulador Genesis.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion mediante el codigo de `github.com/HaoranZhangumich/DexDuet` sobre el simulador Genesis; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.
- Espacio en disco: aproximadamente 2,3 GB para los dos ZIP mas el espacio descomprimido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (politicas de manipulacion bimanual diestra) con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Restricciones de licencia: aunque el repositorio se publica bajo MIT, las politicas se entrenaron con demostraciones derivadas de ARCTIC y MANO, cuyas licencias permiten unicamente uso en investigacion no comercial (MANO excluye ademas el entrenamiento de redes con fines comerciales). Estos terminos pueden aplicarse a los checkpoints; se recomienda uso exclusivamente en investigacion no comercial.
- No se incluyen los checkpoints propios de DexMachina: deben obtenerse del release de DexMachina.
- No se incluye nada derivado de ARCTIC, MANO o SMPL-X (demostraciones reorientadas, estados iniciales, grabaciones); el repositorio de codigo los reconstruye a partir de datos que el usuario descarga con sus propias cuentas.
- Las rutas de los archivos de configuracion comienzan por `<REPO>` y deben redirigirse con `scripts/stage_release_run.py` antes de ejecutar.
- La fila (e) de ablacion carece de `initialization.json` y `final_checkpoint.json`, lo que puede afectar a scripts que esperen esos archivos.
- Al ser un repositorio de checkpoints de robotica, no aplica el riesgo de alucinacion ni sesgos linguisticos propios de modelos de lenguaje; el riesgo principal es de reproduccion si no se verifican las sumas SHA-256 o si faltan los datos de ARCTIC/MANO.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oldTOM/dexduet-checkpoints
- Articulo: https://arxiv.org/abs/2611.30495
- Pagina del proyecto: https://rcl-robotics.github.io/Dexduet.io/
- Codigo: https://github.com/HaoranZhangumich/DexDuet
