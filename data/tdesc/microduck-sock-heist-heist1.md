# tdesc/microduck-sock-heist-heist1

## Resumen

`sock-heist-heist1` es una política de control motriz (policy) entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje ni de un transformer generativo: es un controlador neuronal que mapea observaciones de 61 dimensiones (estado de sensores y articulaciones) a 14 acciones de control a 50 Hz, empaquetado en formato ONNX para su ejecución directa en el robot. El autor del artefacto es el usuario `tdesc`, que lo publica dentro del ecosistema de retos `microduck-challenges`.

El modelo resuelve un problema concreto de robótica de locomoción: ejecutar de forma indefinida una marcha ("perpetual policy") que permite al microduck recorrer un circuito de tipo "sock-heist" a una velocidad de 1,20 m/s. La política se carga en una ranura del daemon del robot mediante el comando `robotctl policy load` y se ejecuta hasta que se le indique lo contrario, sin lógica de terminación interna.

Es relevante ahora porque forma parte de una arena pública de comparación de políticas para un robot abierto y asequible, lo que facilita la reproducibilidad y la comparación entre entrenamientos. El repositorio es minúsculo (0,0 GB reportados, con pesos en ONNX) y cuenta con 35 descargas y ningún "like" en el momento de la consulta, lo que indica un artefacto de nicho dentro de una comunidad pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control motriz (entrenada con PPO); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2) |

Otros datos técnicos: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, tarea `Mjlab-SockHeist6m-MicroDuck`, checkpoint 999, semilla 1, base `mjlab-microduck 0.1.0 @ 1efd853be`.

## Arquitectura y entrenamiento

La política se entrena con PPO (Proximal Policy Optimization) sobre el entorno de simulación `mjlab` (basado en MuJoCo), en la tarea `Mjlab-SockHeist6m-MicroDuck`, con 512 entornos paralelos y un máximo de 1000 iteraciones del agente. El entrenamiento parte de cero, sin warm-start, usando la receta publicada en el repositorio `tdesc/microduck-challenges` (commit `c01e779fe`, semilla 1). La normalización de observaciones está integrada dentro del propio `policy.onnx`, de modo que el robot alimenta observaciones en bruto.

No se especifica en la información disponible la topología de la red (número de capas, anchura, funciones de activación) ni el número de parámetros. El autor advierte explícitamente que el entrenamiento por refuerzo con GPU no es bit-reproducible entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos. El manifiesto sigue el esquema 2 del manifiesto de políticas de microduck, definido en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Locomoción cuadrúpeda continua: ejecuta una marcha perpetua a 1,20 m/s hasta recibir una orden de parada.
- Control reactivo a partir de observaciones proprioceptivas de 61 dimensiones (estado de articulaciones y sensores), sin percepción visual.
- Ejecución en tiempo real a 50 Hz sobre el hardware del microduck.
- Carga y despliegue mediante el daemon del robot (`robotctl policy load <slot>`), con normalización de observaciones incluida en el modelo.
- Reproducibilidad del pipeline de entrenamiento mediante el repositorio de retos y el fichero `uv.lock`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento; su ámbito es exclusivamente el control motriz.

## Casos de uso

- Investigación en locomoción con refuerzo: servir como línea base reproducible para comparar recetas de entrenamiento (PPO, número de entornos, recompensas) sobre el mismo robot y tarea.
- Participación en la arena pública `sock-heist-6m`: la política está registrada con un resultado de 15,667 s y 5/5 semillas completadas, lo que permite compararla contra otras políticas del mismo circuito.
- Demostraciones educativas de robótica abierta: cargar la política en un microduck físico para mostrar locomoción aprendida sin necesidad de entrenar desde cero.
- Validación de pipelines de despliegue: probar el flujo `robotctl policy load`, el manifiesto schema 2 y la integración de normalización dentro del ONNX en un robot real.
- Evaluación de robustez de políticas perpetuas: estudiar cómo se comporta la marcha ante perturbaciones externas (el autor documenta que la política se congela cuando el "gigante" gira, porque su comando cae a cero al no percibirlo).
- Benchmarking de simulación a realidad: usar los tiempos locales (13,64 s) frente a los de arena (15,667 s de media en 5 semillas) para medir la brecha sim-to-real en un robot de bajo coste.
- Docencia en aprendizaje por refuerzo: el repositorio de entrenamiento con `uv sync` y un único comando de entrenamiento facilita reproducir el experimento en un curso o taller.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de la arena de la tarea:

| Metrica | Valor |
|---|---|
| Tiempo local (seed 4, la mas rapida) | 13,64 s |
| Tiempo medio en arena (5 semillas) | 15,667 s |
| Semillas completadas | 5/5 |
| Capturas ("catches") | 0 |
| Velocidad | 1,20 m/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes de robótica como success rate por episodio) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio se reporta como 0,0 GB y el modelo se ejecuta como ONNX, por lo que la huella de memoria es muy reducida, pero no se publica una cifra concreta.
- GPU recomendadas: no aplica para inferencia en robot (el microduck ejecuta la política en su propio hardware); para reentrenar, el comando de reproducción usa `--gpu-ids None` y 512 entornos, lo que sugiere ejecución en CPU o en una GPU no especificada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: daemon de microduck mediante `robotctl policy load <slot>`; el artefacto es un `policy.onnx` con `manifest.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por ciclo); no se publican cifras de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas comparables en la información proporcionada (parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas): no disponible. La única referencia de comparación es la propia arena `sock-heist-6m`, donde esta política figura con 15,667 s y 5/5 semillas, pero no se detallan los resultados de las demás entradas.

## Limitaciones y advertencias

- Sesgos conocidos: la política no percibe al "gigante" del entorno; cuando este gira, su comando cae a cero y la marcha se congela, según documenta el autor.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de comportamiento fuera de distribución ante observaciones no vistas en entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje; su ámbito es una tarea y un robot concretos (microduck, tarea `Mjlab-SockHeist6m-MicroDuck`).
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Caveat de reproducibilidad: el propio autor advierte que el entrenamiento no es bit-reproducible; misma semilla y mismo código producen pesos distintos.
- Dependencia de hardware y firmware: requiere el daemon de microduck y el esquema 2 del manifiesto de políticas; cambios en el daemon o en la definición de observaciones/acciones pueden invalidar la política.
- Madurez: 35 descargas y 0 "likes" indican un artefacto de nicho sin validación comunitaria amplia; los tiempos de arena (15,667 s de media) no deben interpretarse como un rendimiento garantizado en otros robots o configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tdesc/microduck-sock-heist-heist1
- Repositorio de entrenamiento: https://github.com/tdesc/microduck-challenges.git (commit `c01e779fe`)
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Arena de políticas microduck: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01M83MD2Z1AJT00BP13BHR
- Vídeo (vertical): https://huggingface.co/tdesc/microduck-sock-heist-heist1/resolve/main/clips/heist_seed4_vertical.mp4
- Vídeo (horizontal): https://huggingface.co/tdesc/microduck-sock-heist-heist1/resolve/main/clips/heist_seed4_landscape.mp4
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
