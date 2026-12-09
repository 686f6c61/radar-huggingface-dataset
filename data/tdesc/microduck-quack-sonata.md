# tdesc/microduck-quack-sonata

## Resumen

quack-sonata es una política de control por aprendizaje por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es una política perpetua que genera comandos de locomoción y gestos a partir de observaciones del robot, empaquetada en formato ONNX y distribuida con la librería microduck. El autor es el usuario tdesc y el modelo se publicó en noviembre de 2026 como entrada para el espacio microduck-arena del reto "got-a-talent".

La política recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, ejecutándose de forma continua hasta que se le indique lo contrario. Forma parte de la tarea Mjlab-GotATalent-MicroDuck, entrenada con el framework mjlab sobre el simulador MuJoCo, y su comportamiento objetivo consiste en una coreografía con "canto" (secuencia de notas E5, G5, A5) y movimientos asociados.

El interés actual del modelo es acotado: se trata de un artefacto de investigación y demostración con 35 descargas y sin métricas de rendimiento publicadas más allá de su posición en el ranking del arena (106.º puesto, 110 puntos). Es relevante como ejemplo reproducible de un pipeline de entrenamiento de políticas para robótica de bajo coste con microduck, no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal, arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura de la red (número de capas, tipo de encoder, etc.). Lo que sí se especifica es la interfaz: 61 dimensiones de observación de entrada, 14 acciones de salida y una frecuencia de control de 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que la política consume observaciones en bruto sin preprocesado externo.

El entrenamiento se realizó con el framework mjlab (versión base mjlab-microduck 0.1.0, commit 1efd853be) sobre la tarea `Mjlab-GotATalent-MicroDuck`, definida en el repositorio `tdesc/microduck-challenges` (commit f2f183853). La configuración publicada incluye 512 entornos paralelos, 750 iteraciones máximas del agente, semilla 1 y arranque en caliente desde el checkpoint `model_ref.pt` (run `warmstart_ref`). Según el propio autor, el checkpoint 0 corresponde a los pesos de inicialización del warm-start y el ajuste fino estaba en curso en el momento de la publicación. El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetirlo con el mismo comando y semilla produce una política comparable, no idéntica.

## Capacidades

- Locomoción y control de un robot cuadrúpedo microduck con observaciones de 61 dimensiones y 14 acciones a 50 Hz.
- Ejecución de una coreografía con secuencia de "canto" (E5, G5, A5) según la descripción del autor.
- Comportamiento perpetuo: la política se ejecuta de forma continua hasta que se le ordene detenerse.
- Carga directa en una ranura de política del demonio del robot mediante `robotctl policy load`.
- Normalización de observaciones integrada en el ONNX, sin necesidad de pipeline de preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Demostración de locomoción en microduck: cargar la política en una ranura del robot con `robotctl policy load` para que ejecute la coreografía de canto y movimiento como exhibición en talleres o ferias.
- Reproducción de experimentos de RL en robótica: usar el comando de reproducción documentado (mismo commit, `uv.lock`, semilla 1) para estudiar la variabilidad entre ejecuciones de entrenamiento en GPU.
- Punto de partida para ajuste fino: el checkpoint 0 es un warm-start, por lo que sirve como inicialización para entrenar variantes de la tarea `Mjlab-GotATalent-MicroDuck` con nuevas recompensas o escenas.
- Validación de la interfaz de manifiestos microduck: el `manifest.json` sigue el esquema 2, útil para probar el cargador de políticas del demonio y la compatibilidad de formatos.
- Benchmark de referencia en el microduck-arena: sirve como entrada base (106.º puesto, 110 puntos) contra la que comparar políticas nuevas en el reto got-a-talent.
- Docencia en control con RL: ejemplo completo y reproducible de pipeline simulación-entrenamiento-despliegue con MuJoCo y mjlab sobre hardware de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la posición en el microduck-arena: 106.º puesto con 110 puntos (100 por primera publicación y 10 por publicación del día). No se proporcionan métricas de recompensa, tasa de éxito de la tarea ni latencia de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible. Para el entrenamiento se usó el flag `--gpu-ids None` con 512 entornos, lo que indica que el entrenamiento documentado se ejecutó sin GPU dedicada (o con configuración por defecto del framework).
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del artefacto, pero no está confirmado en la información disponible.
- Opciones de despliegue: el runtime previsto es el demonio microduck con `robotctl policy load`; la inferencia se realiza sobre `policy.onnx`, por lo que cualquier runtime ONNX compatible podría ejecutarlo, aunque no se documenta.
- Latencia y throughput: no disponibles; la frecuencia de control es de 50 Hz, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck ni datos de modelos comparables (parámetros, contexto, rendimiento, licencia) con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso para uso comercial ni para redistribución; es imprescindible contactar con el autor antes de cualquier uso fuera de investigación.
- El checkpoint 0 corresponde a los pesos de inicialización del warm-start y el ajuste fino estaba en curso en el momento de la publicación; el rendimiento del artefacto puede no reflejar el comportamiento final deseado.
- El entrenamiento no es bit-reproducible: la reproducción con la misma semilla produce pesos distintos, lo que dificulta la auditoría exacta del comportamiento.
- El modelo está diseñado específicamente para el hardware microduck; no es transferible a otras plataformas sin reentrenamiento.
- Sin métricas de rendimiento publicadas más allá del ranking del arena (106.º de un total no especificado), lo que limita la evaluación objetiva.
- Riesgo de comportamientos no deseados en el robot real: al ser una política de RL sin garantías formales de seguridad, debe probarse en entornos controlados y con supervisión.
- No se documentan sesgos, pero al no ser un modelo de lenguaje esta categoría no aplica; el riesgo relevante es el fallo físico del robot durante la ejecución.
- Idiomas no disponibles: no aplica, pero conviene señalar que la documentación está solo en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tdesc/microduck-quack-sonata
- Repositorio de retos y entrenamiento: https://github.com/tdesc/microduck-challenges
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Arena microduck: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Vídeo vertical de la coreografía: https://huggingface.co/tdesc/microduck-quack-sonata/resolve/main/clips/quack_sonata_vertical.mp4
- Vídeo horizontal de la coreografía: https://huggingface.co/tdesc/microduck-quack-sonata/resolve/main/clips/quack_sonata_landscape.mp4
