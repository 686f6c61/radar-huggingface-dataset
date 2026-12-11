# youttiao/microduck-expressive-cmu43t01walk-hd1910

## Resumen

`microduck-expressive-cmu43t01walk-hd1910` es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es un controlador episódico que genera 14 acciones de control a 50 Hz a partir de una observación de 61 dimensiones, y que se ejecuta durante 9,42 segundos antes de devolver el robot a una pose de reposo. El autor del repositorio es el usuario de Hugging Face `youttiao`, que lo publica como contribución comunitaria dentro del ecosistema de políticas del microduck.

La política se entrena con el framework `microduck_rl` (repositorio `pollen-robotics/microduck_rl`, rama `develop`) sobre la tarea `Mjlab-Expressive-Cmu43T01Walk-MicroDuck-HD1910`, en el checkpoint 999. El modelo se distribuye en formato ONNX, con el normalizador de observaciones embebido en el propio grafo `policy.onnx`, de modo que la inferencia se alimenta con observaciones en crudo.

Su relevancia es acotada pero concreta: demuestra el flujo de publicación de políticas comunitarias para robótica de bajo coste, donde un tercero entrena un comportamiento episódico y lo empaqueta con un manifiesto (`manifest.json`, esquema 2) que el daemon del robot carga mediante `robotctl policy load`. La integración exige que el parámetro `ground_pick_period` del robot coincida exactamente con el periodo de entrenamiento (13,457143 s), un detalle crítico de despliegue que el autor subraya en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX; topología de red no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de control robótico, sin entrada ni salida de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

Otros datos operativos: frecuencia de control de 50 Hz, 14 acciones de salida, 61 dimensiones de observación, duración del episodio de 9,42 s y periodo de fase de 13,457143 s.

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de capas o función de activación). Lo que sí se documenta es el pipeline de entrenamiento: la tarea `Mjlab-Expressive-Cmu43T01Walk-MicroDuck-HD1910` se ejecuta sobre el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`, en la ejecución `2026-12-08_00-52-14_expressive_cmu43t01walk_hd1910`, con checkpoint 999. El entrenamiento sigue el paradigma de reinforcement learning con observaciones proprioceptivas del robot y una señal de fase periódica que estructura el movimiento.

La innovación técnica destacable no está en la red sino en el empaquetado y la interfaz de despliegue: el normalizador de observaciones está embebido en el archivo `policy.onnx`, de modo que el consumidor no necesita replicar la normalización. Además, la política es episódica y está sincronizada con un reloj de fase: el robot impulsa la fase a la misma tasa a la que se entrenó (13,457143 s), y la política devuelve el robot a una pose de pie al final del episodio. El manifiesto declara un periodo que, según el autor, el daemon no lee; el valor efectivo se toma de la configuración del robot.

## Capacidades

- Generación de acciones de control motriz para el robot microduck a 50 Hz (14 salidas por paso).
- Ejecución de una secuencia episódica de marcha y retorno autónomo a pose de reposo tras 9,42 s.
- Consumo de observaciones proprioceptivas en crudo de 61 dimensiones, con normalización integrada en el grafo ONNX.
- Sincronización con un reloj de fase externo del daemon del robot, lo que permite encadenar la política con otras fases de comportamiento.
- Integración en el ecosistema de políticas microduck mediante `robotctl policy load` y el manifiesto de esquema 2.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento: es un controlador motor, no un modelo generativo.

## Casos de uso

- Demostración de marcha episódica en microduck: cargar la política en el slot `ground_pick` con `ground_pick_period = 13.457143` y ejecutar el ciclo de 9,42 s para observar la marcha y el retorno a pose de pie. Adecuado por su carácter autocontenido y su integración directa con `robotctl`.
- Pruebas de integración del daemon de políticas: sirve como política de referencia para validar la carga de manifiestos de esquema 2, la inyección del normalizador y el comportamiento del reloj de fase en un robot de laboratorio.
- Investigación en aprendizaje por refuerzo aplicado a robótica de bajo coste: permite reproducir el pipeline de `microduck_rl` y comparar el comportamiento del checkpoint 999 con otras políticas entrenadas en la misma tarea.
- Docencia y talleres de robótica: al ser una política episódica corta y con requisitos de hardware modestos, encaja en sesiones prácticas donde se enseña el ciclo entrenamiento-exportación-despliegue en robots cuadrúpedos pequeños.
- Benchmarking interno de controladores: usar la política como línea base de marcha para medir estabilidad, tiempo de retorno a reposo y consumo de cómputo frente a políticas propias.
- Pruebas de robustez del reloj de fase: el autor documenta explícitamente los fallos con periodo 0, negativo o demasiado grande, lo que la convierte en un caso de prueba útil para validar la gestión de fase del daemon antes de desplegar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo ONNX muy pequeño, pero no se documenta el número de parámetros ni el tamaño exacto del archivo.
- GPU recomendadas: no disponibles. Por el tamaño del artefacto y la frecuencia de control (50 Hz), es plausible la inferencia en CPU del propio robot o en una GPU de gama baja, pero esto no está confirmado en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible con certeza; el tamaño del repositorio indica que sí, pero no hay especificación oficial.
- Opciones de despliegue: el runtime previsto es el daemon del microduck mediante `robotctl policy load ground_pick youttiao/microduck-expressive-cmu43t01walk-hd1910`. Al ser ONNX, es compatible con runtimes ONNX Runtime, aunque no se documenta un flujo alternativo.
- Latencia y throughput: no disponibles. El único dato temporal es la frecuencia de control de 50 Hz y la duración del episodio de 9,42 s.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del ecosistema microduck ni datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente en 13,457143 s. Con valor 0 la fase salta el retorno y el movimiento no se ejecuta; con valor negativo la política no termina y el robot queda bloqueado en la pose de alcance; con un valor mucho mayor la red recibe muestras de fase fuera de distribución y puede fallar, cojear o caerse.
- El periodo declarado en `manifest.json` no lo lee el daemon: es documentación, no configuración efectiva. Confiar en él sin ajustar la configuración del robot provoca los fallos anteriores.
- Política episódica de 9,42 s: no está diseñada para marcha continua ni para operación indefinida.
- Requiere habilitar `allow_community = true` en la configuración del robot, lo que implica aceptar políticas de terceros no auditadas por el fabricante.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial, modificación o redistribución.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de los avisos sobre el periodo de fase; al ser un controlador motor, el riesgo principal es físico (caídas, movimientos no deseados) y debe probarse en un entorno controlado.
- Sin datos de idioma, contexto o cuantización porque no aplican a este tipo de modelo; se indica "no disponible" o "no aplica" según corresponde.
- Autor comunitario con 31 descargas y 1 like: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu43t01walk-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento (referenciado en la model card): `pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
