# youttiao/microduck-groundpick-flat-hd1910

## Resumen

`microduck-groundpick-flat-hd1910` es una política de control robótico entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que produce acciones motoras a partir de observaciones del robot. El autor del repositorio es el usuario `youttiao`, que publica esta política como contribución comunitaria bajo el slot `ground_pick` del sistema de políticas del daemon de microduck.

La política es episódica: ejecuta una secuencia de agarre desde el suelo (ground pick) de 2,8 s de duración y devuelve el robot a una pose de pie. Está diseñada para ser accionada por el robot a una frecuencia de fase de 4,0 s, lo que significa que el robot recorre el ciclo de la política y espera el resto del periodo. La observación tiene 61 dimensiones y la salida son 14 acciones, con una frecuencia de control de 50 Hz.

El modelo se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio fichero `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. Es relevante para desarrolladores que trabajan con el ecosistema microduck y quieren ampliar las capacidades del robot mediante políticas de RL comunitarias, aunque su adopción depende de configurar correctamente el parámetro `ground_pick_period` del robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (entrenada con RL); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 2,8 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 2,8 s |
| Periodo de fase entrenado | 4,0 s |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de activaciones). Se sabe que es una política neuronal entrenada mediante aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`, en la ejecución `2026-12-08_14-07-15_groundpick_flat_hd1910`, con checkpoint `999`. La tarea se identifica como `Mjlab-GroundPick-Flat-MicroDuck-HD1910`, lo que sugiere un entrenamiento en un entorno de simulación tipo mjlab (probablemente basado en MuJoCo) sobre terreno plano.

El dato técnico más relevante del entrenamiento es el periodo de fase: `trained_period_s = 4.000000`, leído de `params/env.yaml` y coincidente con `command.period_s = 4.000000`. Esto implica que la política fue entrenada con una señal de fase que avanza a ese ritmo, y que el robot debe reproducir exactamente esa cadencia en tiempo de ejecución. El normalizador de observaciones está integrado en el ONNX, lo que elimina la necesidad de preprocesar las observaciones en el lado del robot.

## Capacidades

- Control locomotor y manipulación: ejecuta una secuencia de agarre desde el suelo (ground pick) con el robot microduck.
- Retorno a pose de pie: al finalizar el episodio de 2,8 s, la política devuelve el robot a una postura estable.
- Política episódica accionada por fase: el robot controla el avance de la fase a 4,0 s por ciclo.
- Observaciones en bruto: el normalizador embebido acepta directamente las 61 dimensiones de observación del robot.
- Salida de 14 acciones a 50 Hz, compatible con el sistema de control del daemon de microduck.
- Integración mediante `robotctl`: carga de la política con `sudo robotctl policy load ground_pick youttiao/microduck-groundpick-flat-hd1910`.
- No soporta tool calling, agentes, multilingüismo ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Demostración de agarre desde el suelo en microduck: cargar la política en el slot `ground_pick` y configurar `ground_pick_period = 4.0` para que el robot ejecute el ciclo completo de agarre y vuelta a la posición de pie.
- Investigación en RL robótico: servir como política de referencia o línea base para comparar con otras políticas del mismo slot o con variantes entrenadas en el repositorio `microduck_rl`.
- Pruebas de integración del daemon: validar el flujo de carga de políticas comunitarias (`allow_community = true`) y el manejo del parámetro de periodo en el robot.
- Educación y divulgación: demostrar en talleres cómo una política neuronal entrenada en simulación se despliega en un cuadrúpedo de bajo coste.
- Desarrollo de habilidades compuestas: usar esta política como bloque dentro de secuencias más largas que combinen locomoción, agarre y manipulación.
- Evaluación de robustez: probar el comportamiento de la política en distintas superficies planas y condiciones de carga para medir su tolerancia a variaciones respecto al entorno de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo se distribuye como ONNX, por lo que la huella de memoria es presumiblemente muy reducida.
- GPU recomendadas: no disponible; al ser una política de control a 50 Hz con observación de 61 dimensiones, es probable que pueda ejecutarse en CPU, pero no hay datos que lo confirmen.
- ¿Cabe en GPU de consumo? No disponible con certeza; por la naturaleza del modelo, es altamente probable que sí, pero no se dispone de mediciones.
- Opciones de despliegue: el despliegue previsto es en el propio robot mediante el daemon de microduck y `robotctl policy load`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; se conoce la frecuencia de control de 50 Hz y la duración del episodio de 2,8 s, pero no mediciones de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del ecosistema microduck ni datos comparativos de rendimiento, parámetros o licencia.

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente en `4.0`. Con `0`, la fase salta el retorno y el movimiento no se ejecuta; con un valor negativo, la fase nunca alcanza el retorno y el robot queda bloqueado en la pose de alcance, rechazando otros movimientos; con un valor mucho mayor, la red recibe muestras de fase fuera de distribución y puede fallar, cojear o caerse.
- El periodo declarado en `manifest.json` no lo lee el daemon: el valor efectivo proviene de la configuración del propio robot, y en un robot de fábrica corresponde a la política oficial de ground pick, no a esta.
- Requiere `allow_community = true` en la sección `[policy]` de la configuración del robot.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarla en producción.
- Entrenada para terreno plano (`flat`); no hay datos sobre su comportamiento en superficies inclinadas, irregulares o con obstáculos.
- Política episódica de corta duración (2,8 s): no está pensada para control continuo ni para tareas fuera del slot `ground_pick`.
- Sin datos publicados de benchmarks, sesgos o robustez; el repositorio no tiene descargas ni likes, lo que sugiere ausencia de validación externa.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no soporta herramientas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-groundpick-flat-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
