# youttiao/microduck-expressive-demosway-hd1910

## Resumen

`microduck-expressive-demosway-hd1910` es una política de control robótico episódica entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal exportada a ONNX que consume observaciones de 61 dimensiones y emite 14 acciones de control articular a 50 Hz, diseñada específicamente para ejecutar una secuencia de agarre desde el suelo (*ground pick*) con un retorno a la pose de pie al finalizar.

La política está empaquetada con el formato de manifiesto propio del ecosistema microduck (esquema 2) y se integra en el daemon `robotctl` del robot mediante el slot `ground_pick`. Su ejecución está gobernada por una señal de fase periódica de 21,371429 s, periodo con el que fue entrenada y que el daemon debe leer de la configuración del robot, no del manifiesto.

El modelo tiene escasa relevancia pública: cero descargas, cero likes, repositorio de 0,0 GB y licencia no declarada. Su interés es fundamentalmente técnico, como ejemplo de política RL episódica con sincronización de fase estricta para un robot de investigación de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política RL (detalles internos no disponibles), exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por tick |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Frecuencia de control | 50 Hz |
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Duración del episodio | 14,96 s (retorna a pose de pie) |
| Periodo de fase | 21,371429 s |
| Slot del robot | `ground_pick` |
| Task ID | `Mjlab-Expressive-DemoSway-MicroDuck-HD1910` |

## Arquitectura y entrenamiento

La política se entrenó con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`), en la ejecución `2026-12-08_02-52-39_expressive_demosway_hd1910`, con checkpoint `999`. El entrenamiento se realizó en el entorno de simulación Mjlab, del que deriva el identificador de tarea `Mjlab-Expressive-DemoSway-MicroDuck-HD1910`. El periodo de fase usado durante el entrenamiento fue de 21,371429 s, idéntico al valor de `command.period_s` en `params/env.yaml`, lo que indica que el robot debe accionar la señal de fase exactamente a esa cadencia.

La normalización de observaciones está embebida en `policy.onnx`, de modo que la política espera observaciones en bruto. La arquitectura interna de la red (número de capas, anchura, tipo de activación) no se detalla en la model card. El comportamiento entrenado es episódico: la política ejecuta una secuencia de 14,96 s y devuelve el robot a una pose de pie, mientras que la fase externa continúa durante 21,371429 s. El nombre "expressive-demosway" sugiere una variante de demostración con balanceo expresivo, aunque no se especifica en la documentación.

## Capacidades

- Control articular de 14 grados de libertad del microduck a 50 Hz a partir de observaciones de 61 dimensiones.
- Ejecución de una secuencia de agarre desde el suelo (*ground pick*) con retorno automático a pose de pie al final del episodio.
- Sincronización con una señal de fase periódica de 21,371429 s para coordinar el movimiento con el resto de la pila de control del robot.
- Integración con el daemon `robotctl` mediante el slot `ground_pick` y el manifiesto de esquema 2.
- Normalización de observaciones integrada en el grafo ONNX, sin preprocesado externo.
- No dispone de capacidades de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- **Demostración de agarre desde el suelo en microduck**: cargar la política en el slot `ground_pick` con `ground_pick_period = 21.371429` permite al robot ejecutar la secuencia completa de recogida y volver a la pose de pie, útil para vídeos de demostración y validación del hardware.
- **Investigación en aprendizaje por refuerzo para robótica de bajo coste**: sirve como referencia de política entrenada en Mjlab y exportada a ONNX, replicable con el repositorio `microduck_rl` para estudiar transferencia sim-a-real en cuadrúpedos pequeños.
- **Pruebas de integración del daemon `robotctl`**: al requerir una configuración de periodo muy concreta, es útil para verificar el flujo de carga de políticas comunitarias con `allow_community = true` y la lectura de parámetros desde la configuración del robot.
- **Banco de pruebas de sincronización de fase**: los modos de fallo documentados (periodo 0, negativo o demasiado grande) permiten validar el comportamiento del daemon ante configuraciones incorrectas sin riesgo de dañar el robot.
- **Educación y talleres de robótica**: el microduck es un robot accesible; esta política permite mostrar a estudiantes cómo una red RL gobierna un movimiento complejo con una señal de fase explícita.
- **Comparación de políticas episódicas frente a políticas continuas**: al ser episódica y devolver a pose de pie, facilita experimentos sobre gestión de estados y transiciones en la pila de control del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el modelo es una política ONNX de tamaño no especificado (repositorio de 0,0 GB), presumiblemente ejecutable en CPU.
- **GPU recomendadas**: no se especifican; por el tamaño del repositorio, la inferencia probablemente se ejecuta en la CPU del propio robot o en un equipo embebido.
- **GPU de consumo**: no disponible; no se confirma compatibilidad con RTX 4090 ni similares.
- **Opciones de despliegue**: ONNX Runtime a través del daemon `robotctl` del microduck; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- **Latencia y throughput**: control a 50 Hz (20 ms por tick); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas del ecosistema microduck ni modelos comparables de la misma categoría (políticas RL episódicas para cuadrúpedos de bajo coste) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- **Licencia no declarada**: no se especifica licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- **Configuración crítica de fase**: `ground_pick_period` debe fijarse exactamente en 21,371429 en la configuración del robot; un valor 0 hace que la fase salte el retorno y el movimiento no se ejecute, un valor negativo bloquea el robot en la pose de alcance impidiendo otros movimientos, y un valor mucho mayor alimenta a la red con fases no vistas durante el entrenamiento, con riesgo de fallo, cojera o caída.
- **El periodo del manifiesto no se lee**: el daemon toma el periodo de la configuración del robot, no de `manifest.json`; en un robot de fábrica el valor por defecto corresponde a la política oficial de ground pick, no a esta.
- **Comportamiento episódico**: la política dura 14,96 s y retorna a pose de pie; no está diseñada para control continuo ni para encadenar tareas sin gestión externa de estados.
- **Sin datos de sesgo, alucinación o multilingüismo**: no aplican en el sentido habitual, pero tampoco se documentan evaluaciones de robustez ante perturbaciones físicas, cambios de terreno o variaciones de carga.
- **Madurez y soporte**: cero descargas y cero likes; sin garantías de mantenimiento, documentación adicional ni soporte del autor.
- **Riesgo físico**: como política de control de un robot real, una configuración incorrecta puede provocar movimientos erráticos o caídas; se recomienda probar primero en simulación o con el robot suspendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-demosway-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
