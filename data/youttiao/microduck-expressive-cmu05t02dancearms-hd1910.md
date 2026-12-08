# youttiao/microduck-expressive-cmu05t02dancearms-hd1910

## Resumen

El modelo `microduck-expressive-cmu05t02dancearms-hd1910`, publicado por el usuario youttiao en Hugging Face, es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo fundacional generativo: es una política episódica que produce 14 acciones de control a partir de una observación de 61 dimensiones, ejecutada a 50 Hz. Su propósito es reproducir una secuencia de movimiento expresivo (denominada `expressive-cmu05t02dancearms`) durante 25,2 segundos y devolver el robot a una postura erguida al finalizar.

El modelo se distribuye como un artefacto ONNX (`policy.onnx`) con el normalizador de observaciones integrado, acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. Se enmarca en el pipeline de robótica de Hugging Face y se carga en el robot mediante la herramienta `robotctl`, ocupando el slot `ground_pick` del daemon de control.

Su relevancia es acotada y muy específica: sirve como ejemplo de política comunitaria para microduck, pero exige una configuración exacta del periodo de fase (`ground_pick_period = 36.0`) en la configuración del robot, ya que el daemon no lee ese valor del manifiesto. Cualquier desviación en ese parámetro provoca fallos de ejecución documentados por el autor (saltos de fase, bloqueo en postura de alcance o caídas). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (red neuronal; topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX, presumiblemente FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, dimensiones ocultas, tipo de activaciones). Lo que sí se especifica es la interfaz: entrada de 61 dimensiones (observación del robot) y salida de 14 acciones, ejecutadas a 50 Hz. El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesar.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`), en la ejecución `2026-12-08_13-08-52_expressive_cmu05t02dancearms_hd1910`, con checkpoint `999`. El periodo de fase de entrenamiento fue de 36,000000 s, coincidente con `command.period_s` del entorno (`params/env.yaml`). La política es episódica: dura 25,2 s y termina devolviendo el robot a una postura erguida. No se documenta el número de tokens, la composición del dataset ni el uso de RLHF/DPO, ya que no aplica a este dominio.

## Capacidades

- Control locomotor episódico del robot microduck: genera 14 acciones de control a partir de 61 observaciones a 50 Hz.
- Ejecución de una secuencia de movimiento expresivo de brazos (`expressive-cmu05t02dancearms`) durante 25,2 s.
- Retorno autónomo a postura erguida al final del episodio.
- Integración con el daemon de microduck mediante `robotctl policy load` en el slot `ground_pick`.
- Observaciones en bruto: el normalizador está embebido en el ONNX, sin necesidad de preprocesado externo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio.

## Casos de uso

- Demostración de movimiento expresivo en microduck: cargar la política en el slot `ground_pick` con `ground_pick_period = 36.0` para reproducir la secuencia de danza de brazos durante 25,2 s en presentaciones o vídeos de divulgación.
- Prueba de integración del pipeline `robotctl` y del esquema 2 de manifiestos: útil para validar el flujo de carga de políticas comunitarias en el daemon de microduck.
- Referencia para desarrolladores que entrenan sus propias políticas con `pollen-robotics/microduck_rl`: sirve como ejemplo de artefacto exportado (ONNX + manifest) y de configuración de periodo de fase.
- Investigación en aprendizaje por refuerzo aplicado a robótica cuadrúpeda de bajo coste: permite inspeccionar el formato de observación/acción y el acoplamiento entre política y configuración del robot.
- Docencia y talleres de robótica: escenario controlado para explicar la importancia de sincronizar el periodo de fase entre entrenamiento y despliegue.
- Validación de robustez del daemon ante configuraciones incorrectas: el autor documenta explícitamente los modos de fallo con `ground_pick_period` a 0, negativo o demasiado grande, lo que resulta útil para pruebas de tolerancia a errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza de la política (61 entradas, 14 salidas), la huella es mínima y probablemente ejecutable en CPU.
- GPU recomendadas: no disponible; no se requiere GPU dedicada para una política de este tamaño.
- Compatibilidad con GPU de consumo: presumiblemente sí en cualquier GPU moderna e incluso en CPU, aunque no está confirmado en la información proporcionada.
- Opciones de despliegue: runtime ONNX en el propio robot microduck mediante `robotctl policy load`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: frecuencia de control de 50 Hz (periodo de 20 ms por paso), según la model card; no se proporcionan cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/Salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-expressive-cmu05t02dancearms-hd1910 (este) | Política RL episódica para microduck | 61 obs / 14 acciones | 50 Hz | no disponible | Hugging Face, 0 descargas |
| Política oficial `ground_pick` de microduck | Política RL para microduck | no disponible | no disponible | no disponible | Integrada en el robot de serie |
| Otras políticas comunitarias de microduck | Políticas RL para microduck | variable | variable | variable | Hugging Face (no verificadas) |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Configuración crítica: `ground_pick_period` debe fijarse exactamente a `36.0` en la configuración del robot; el daemon no lo lee del `manifest.json`. Con `0` la fase salta el retorno y el movimiento no se ejecuta; con un valor negativo el robot queda bloqueado en la postura de alcance; con un valor mucho mayor la red recibe muestras de fase fuera de distribución y puede fallar, cojear o caer.
- La política es episódica y dura 25,2 s; no está pensada para ejecución continua ni para tareas fuera de la secuencia entrenada.
- Requiere `allow_community = true` en la sección `[policy]` de la configuración del robot.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Sin datos de sesgos, alucinación o multilingüismo (no aplican a un modelo de control robótico).
- Riesgo físico: una configuración incorrecta puede provocar caídas o bloqueos del robot; el autor advierte explícitamente sobre ello.
- Trazabilidad limitada: solo se especifica commit y checkpoint del entrenamiento; no se detalla la topología de red ni el conjunto de datos.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu05t02dancearms-hd1910
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
