# youttiao/microduck-expressive-cmu05t05dancehighkick-hd1910

## Resumen

El modelo `microduck-expressive-cmu05t05dancehighkick-hd1910`, publicado por el usuario youttiao en Hugging Face, es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una política episódica que genera comandos de articulación a partir de observaciones del estado del robot, con el objetivo de ejecutar una secuencia de movimiento concreta: una patada alta de baile (high kick) inspirada en el dataset de movimiento CMU, correspondiente a la captura número 05 de la toma 05.

La política opera a 50 Hz, consume observaciones de 61 dimensiones y emite 14 acciones de control. Está diseñada como un episodio de 20,52 segundos que devuelve al robot a una postura de pie al finalizar. El robot, sin embargo, gestiona la fase mediante un periodo de 29,314286 segundos, lo que introduce un desacoplamiento entre la duración del episodio y el ciclo de fase que el demonio de control del robot debe configurar correctamente para que el movimiento se ejecute.

Su relevancia radica en que ejemplifica el ecosistema emergente de políticas de movimiento comunitarias para robots de bajo coste, distribuidas en formato ONNX con normalización integrada y un manifiesto de configuración estandarizado. El repositorio tiene un tamaño de 0,0 GB, 27 descargas y ninguna interacción social, lo que sugiere un modelo de nicho dentro de la comunidad de robótica open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control robótico (política de aprendizaje por refuerzo); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica; observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado; `manifest.json` en esquema 2 |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 20,52 s |
| Periodo de fase entrenado | 29,314286 s |
| Slot del robot | `ground_pick` |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Descargas | 27 |
| Likes | 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal (número de capas, tipo de capas, función de activación ni número de parámetros). Se trata de una política de aprendizaje por refuerzo entrenada en el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`, dentro de la ejecución `2026-12-08_07-09-13_expressive_cmu05t05dancehighkick_hd1910`, con checkpoint `999`. El identificador de tarea es `Mjlab-Expressive-Cmu05T05DanceHighKick-MicroDuck-HD1910`, lo que sugiere un entorno de entrenamiento basado en mjlab (entorno de simulación con MuJoCo) y una referencia al dataset de capturas de movimiento CMU.

El dato técnico más relevante del entrenamiento es el periodo de fase: la política fue entrenada con `trained_period_s = 29.314286`, idéntico a `command.period_s` del fichero `params/env.yaml` de la ejecución. Esto significa que el robot debe alimentar la señal de fase al ritmo exacto de 29,314286 segundos por ciclo; cualquier desviación introduce muestras de fase fuera de la distribución de entrenamiento y provoca fallos en la ejecución del movimiento. El normalizador de observaciones está integrado en el fichero `policy.onnx`, por lo que la política consume observaciones en bruto sin preprocesado externo.

## Capacidades

- Ejecución de una secuencia de movimiento específica: patada alta de baile (high kick) basada en la captura CMU 05 de la toma 05, con una duración de episodio de 20,52 segundos.
- Retorno autónomo a postura de pie al finalizar el episodio, lo que permite encadenar la política con otros movimientos sin intervención manual.
- Control de 14 articulaciones a 50 Hz a partir de observaciones de 61 dimensiones del estado del robot.
- Integración con el demonio de control del microduck mediante el slot `ground_pick` y el manifiesto de política en esquema 2.
- Normalización de observaciones integrada en el modelo ONNX, lo que simplifica el despliegue al no requerir pipeline de preprocesado.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento; no es un modelo de lenguaje ni un modelo multimodal.

## Casos de uso

- Demostración de baile en robots microduck: la política ejecuta una patada alta coreografiada durante 20,52 segundos, adecuada para exhibiciones, vídeos de divulgación y demostraciones en ferias tecnológicas donde se busca un movimiento vistoso y reproducible.
- Prueba de estrés del sistema de control: al requerir una configuración exacta del periodo de fase (29,314286 s) y del slot `ground_pick`, sirve para validar que la cadena de configuración del demonio `robotctl` y la carga de políticas comunitarias funcionan correctamente en un robot real.
- Investigación en aprendizaje por refuerzo aplicado a robótica de bajo coste: el modelo sirve como referencia reproducible de una política entrenada con mjlab y distribuida en ONNX, útil para comparar metodologías de entrenamiento y despliegue en cuadrúpedos económicos.
- Encadenamiento de secuencias de movimiento: gracias a que el episodio termina devolviendo al robot a postura de pie, la política puede combinarse con otras políticas episódicas en una secuencia de demostración más larga, siempre que se gestione el cambio de slot y periodo.
- Docencia y talleres de robótica: el modelo permite a estudiantes cargar una política comunitaria en un microduck real y observar el efecto de parámetros de configuración (periodo de fase, slot) sobre el comportamiento del robot, incluyendo los modos de fallo documentados (fase cero, fase negativa, fase excesivamente grande).
- Validación de infraestructura de políticas comunitarias: con 27 descargas y un manifiesto en esquema 2, el modelo es un caso de prueba para verificar el flujo `allow_community = true` y la carga remota de políticas desde Hugging Face en el demonio del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo se ejecuta en el propio robot microduck, no en GPU de servidor; los requisitos de cómputo son los del hardware embebido del robot.
- El fichero de pesos es un ONNX de un repositorio de 0,0 GB, lo que indica un modelo de tamaño muy reducido, compatible con la computación embebida del microduck.
- No se dispone de datos sobre VRAM, GPU recomendadas (A100, H100, RTX 4090) ni latencia y throughput, ya que el destino de despliegue es el controlador del robot a 50 Hz.
- Opciones de despliegue: demonio `robotctl` del microduck mediante `sudo robotctl policy load ground_pick youttiao/microduck-expressive-cmu05t05dancehighkick-hd1910`, con `allow_community = true` y `ground_pick_period = 29.314286` en la sección `[policy]` de la configuración.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del mismo autor ni modelos comparables de la misma categoría (políticas episódicas para microduck) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El periodo de fase `ground_pick_period` debe configurarse exactamente a `29.314286` en la configuración del robot; no se lee del `manifest.json`. Un valor de `0` hace que la fase salte el retorno y el movimiento nunca se ejecute; un valor negativo impide que el ground pick termine y el robot queda bloqueado en la postura de alcance, rechazando otros movimientos; un valor mucho mayor alimenta a la red con muestras de fase no vistas durante el entrenamiento, lo que puede provocar fallos, cojera o caída.
- La política es episódica y específica para un movimiento concreto; no es un modelo generalista de control ni de lenguaje.
- El modelo no ha sido validado de forma independiente: 27 descargas, 0 likes y ningún benchmark publicado.
- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial; se recomienda contactar con el autor antes de cualquier despliegue productivo.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por no tratarse de un modelo de lenguaje, pero sí existe riesgo de comportamiento físico inseguro si la configuración del robot no coincide exactamente con la esperada por la política.
- El repositorio tiene un tamaño de 0,0 GB y fue creado y actualizado el 2026-12-08, lo que sugiere un artefacto reciente y sin historial de mantenimiento.
- El modelo requiere habilitar `allow_community = true` en la configuración del robot, lo que implica confiar en políticas de terceros no auditadas por el fabricante.

## Enlaces

- Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu05t05dancehighkick-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio
