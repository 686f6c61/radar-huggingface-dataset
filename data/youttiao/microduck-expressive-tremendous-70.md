# youttiao/microduck-expressive-tremendous-70

## Resumen

`microduck-expressive-tremendous-70` es una política de control robótico episódica entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un artefacto ONNX que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, diseñado para ejecutar una maniobra concreta de agacharse y recoger un objeto del suelo (`ground_pick`) y devolver el robot a una postura erguida al finalizar.

El modelo lo publica el usuario `youttiao` (no vinculado oficialmente a Pollen Robotics) y se entrenó con el framework `microduck_rl` sobre la tarea `Mjlab-Expressive-Tremendous-70-MicroDuck`, con el checkpoint 999 de la ejecución `2026-12-05_05-00-17_expressive_tremendous_70`. La política es episódica: dura 18,25 s de movimiento efectivo dentro de una fase de 26,071429 s que el daemon del robot debe configurar exactamente para que la maniobra se ejecute y termine correctamente.

Su relevancia es acotada pero específica: demuestra el flujo de entrenamiento y despliegue de políticas de RL en robots de bajo coste mediante el cargador comunitario de microduck, y su model card documenta con precisión un parámetro crítico de integración (`ground_pick_period`) cuyo valor incorrecto provoca fallos de ejecución, bloqueos o caídas del robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada por RL, exportada a ONNX (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica; fase de 26,071429 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; normalizador de observaciones incluido en el fichero) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 18,25 s (retorno a postura erguida) |
| Periodo de fase entrenado | 26,071429 s |
| Slot de política | `ground_pick` |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, tipo de activaciones). Se sabe que es una política de RL entrenada en simulación con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`) y la tarea `Mjlab-Expressive-Tremendous-70-MicroDuck`, y que el checkpoint exportado es el 999. El entrenamiento se realizó con un periodo de fase de 26,071429 s, idéntico al `command.period_s` del entorno, de modo que el robot debe alimentar la fase a esa misma tasa durante la inferencia.

El artefacto exportado incluye el normalizador de observaciones integrado en `policy.onnx`, por lo que la política consume observaciones en crudo. La exportación se hizo desde un checkout con cambios sin confirmar, un detalle relevante para la reproducibilidad. No se dispone de información sobre el volumen de datos, la composición del dataset, el algoritmo de RL empleado (PPO u otro) ni sobre técnicas de reward shaping o domain randomization.

## Capacidades

- Control locomotor episódico del microduck: ejecuta una maniobra de agacharse, recoger un objeto del suelo y volver a la postura erguida.
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones a 50 Hz.
- Gestión de fase temporal: la política depende de una señal de fase que debe avanzar al ritmo entrenado (26,071429 s por ciclo) para completar la maniobra y ceder el control.
- Retorno autónomo a postura de pie al final del episodio (18,25 s de movimiento).
- Integración con el daemon de microduck mediante el cargador de políticas comunitarias (`allow_community = true`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Recogida de objetos del suelo en demostraciones de robótica de bajo coste: la política ejecuta la maniobra `ground_pick` completa y devuelve el robot a postura erguida, lo que permite encadenar demostraciones sin intervención manual tras cada episodio.
- Investigación en aprendizaje por refuerzo sim-a-real: sirve como referencia de un pipeline completo (entrenamiento en `microduck_rl`, exportación a ONNX, carga en el daemon) para comparar metodologías de transferencia.
- Docencia y talleres de robótica: el flujo de despliegue (`robotctl policy load`) y la advertencia sobre `ground_pick_period` convierten esta política en un caso práctico de integración de políticas comunitarias y de configuración correcta de parámetros de fase.
- Pruebas de robustez del daemon microduck: los modos de fallo documentados (periodo 0, negativo o demasiado grande) permiten validar el comportamiento del gestor de fases y de las salvaguardas ante configuraciones incorrectas.
- Benchmark de políticas comunitarias: al estar entrenada en una tarea concreta con un periodo específico, permite evaluar la reproducibilidad y la sensibilidad al desajuste de fase en políticas episódicas.
- Base para fine-tuning o currículo de habilidades: la maniobra de agacharse y levantarse puede reutilizarse como primitiva dentro de tareas más complejas de manipulación o navegación en el microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- La política se ejecuta en el propio robot microduck a través del daemon; no requiere GPU para inferencia en producción.
- VRAM estimada: no disponible (el modelo se distribuye como ONNX y no se especifica su tamaño en parámetros; el repositorio ocupa 0,0 GB).
- GPU recomendadas para entrenamiento o reevaluación: no disponible en la información proporcionada.
- No se confirma que quepa en GPU de consumo; al ser un artefacto ONNX de robótica, lo habitual es ejecutarlo en CPU, pero no hay datos que lo verifiquen.
- Opciones de despliegue: daemon de microduck con `robotctl policy load` y `allow_community = true`; el runtime ONNX concreto no se detalla.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por tick); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension observacion / accion | Duracion episodio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youttiao/microduck-expressive-tremendous-70 | Política RL episódica (ONNX) para microduck | 61 / 14 | 18,25 s (fase 26,071429 s) | no disponible | Hugging Face, 0 descargas |
| Política oficial `ground_pick` de microduck | Política RL para microduck | no disponible | no disponible | no disponible | Incluida en el ecosistema microduck |
| Otras políticas comunitarias microduck | Políticas RL para microduck | variable | variable | variable | Hugging Face (tag `microduck`) |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- `ground_pick_period` debe fijarse exactamente en 26,071429 en la configuración del robot; el daemon no lo lee de `manifest.json`. Un valor de 0 hace que la fase salte el retorno y la maniobra no se ejecute; un valor negativo impide que termine y deja el robot bloqueado en la postura de alcance; un valor mucho mayor alimenta a la red con fases no vistas y puede provocar fallo, cojera o caída.
- La política es episódica y específica de una tarea: no es un controlador general ni responde a comandos arbitrarios.
- La exportación se realizó desde un checkout con cambios sin confirmar, lo que compromete la reproducibilidad exacta del artefacto.
- No hay licencia declarada, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se documentan sesgos, pero al ser una política entrenada en simulación existe riesgo de brecha sim-a-real no cuantificada en la información disponible.
- El modelo no es un LLM: no genera texto ni soporta razonamiento, tool calling o agentes; cualquier expectativa en ese sentido es un error de categoría.
- Riesgo operativo: un robot cuadrúpedo ejecutando una maniobra con parámetros mal configurados puede caerse o dañarse; conviene probar en entorno controlado.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-tremendous-70
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
