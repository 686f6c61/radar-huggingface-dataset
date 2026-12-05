# youttiao/microduck-expressive-demosway

## Resumen

`youttiao/microduck-expressive-demosway` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una red neuronal de política (policy network) exportada a ONNX que genera acciones motoras a partir de observaciones del robot. El autor del repositorio es el usuario youttiao, y la política se publica bajo el pipeline `robotics` con la librería `microduck`.

La política es episódica: ejecuta un movimiento de aproximadamente 14,96 segundos que devuelve al robot a una pose erguida, y está diseñada para encajarse en el slot `ground_pick` del robot. El robot conduce la política mediante una fase de 21,371429 segundos, por lo que el parámetro `ground_pick_period` de la configuración del robot debe coincidir exactamente con ese valor para que el movimiento se ejecute correctamente.

El modelo se entrenó con el entorno `Mjlab-Expressive-DemoSway-MicroDuck` sobre el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`), en la ejecución `2026-12-04_23-01-08_expressive_demosway`, checkpoint 999. La información disponible es escasa: el repositorio tiene 0 GB de tamaño declarado, 0 descargas y 0 likes, y no se especifican licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX; el normalizador de observaciones está embebido en `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

Especificaciones adicionales de la política:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 14,96 s |
| Periodo de fase de entrenamiento | 21,371429 s |
| Slot del robot | `ground_pick` |
| Tarea de entrenamiento | `Mjlab-Expressive-DemoSway-MicroDuck` |
| Checkpoint | 999 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tamaño de las capas ocultas, tipo de activación). Se sabe que es una política de aprendizaje por refuerzo que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, y que se exporta a ONNX con el normalizador de observaciones integrado, de modo que la política consume observaciones en bruto. El entrenamiento se realizó en el entorno `Mjlab-Expressive-DemoSway-MicroDuck` del repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`, en la ejecución `2026-12-04_23-01-08_expressive_demosway`, checkpoint 999.

Un detalle técnico relevante es el uso de una señal de fase: el robot conduce la política a través de una fase de 21,371429 segundos, que coincide con el `command.period_s` del entorno de entrenamiento y con el `trained_period_s` leído de `params/env.yaml`. La política fue exportada desde un checkout con cambios sin commitear, lo que introduce incertidumbre sobre la reproducibilidad exacta del artefacto. No se dispone de información sobre el número de tokens, composición del dataset (en este caso, trayectorias de simulación), ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control motor de un robot cuadrúpedo microduck mediante una política episódica de 14,96 s.
- Ejecución de un movimiento expresivo de balanceo (`expressive-demosway`) que termina devolviendo al robot a una pose erguida.
- Integración en el slot `ground_pick` del robot, con un periodo de fase de 21,371429 s.
- Inferencia en tiempo real a 50 Hz sobre observaciones de 61 dimensiones.
- Normalización de observaciones embebida en el ONNX, sin necesidad de preprocesado externo.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración de movimiento expresivo en el robot microduck: cargar la política en el slot `ground_pick` con `ground_pick_period = 21.371429` permite al robot ejecutar una secuencia de balanceo de casi 15 segundos que finaliza en pose erguida, útil para exhibiciones y vídeos de divulgación.
- Investigación en aprendizaje por refuerzo para robótica de bajo coste: sirve como referencia de política episódica entrenada en el entorno `Mjlab-Expressive-DemoSway-MicroDuck`, para comparar metodologías de entrenamiento y exportación a ONNX.
- Pruebas de integración del daemon `robotctl`: permite validar el flujo `sudo robotctl policy load ground_pick ...` y el manejo del parámetro `ground_pick_period` en un robot real o simulado.
- Docencia en control robótico: el modelo ilustra el concepto de política condicionada por fase y los efectos de una configuración incorrecta del periodo (fallo de ejecución, bloqueo en pose de alcance o caída).
- Prototipado de rutinas de pick-and-place: al ocupar el slot `ground_pick`, puede emplearse como paso previo o sustituto temporal del movimiento oficial de recogida del suelo en pruebas de laboratorio.
- Validación de despliegue ONNX en hardware embebido: el artefacto `policy.onnx` con normalizador integrado permite probar pipelines de inferencia a 50 Hz en la electrónica del microduck sin dependencias de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros, aunque por la naturaleza de la política (61 observaciones, 14 acciones) se espera un modelo muy pequeño.
- GPU recomendadas: no disponible. Por el tamaño aparente, la inferencia probablemente se ejecuta en la CPU del propio robot microduck.
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos.
- Opciones de despliegue: el daemon `robotctl` del robot microduck, que carga la política desde el repositorio de Hugging Face mediante `sudo robotctl policy load ground_pick youttiao/microduck-expressive-demosway`. También es posible ejecutar el ONNX con runtimes estándar de ONNX, aunque no se documenta.
- Latencia y throughput: la política está diseñada para operar a 50 Hz (periodo de 20 ms por tick), pero no se publican medidas de latencia reales.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de observacion | Dimension de accion | Frecuencia | Slot | Licencia |
|---|---|---|---|---|---|---|
| youttiao/microduck-expressive-demosway | Política RL episódica (ONNX) | 61 | 14 | 50 Hz | `ground_pick` | no disponible |
| Política oficial `ground_pick` de microduck | Política RL (referencia del daemon) | no disponible | no disponible | no disponible | `ground_pick` | no disponible |
| Otras políticas comunitarias microduck | Políticas RL (ONNX) | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente en `21.371429`. Un valor de `0` hace que la fase salte el retorno en el primer tick y el movimiento nunca se ejecuta; un valor negativo impide que la fase alcance el retorno, el ground pick no termina y el robot queda bloqueado en la pose de alcance rechazando otros movimientos; un valor mucho mayor alimenta a la red con muestras de fase no vistas, lo que puede provocar fallo, cojera o caída.
- El periodo del `manifest.json` no es leído por el daemon: la configuración del robot es la fuente de verdad, y en un robot de fábrica el valor por defecto corresponde al ground pick oficial, no a esta política.
- La política fue exportada desde un checkout con cambios sin commitear, lo que reduce la reproducibilidad del artefacto y dificulta auditar la correspondencia exacta con el checkpoint 999.
- Es una política episódica de corta duración (14,96 s) y no un controlador continuo; no está pensada para operar indefinidamente.
- No se especifica licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución más allá de los efectos del periodo de fase descritos.
- El repositorio no tiene descargas ni likes y su tamaño declarado es 0 GB, lo que sugiere que el contenido puede no estar completo o que las métricas de Hugging Face no reflejan el artefacto real.
- No hay información sobre idiomas, ya que no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-demosway
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card)
