# youttiao/microduck-expressive-cmu43t01walk-hd1910

## Resumen

`microduck-expressive-cmu43t01walk-hd1910` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo educativo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador neuronal episódico que se ejecuta a 50 Hz, recibe observaciones de 61 dimensiones y emite 14 acciones articulares, con una duración de episodio de 9,42 s y retorno a una pose de reposo al final del mismo.

El modelo se distribuye como un fichero ONNX con el normalizador de observaciones integrado, acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. Está asociado a la tarea de entrenamiento `Mjlab-Expressive-Cmu43T01Walk-MicroDuck-HD1910` dentro del repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`), y se publica bajo el autor `youttiao`, sin métricas de adopción (0 descargas, 0 likes) en el momento de la consulta.

Su relevancia es acotada pero específica: ilustra el formato de empaquetado de políticas comunitarias para microduck y expone un caso práctico de integración de una política episódica en el bucle de control del daemon del robot, con un parámetro crítico de configuración (`ground_pick_period`) que debe coincidir exactamente con el periodo de entrenamiento para que la marcha funcione.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles internos no disponibles; se distribuye como grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por tick |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Duracion de episodio | 9,42 s |
| Periodo de fase entrenado | 13,457143 s |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de activaciones). Lo que sí se documenta es el contrato de interfaz: la política consume observaciones crudas de 61 dimensiones y produce 14 acciones a 50 Hz, con el normalizador de observaciones embebido en el propio `policy.onnx`, de modo que el consumidor no debe preprocesar las observaciones. El comportamiento es episódico: la política ejecuta una marcha de 9,42 s y devuelve el robot a una pose de reposo al finalizar.

El entrenamiento se realizó con aprendizaje por refuerzo en el entorno `Mjlab-Expressive-Cmu43T01Walk-MicroDuck-HD1910`, sobre el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`), en la ejecución `2026-12-08_00-52-14_expressive_cmu43t01walk_hd1910`, checkpoint `999`. El dato técnico clave es el periodo de fase de entrenamiento de 13,457143 s, leído de `params/env.yaml` y coincidente con `command.period_s`: la política fue entrenada con esa cadencia de fase y el robot debe alimentarla con la misma, ya que el daemon no lee el periodo del manifiesto sino de la configuración del propio robot.

## Capacidades

- Generación de marcha cuadrúpeda episódica para el robot microduck, con retorno automático a pose de reposo al término del episodio.
- Control a 50 Hz con observaciones crudas de 61 dimensiones y 14 acciones articulares.
- Integración con el daemon de microduck mediante `robotctl policy load` en el slot `ground_pick`.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica el despliegue.
- Ejecución conforme al esquema 2 del manifiesto de políticas de microduck.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es exclusivamente una política motora.

## Casos de uso

- Demostración educativa de marcha cuadrúpeda: cargar la política en el slot `ground_pick` de un microduck con `allow_community = true` y `ground_pick_period = 13.457143` para reproducir la marcha entrenada durante 9,42 s con retorno a reposo.
- Investigación en aprendizaje por refuerzo robótico: usar la política como referencia de comportamiento entrenado y comparar con otras políticas del mismo repositorio (`microduck_rl`) para estudiar el efecto del periodo de fase en la estabilidad de la marcha.
- Validación de pipelines de despliegue comunitario: probar el flujo `robotctl policy load` y el esquema 2 de manifiestos en robots de laboratorio antes de adoptar políticas de terceros.
- Pruebas de robustez ante configuración incorrecta: el propio autor documenta los fallos esperados con `ground_pick_period` a 0 (la fase salta el hand-back y el movimiento no se ejecuta), negativo (la fase nunca alcanza el hand-back y el robot queda bloqueado en la pose de alcance) o demasiado grande (la red recibe muestras de fase no vistas y se producen fallos, cojera o caída), lo que convierte al modelo en un caso de estudio de acoplamiento entre política y configuración del robot.
- Docencia sobre formatos de empaquetado ONNX en robótica: inspeccionar `policy.onnx` y `manifest.json` para explicar cómo se encapsula una política de RL con su normalizador y sus metadatos de entrenamiento.
- Base para experimentos de composición de habilidades: al ocupar el slot `ground_pick`, sirve para estudiar la coordinación con otras políticas cargadas en slots distintos del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasas de éxito ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere un modelo de muy pocos parámetros, pero no se confirma la cifra.
- GPU recomendadas: no disponibles. Por el formato ONNX y el contexto de robótica embebida, es plausible la inferencia en CPU, pero no se documenta.
- Cabe en GPU de consumo: no confirmado; no se especifican requisitos.
- Opciones de despliegue: el daemon de microduck mediante `robotctl policy load ground_pick youttiao/microduck-expressive-cmu43t01walk-hd1910`; al ser ONNX, es compatible con runtimes ONNX Runtime, si bien no se documenta un flujo alternativo.
- Latencia y throughput: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz y la duración de episodio de 9,42 s.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Frecuencia | Episodio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| youttiao/microduck-expressive-cmu43t01walk-hd1910 | Política RL para microduck (ONNX) | 61 obs / 14 acciones | 50 Hz | 9,42 s | no disponible | Hugging Face |
| Otras políticas del repositorio `pollen-robotics/microduck_rl` | Políticas RL para microduck | no disponible | no disponible | no disponible | no disponible | Repositorio del proyecto |
| Política oficial `ground_pick` de microduck | Política RL de referencia del fabricante | no disponible | no disponible | no disponible | no disponible | Daemon de microduck |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- Acoplamiento estricto al periodo de fase: `ground_pick_period` debe valer exactamente `13.457143`; el manifiesto no se lee para este parámetro y el daemon toma el valor de la configuración del robot, que por defecto corresponde a la política oficial y no a esta.
- Fallos documentados por configuración incorrecta: periodo 0 impide la ejecución del movimiento; periodo negativo bloquea el robot en la pose de alcance y rechaza otras órdenes; periodo mucho mayor provoca fallos, cojera o caída por muestras de fase fuera de distribución.
- Política episódica de corta duración (9,42 s): no está diseñada para marcha continua ni para tareas fuera del episodio entrenado.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución, lo que supone un riesgo legal para producción.
- Sin métricas publicadas: no hay benchmarks, tasas de éxito ni evaluaciones de robustez que respalden el comportamiento fuera del entorno de entrenamiento.
- Requiere `allow_community = true` en la configuración del robot para cargar políticas de la comunidad, lo que implica aceptar políticas de terceros no auditadas.
- Modelo de robótica sin capacidades de lenguaje: no debe evaluarse con criterios de LLM (alucinación textual, sesgos lingüísticos, contexto de tokens).
- Adopción nula en el momento de la consulta (0 descargas, 0 likes): sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu43t01walk-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
