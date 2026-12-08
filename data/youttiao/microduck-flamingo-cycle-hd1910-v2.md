# youttiao/microduck-flamingo-cycle-hd1910-v2

## Resumen

`microduck-flamingo-cycle-hd1910-v2` es una política de control motriz entrenada por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje: es una política perpetua que ejecuta una habilidad concreta, mantenerse sobre una pata a la orden y volver a la postura de apoyo sobre dos patas, y que ocupa el slot `walk` del daemon de control del robot. El autor del artefacto es el usuario de Hugging Face `youttiao`, que la ha entrenado localmente contra los servomotores Feetech HD-1910 reales.

La política consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el propio fichero ONNX, de modo que el robot puede alimentarla con observaciones en bruto. Se distribuye como un único `policy.onnx` acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck.

Su relevancia es acotada pero práctica: demuestra el flujo completo de entrenamiento en simulación con `microduck_rl`, exportación a ONNX y despliegue sobre hardware real con servoactuadores de bajo coste, incluyendo un ajuste de recompensa específico (forma de rampa en la pata de balanceo) para evitar la pérdida de gradiente cuando la pata se aproxima al suelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (red neuronal; topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Slot de política | `walk` |
| Comportamiento | Perpetuo (se ejecuta hasta recibir orden de parada) |
| Hardware objetivo | Servomotores Feetech HD-1910 |

## Arquitectura y entrenamiento

El artefacto es una política de control entrenada con aprendizaje por refuerzo en simulación y exportada a ONNX para su ejecución en el daemon del robot. La tarea registrada es `Mjlab-FlamingoCycleHard-Flat-MicroDuck-HD1910`, dentro del repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`), con el identificador de ejecución `2026-12-08_13-08-47_flamingocyclehard_flat_hd1910`. El entrenamiento se realizó en local contra los servos Feetech HD-1910, con 4500 iteraciones sobre 4096 entornos paralelos, y el checkpoint seleccionado es el 3600. La topología concreta de la red (capas, anchuras, función de activación) no se detalla en la información disponible.

La innovación técnica documentada es la forma de la recompensa sobre la pata de balanceo: esta versión emplea una recompensa con forma de rampa, de modo que la pata que ya ha descendido sigue recibiendo una señal que la empuja hacia arriba en lugar de perder el gradiente cerca del suelo. El autor reporta métricas en simulación: sobre la pata izquierda la política mantiene el apoyo monopodal el 94,1 % de los fotogramas con la pata de balanceo a unos 16,0 cm del suelo, y sobre la derecha el 89,3 % con la pata de balanceo a unos 14,0 cm. El control del comportamiento se realiza mediante un vector de giro `[flag, side, 0]`, donde `flag = 1` activa el apoyo sobre una pata y `side = +1` mantiene abajo la pata derecha mientras que `-1` mantiene abajo la izquierda.

## Capacidades

- Locomoción y equilibrio: mantiene el apoyo sobre una sola pata a la orden y regresa a la postura de apoyo sobre dos patas.
- Control paramétrico del comportamiento mediante el vector de giro `[flag, side, 0]`, que selecciona la pata de apoyo.
- Ejecución perpetua: la política corre de forma continua hasta que se le indica lo contrario.
- Normalización de observaciones integrada en el ONNX: acepta observaciones en bruto sin preprocesado externo.
- Integración con el daemon de microduck mediante el slot `walk` y el manifiesto de políticas en esquema 2.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Demostración de equilibrio monopodal en microduck: cargar la política en el slot `walk` con `robotctl policy load walk youttiao/microduck-flamingo-cycle-hd1910-v2` y enviar el vector de giro para alternar entre apoyo sobre una y dos patas, útil en vídeos de presentación y validación del robot.
- Prueba de banco de los servos Feetech HD-1910: al estar entrenada contra ese modelo de servo concreto, sirve para verificar repetibilidad, par y respuesta térmica bajo ciclos de apoyo monopodal sostenido.
- Base para experimentos de reward shaping: la recompensa en rampa sobre la pata de balanceo es un punto de partida reproducible para comparar con variantes que usan recompensas con corte cerca del suelo.
- Integración en pipelines de evaluación de políticas: el formato ONNX con normalizador embebido permite ejecutar la política en un simulador o en un banco de pruebas sin reimplementar el preprocesado.
- Referencia para entrenamientos propios en `microduck_rl`: la configuración documentada (4500 iteraciones, 4096 entornos, checkpoint 3600, commit `93a150cea`) permite reproducir o extender el entrenamiento con otros servos o variantes de tarea.
- Docencia y divulgación en robótica de refuerzo: ejemplo compacto de ciclo completo simulación a real con un cuadrúpedo de bajo coste y una única política ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor únicamente reporta métricas de simulación para la habilidad entrenada:

| Metrica (simulacion) | Pata izquierda | Pata derecha |
|---|---|---|
| Mantenimiento del apoyo monopodal (% de fotogramas) | 94,1 % | 89,3 % |
| Altura de la pata de balanceo | ~16,0 cm | ~14,0 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política se ejecuta en el ordenador de a bordo del microduck, no en GPU de servidor.
- GPU recomendadas: no aplica para el despliegue en robot; para reentrenar con 4096 entornos paralelos se requiere una GPU de gama alta, aunque el modelo de GPU empleado no se documenta.
- Cabe en GPU de consumo: sí, en la medida en que una política de 61 entradas y 14 salidas en ONNX es de tamaño reducido; no se especifican requisitos mínimos.
- Opciones de despliegue: daemon de microduck mediante `robotctl policy load` (runtime ONNX); otros runtimes ONNX no están documentados para este artefacto.
- Latencia y throughput: frecuencia de control de 50 Hz (periodo de 20 ms); no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas comparables para microduck (mismo robot, mismo slot `walk` o misma tarea de equilibrio monopodal) con las que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ámbito muy restringido: ejecuta una única habilidad de equilibrio monopodal; no es un modelo de propósito general ni un modelo de lenguaje.
- Métricas únicamente en simulación: los porcentajes de 94,1 % y 89,3 % no están validados en hardware real en la información disponible.
- Entrenada específicamente contra servos Feetech HD-1910; el comportamiento puede degradarse con otros actuadores o con desgaste mecánico.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial, redistribución o modificación; es necesario contactar con el autor.
- Sin idiomas soportados ni documentación de sesgos: al no ser un modelo lingüístico, no aplican sesgos de lenguaje, pero tampoco hay análisis de robustez ante perturbaciones externas.
- Riesgo de fallo físico: una política de equilibrio monopodal mal calibrada o ejecutada sobre una superficie irregular puede provocar caídas y daños en el robot.
- Procedencia y mantenimiento: cero descargas y cero likes en el momento de la consulta, con un único autor; no hay garantía de soporte ni de actualizaciones.
- Dependencia del ecosistema microduck: requiere el daemon y el manifiesto en esquema 2; no es portable directamente a otras plataformas sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-flamingo-cycle-hd1910-v2
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento `microduck_rl` (referenciado en la model card, rama `develop`): https://github.com/pollen-robotics/microduck_rl
- Documentación del manifiesto de políticas (`docs/policy-manifest.md` en el repositorio del daemon): no disponible como URL directa en la información proporcionada
