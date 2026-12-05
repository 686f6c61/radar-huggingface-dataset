# youttiao/microduck-expressive-cmu43t01walk

## Resumen

`microduck-expressive-cmu43t01walk` es una política de control robótico episodic entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto MicroDuck, desarrollado por Pollen Robotics. El modelo ha sido publicado por el usuario `youttiao` en Hugging Face y se distribuye en formato ONNX con una librería propia (`microduck`) para su carga en el daemon del robot. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador de movimiento de extremo a extremo que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz.

La política ejecuta una secuencia episódica de 9,42 segundos que devuelve al robot a una pose de pie, y está diseñada para operar dentro de una fase de 13,457143 segundos controlada por el daemon del robot, que la asigna al slot `ground_pick`. El modelo resuelve un problema muy concreto: dotar al MicroDuck de un movimiento expresivo de tipo `ground_pick` (agacharse, interactuar con el suelo y volver a la posición erguida) con una temporización estricta que el robot debe respetar.

La relevancia de esta ficha es limitada fuera del ecosistema MicroDuck: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con un tamaño de repositorio de 0,0 GB según los metadatos. Su interés radica en ser un ejemplo de política RL exportada a ONNX para robótica de bajo coste y en la dependencia crítica de un parámetro de configuración (`ground_pick_period`) que debe coincidir exactamente con el periodo de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (detalles de la red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 9,42 s a 50 Hz; fase de 13,457143 s) |
| Tipos de cuantización | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no aplica (control robótico; sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas MicroDuck) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red neuronal (número de capas, anchura, tipo de capas o función de activación). Se sabe que la política consume observaciones de 61 dimensiones y produce 14 acciones a una frecuencia de 50 Hz, y que el normalizador de observaciones está integrado dentro de `policy.onnx`, por lo que el robot debe alimentar observaciones en crudo. El modelo se exportó a ONNX desde un checkout con cambios sin confirmar, lo que introduce una incertidumbre sobre la reproducibilidad exacta del artefacto.

El entrenamiento se realizó con el framework `mjlab` (entorno de RL sobre MuJoCo) dentro del repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`, en la ejecución `2026-12-04_23-01-09_expressive_cmu43t01walk` y el checkpoint `999`. El identificador de tarea es `Mjlab-Expressive-Cmu43T01Walk-MicroDuck`. El dato técnico más relevante es `trained_period_s = 13.457143`, idéntico a `command.period_s` en `params/env.yaml`: la política fue entrenada con una señal de fase de ese periodo exacto, y cualquier desviación en el periodo con el que el robot genera la fase degrada el comportamiento (pérdida de pasos, cojera o caída, según advierte la propia model card). No se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Control locomotor episódico del MicroDuck: ejecuta una secuencia de `ground_pick` de 9,42 s y regresa a una pose de pie.
- Mapeo directo observación-acción: 61 dimensiones de observación a 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración en el daemon.
- Sincronización con una señal de fase externa generada por el robot a un periodo fijo de 13,457143 s.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Demostración de `ground_pick` en el MicroDuck: cargar la política en el slot `ground_pick` mediante `robotctl policy load ground_pick youttiao/microduck-expressive-cmu43t01walk` y fijar `ground_pick_period = 13.457143` en la configuración del robot para que la secuencia se ejecute completa.
- Investigación en RL aplicado a robótica de bajo coste: usar esta política como referencia de cómo se exporta un checkpoint de `mjlab` a ONNX y se integra en un manifiesto de política con normalizador embebido.
- Pruebas de temporización en el daemon: verificar el comportamiento del robot ante periodos incorrectos (0, negativo o muy grande) para validar los mecanismos de seguridad del daemon y documentar los modos de fallo.
- Reproducción de experimentos: reentrenar desde el repositorio `pollen-robotics/microduck_rl` (commit `1ee313cbe`, run `2026-12-04_23-01-09_expressive_cmu43t01walk`, checkpoint `999`) para comparar la política exportada con la original.
- Benchmarking de controladores episódicos: comparar la estabilidad y la tasa de éxito de esta política frente a otras políticas `ground_pick` disponibles para MicroDuck en condiciones idénticas de periodo.
- Docencia y talleres de robótica: ilustrar el ciclo completo de entrenamiento RL, exportación a ONNX y despliegue en un robot real con una política de corta duración y comportamiento acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible; por el tamaño aparente, la inferencia podría ejecutarse en CPU o en GPU de gama baja, pero no hay datos que lo confirmen.
- ¿Cabe en GPU de consumo? No disponible con certeza; el formato ONNX y el tamaño reducido del artefacto apuntan a que sí, pero no se especifica.
- Opciones de despliegue: daemon de MicroDuck con `robotctl` (carga de políticas vía `sudo robotctl policy load`), con `allow_community = true` en la sección `[policy]` de la configuración. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la política opera a 50 Hz por requisito del robot, pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Slot | Periodo de fase | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `youttiao/microduck-expressive-cmu43t01walk` | Política RL episódica | ONNX | `ground_pick` | 13,457143 s | no disponible | Hugging Face (0 descargas) |
| Política oficial `ground_pick` de MicroDuck | Política RL | no disponible | `ground_pick` | el oficial (distinto) | no disponible | incluida en el robot de serie |
| Otras políticas comunitarias de MicroDuck | Políticas RL | no disponible | varios | variable | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Dependencia crítica de `ground_pick_period = 13.457143`: si se deja el valor por defecto del robot (el de la política oficial), la política recibe muestras de fase fuera de distribución y puede fallar, cojear o caer.
- Con `ground_pick_period = 0` la fase salta el retorno antes del primer tick y el movimiento nunca se ejecuta.
- Con un periodo negativo la fase nunca alcanza el retorno, el `ground_pick` no termina y el robot queda bloqueado en la pose de alcance, rechazando otros movimientos.
- El periodo declarado en `manifest.json` no lo lee nadie: el daemon toma el valor de la configuración del propio robot, lo que crea una trampa de configuración para el usuario.
- Exportado desde un checkout con cambios sin confirmar, lo que compromete la reproducibilidad exacta del artefacto.
- Sin licencia declarada: no se puede asumir permiso para uso comercial ni para redistribución.
- Sin idiomas declarados (no aplica) y sin datos de sesgos; al ser una política de control, el riesgo de alucinación no aplica, pero sí el riesgo de comportamiento errático fuera de las condiciones de entrenamiento.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- Requiere `allow_community = true` en la configuración del robot, lo que implica confiar en políticas de terceros no auditadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu43t01walk
- Repositorio del robot MicroDuck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
