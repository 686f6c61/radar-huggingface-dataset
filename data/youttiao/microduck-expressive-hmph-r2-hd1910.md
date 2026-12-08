# youttiao/microduck-expressive-hmph-r2-hd1910

## Resumen

`microduck-expressive-hmph-r2-hd1910` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta y episódica: una secuencia de agarre desde el suelo (`ground_pick`) que dura 3,5 segundos y devuelve al robot a una postura erguida al finalizar. Se distribuye como un artefacto ONNX autocontenido listo para su despliegue en el robot físico mediante el daemon `robotctl`.

El modelo no es un modelo de lenguaje ni un sistema generativo multimodal: es una política neuronal que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz. Su relevancia es acotada al ecosistema microduck, donde funciona como una política comunitaria instalable. El autor es `youttiao` y el repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos no están efectivamente alojados o que el repo está vacío.

La información pública disponible es muy limitada: sin licencia declarada, sin idiomas, sin métricas de rendimiento publicadas y con cero descargas y cero likes en el momento de redactar esta ficha. El valor principal de la model card es operativo: documenta con precisión el parámetro crítico `ground_pick_period` que debe configurarse en el robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 3,5 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 3,5 s (política); periodo de fase 5,0 s |
| Libreria | `microduck` |
| Pipeline | `robotics` |

## Arquitectura y entrenamiento

La model card no describe la topología de la red (capas, activaciones, número de parámetros). Lo que sí se documenta es el proceso de entrenamiento: la política se entrenó en el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `c75d5a7a3`, en la ejecución `2026-12-08_06-39-47_expressive_hmph_r2_hd1910`, con checkpoint `999`. La tarea se identifica como `Mjlab-Expressive-Hmph-R2-MicroDuck-HD1910`, lo que sugiere un pipeline basado en mjlab (entorno de RL sobre MuJoCo).

El dato técnico más relevante es el periodo de fase de entrenamiento: `trained_period_s = 5.000000`, extraído del `params/env.yaml` de la ejecución y coincidente con `command.period_s`. La política opera con una señal de fase que el robot debe alimentar a esa misma cadencia. El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que se le deben pasar observaciones en crudo. No se documenta el número de tokens, la composición del dataset (en RL no aplica) ni el uso de RLHF/DPO.

## Capacidades

- Control robótico de una secuencia de agarre desde el suelo (`ground_pick`) en el robot microduck.
- Política episódica: ejecuta la maniobra durante 3,5 s y regresa a una postura erguida al terminar.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el grafo ONNX (entrada en crudo).
- Integración con el daemon `robotctl` mediante carga de política comunitaria (`allow_community = true`).
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio: es una política de control, no un modelo generativo.

## Casos de uso

- **Demostración de agarre desde el suelo en microduck**: cargar la política con `sudo robotctl policy load ground_pick youttiao/microduck-expressive-hmph-r2-hd1910` y fijar `ground_pick_period = 5.000000` para reproducir la maniobra entrenada de forma fiable.
- **Investigación en aprendizaje por refuerzo aplicado a robótica de bajo coste**: usar la política como referencia o línea base para comparar con otras políticas del mismo slot `ground_pick` en el ecosistema microduck.
- **Validación de pipelines de despliegue comunitario**: probar el flujo `allow_community` + `robotctl` en un robot de laboratorio antes de adoptar políticas de terceros en producción.
- **Docencia y talleres de robótica**: ilustrar cómo una política entrenada en simulación (mjlab) se transfiere a un cuadrúpedo real mediante ONNX y un manifiesto de configuración.
- **Pruebas de robustez ante errores de configuración**: el modelo sirve para estudiar empíricamente el efecto de un `ground_pick_period` incorrecto (fase saltada, bloqueo en postura de alcance, caída), documentado en la model card.
- **Integración en secuencias de manipulación**: encadenar esta política episódica con otras políticas del robot respetando que al finalizar devuelve al robot a postura erguida y libera el control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el tamaño del repo es 0,0 GB y no se especifica el número de parámetros. Al ser una política de 61 entradas y 14 salidas, es presumible que sea muy ligera, pero no hay dato confirmado.
- **GPU recomendadas**: no disponible. La inferencia se ejecuta en el propio robot a 50 Hz mediante el daemon, según la model card.
- **Consumer GPU**: no disponible; no se documenta requisito de GPU para el despliegue en robot.
- **Opciones de despliegue**: runtime ONNX embebido en el daemon `robotctl` del microduck (librería `microduck`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- **Latencia y throughput**: control a 50 Hz (periodo de 20 ms por tick) según la model card; no se publican métricas de latencia adicionales.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas del slot `ground_pick` del ecosistema microduck ni de sus especificaciones, por lo que la comparativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-expressive-hmph-r2-hd1910 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas del slot `ground_pick` | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Parámetro crítico de configuración**: `ground_pick_period` debe valer exactamente `5.000000`. Con `0` la fase salta el retorno y la maniobra no se ejecuta; con un valor negativo la política nunca termina y el robot queda bloqueado en la postura de alcance; con un valor mucho mayor la red recibe fases no vistas y puede fallar, cojear o caerse.
- **El manifiesto no manda**: el periodo no se lee de `manifest.json`; el daemon lo toma de la configuración del robot, que por defecto trae el ritmo de la política oficial de ground pick, no el de esta.
- **Licencia no declarada**: no hay licencia publicada, lo que impide determinar si el uso comercial está permitido. No debe asumirse permisividad.
- **Sin métricas de rendimiento**: no hay benchmarks ni tasas de éxito publicadas; el comportamiento real en hardware solo puede validarse empíricamente.
- **Alcance muy restringido**: es una política episódica de una sola tarea; no generaliza a otras maniobras ni a otros robots.
- **Repositorio de 0,0 GB y cero descargas**: existe riesgo de que los artefactos (`policy.onnx`, `manifest.json`) no estén efectivamente disponibles o de que el modelo no haya sido validado por terceros.
- **Sesgos y alucinación**: no aplican en el sentido de modelos de lenguaje, pero sí existe riesgo de fallo de política ante distribuciones de observación distintas a las de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-hmph-r2-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`); URL no proporcionada en la información disponible.
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon; URL no proporcionada en la información disponible.
