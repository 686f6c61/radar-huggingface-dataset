# youttiao/microduck-standup-rough-hd1910

## Resumen

MicroDuck standup-rough-hd1910 es una política de aprendizaje por refuerzo entrenada para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que produce acciones motoras a partir de observaciones de sensores, empaquetado en formato ONNX y distribuido con la librería `microduck`.

La política es episódica: se ejecuta durante 6,0 segundos y devuelve el robot a una postura de pie (standup) partiendo de una configuración inicial tumbada o inestable. Trabaja a 50 Hz, consume un vector de observación de 61 dimensiones y emite 14 acciones de control. El entrenamiento se realizó con el pipeline `microduck_rl` sobre la tarea `Mjlab-StandUp-Rough-MicroDuck-HD1910`, en la rama `develop` del repositorio de Pollen Robotics.

Su relevancia es acotada pero concreta: demuestra el flujo completo de extremo a extremo para desplegar políticas de RL en hardware real mediante el comando `robotctl`, con el normalizador de observaciones embebido en el propio ONNX y un manifiesto que sigue el esquema 2 del daemon. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye información sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (red feed-forward, topología no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 6,0 s a 50 Hz; 61-D de observación) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no aplica (control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, funciones de activación ni tipo de política, p. ej. MLP o red recurrente). Se sabe que es una política de RL episódica entrenada con el repositorio `pollen-robotics/microduck_rl`, tarea `Mjlab-StandUp-Rough-MicroDuck-HD1910`, rama `develop`, commit `93a150cea`, ejecución `2026-12-08_21-16-58_standup_rough_hd1910` y checkpoint `999`. El entorno de entrenamiento corresponde a Mjlab (simulación basada en MuJoCo), aunque no se especifican hiperparámetros, número de pasos de entorno, algoritmo (PPO, SAC u otro) ni currículo de terreno.

Un detalle técnico relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`: el consumidor debe alimentar observaciones en crudo, sin preprocesar. El manifiesto `manifest.json` sigue el esquema 2 descrito en `docs/policy-manifest.md` del repositorio del daemon, lo que permite el registro y la ejecución de la política mediante `robotctl`. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o mecanismos híbridos, que no aplican a este tipo de controlador.

## Capacidades

- Control motor cuadrúpedo: genera 14 acciones de control a partir de 61 señales de observación a 50 Hz.
- Levantarse desde postura tumbada o inestable y estabilizarse en postura de pie en un episodio de 6,0 s.
- Robustez ante terreno irregular ("rough") según la denominación de la tarea de entrenamiento.
- Ejecución episódica autónoma: no requiere supervisión humana una vez lanzada la política.
- Despliegue integrado con el daemon del robot mediante `robotctl policy add` y `robotctl robot do`.
- Normalización de observaciones incluida en el grafo ONNX, lo que simplifica la integración en el cliente.
- Sin capacidades de texto, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Puesta en marcha del robot tras el arranque: la política se lanza al encender el microduck para pasar de una postura de reposo a una postura estable de pie antes de iniciar otras tareas de locomoción.
- Recuperación tras caída: si el robot termina tumbado por una perturbación, esta política puede reincorporarlo en un episodio de 6,0 s, lo que reduce la necesidad de intervención manual.
- Demostración de RL en hardware real: sirve como ejemplo reproducible del flujo `microduck_rl` → ONNX → `robotctl` para equipos que quieran entrenar y desplegar sus propias políticas.
- Pruebas de integración del daemon: útil para validar el registro de políticas con manifiesto de esquema 2 y el ciclo de vida de una política episódica en el robot.
- Investigación en simulación a realidad: permite comparar el comportamiento de la política entrenada en Mjlab con su ejecución en el microduck físico, midiendo la brecha sim-to-real.
- Base para ajuste fino: el checkpoint y el repositorio de entrenamiento permiten partir de esta política para entrenar variantes (otros terrenos, otras posturas iniciales) reutilizando el pipeline existente.
- Docencia y talleres de robótica: el comando de despliegue de dos líneas facilita demostraciones en cursos sin infraestructura compleja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere un modelo muy pequeño, pero no se confirma la cifra exacta de parámetros.
- GPU recomendadas: no disponible. Por el tamaño aparente, la inferencia podría ejecutarse en CPU, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? No confirmado; el despliegue documentado es en el propio robot mediante `robotctl`, no en un servidor con GPU.
- Opciones de despliegue: `robotctl` (daemon de microduck) con pesos ONNX; ejecución mediante runtime ONNX estándar si se integra fuera del robot.
- Latencia y throughput: no disponibles. El único dato temporal es la frecuencia de control de 50 Hz y la duración del episodio de 6,0 s.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas comparables para el microduck ni modelos de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Ámbito muy restringido: es una política episódica de levantarse, no un controlador de locomoción general ni un modelo de propósito general.
- Sin información de licencia: no se puede asumir uso comercial ni redistribución; hay que contactar con el autor antes de integrarlo en un producto.
- Cero tracción verificable: 0 descargas y 0 likes, sin benchmarks ni validación externa publicada.
- Dependencia del hardware objetivo: entrenada para el microduck; su transferencia a otro robot o a otra configuración de sensores no está documentada.
- Sin datos de sim-to-real: no se reportan métricas de éxito en hardware físico ni tasas de caída.
- Riesgo de alucinación: no aplica (no genera texto), pero sí existe riesgo de comportamiento errático fuera de la distribución de observaciones de entrenamiento.
- Sesgos: no aplica en el sentido habitual; el comportamiento está limitado por la distribución del terreno y las condiciones simuladas durante el entrenamiento.
- Requiere el ecosistema `robotctl` y el manifiesto de esquema 2; versiones distintas del daemon pueden no ser compatibles.
- Fecha de creación del repositorio (2026-12-08) posterior a la mayoría de referencias públicas del ecosistema; conviene verificar la vigencia del commit `93a150cea` antes de reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-standup-rough-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
