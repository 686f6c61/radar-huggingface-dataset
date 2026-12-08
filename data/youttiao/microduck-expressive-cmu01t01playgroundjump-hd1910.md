# youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910

## Resumen

`microduck-expressive-cmu01t01playgroundjump-hd1910` es una política de control robótico episódica entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal exportada a ONNX que traduce observaciones del robot (61 dimensiones) en acciones de control (14 dimensiones) a 50 Hz, con el objetivo de ejecutar una secuencia de salto en un entorno de tipo playground y devolver el robot a una postura estable de pie.

La política se publica bajo el identificador de autor `youttiao` y ocupa el slot `ground_pick` del firmware del robot. Su rasgo más singular es que está diseñada para un período de fase concreto de 38,457143 segundos, que debe configurarse manualmente en el robot mediante el parámetro `ground_pick_period`; el `manifest.json` incluido no se lee para este valor, de modo que una configuración incorrecta provoca fallos de ejecución (desde saltos de fase hasta bloqueos o caídas).

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no declara licencia ni idiomas. Es, por tanto, un artefacto experimental de investigación en robótica con refuerzo, no un modelo de propósito general, y su relevancia es acotada al ecosistema microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (arquitectura interna no especificada), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de capas). Se sabe que es una política de control con entrada de 61 dimensiones de observación y salida de 14 acciones, ejecutada a 50 Hz, con un normalizador de observaciones integrado en el propio `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto. El entrenamiento se realizó con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`), con el identificador de tarea `Mjlab-Expressive-Cmu01T01PlaygroundJump-MicroDuck-HD1910`, en la ejecución `2026-12-08_04-43-26_expressive_cmu01t01playgroundjump_hd1910` y el checkpoint `999`.

El dato técnico clave es el período de fase de entrenamiento: 38,457143 segundos, extraído de `params/env.yaml` de la ejecución y coincidente con `command.period_s`. La política es episódica: se ejecuta durante 26,92 segundos y devuelve el robot a una postura de pie, mientras que el robot la hace pasar por una fase de 38,457143 segundos. Este desacoplamiento entre duración del episodio y período de fase es la fuente de la mayoría de las advertencias operativas del autor. No se dispone de información sobre volumen de datos, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck mediante observaciones de 61 dimensiones y 14 acciones a 50 Hz.
- Ejecución de una secuencia episódica de salto en entorno playground con retorno a postura estable de pie.
- Integración con el daemon del robot a través del slot `ground_pick` y del comando `robotctl policy load`.
- Normalización de observaciones embebida en el modelo ONNX, lo que simplifica la integración al no requerir preprocesado externo.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión ni audio.
- No dispone de capacidades multilingües por no ser un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como política de referencia para reproducir el experimento de salto en microduck con el commit y checkpoint indicados, permitiendo comparar variantes de entrenamiento.
- Demostración de habilidades expresivas en robots de bajo coste: el modelo ejecuta una secuencia de salto con retorno a postura de pie, útil en vídeos de divulgación o ferias tecnológicas donde se quiera mostrar locomoción dinámica.
- Pruebas de integración del daemon microduck: al ocupar el slot `ground_pick`, permite validar el flujo `robotctl configure` → `robotctl policy load` y el manejo del parámetro `ground_pick_period`.
- Docencia en robótica con refuerzo: el modelo y su manifiesto sirven como ejemplo práctico de cómo una política entrenada en simulación se despliega en hardware real con un contrato de observaciones y acciones bien definido.
- Validación de pipelines de exportación a ONNX: útil para comprobar que el normalizador embebido y el manifiesto de esquema 2 se interpretan correctamente por el daemon.
- Experimentación con periodos de fase: permite estudiar el efecto de configurar `ground_pick_period` con valores incorrectos (0, negativos o muy grandes) y documentar los modos de fallo descritos por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta en el propio robot, no en GPU de servidor.
- GPU recomendadas: no aplica para el despliegue previsto; la inferencia se realiza en la computadora del microduck.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090, A100 ni H100.
- Opciones de despliegue: el despliegue oficial es mediante el daemon del robot con `sudo robotctl policy load ground_pick youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910`, previa configuración con `sudo robotctl configure` y `allow_community = true`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (20 ms por paso de control); no se publican cifras adicionales de latencia o throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente en 38,457143; con 0 la fase salta el retorno y el movimiento no se ejecuta, con un valor negativo la política nunca termina y el robot queda bloqueado en la postura de alcance rechazando otros movimientos, y con un valor mucho mayor la red recibe muestras de fase no vistas y puede fallar, cojear o caer.
- El valor de `ground_pick_period` no se lee de `manifest.json`; el daemon lo toma de la configuración del propio robot, que por defecto usa la tasa de la política oficial de ground pick, no la de este modelo.
- Política episódica de duración fija (26,92 s) diseñada para un período de fase concreto; no es un controlador generalista ni adaptable a otras tareas.
- Licencia no declarada: no se puede confirmar el permiso para uso comercial o redistribución.
- Sin descargas ni validación comunitaria en el momento de la consulta; el artefacto debe considerarse experimental.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas por no ser un modelo de lenguaje, pero sí existe riesgo de comportamiento inseguro en el robot si la configuración es incorrecta.
- El repositorio aparece con fecha de creación en 2026-12-07, posterior a la fecha habitual de consulta; conviene verificar la vigencia y autenticidad del artefacto antes de desplegarlo en hardware.

## Enlaces

- Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
