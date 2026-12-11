# Superstar111/pi05-yam-sharpa-knot14-video-h20-6k

## Resumen

π0.5 two-arm knot student es una política de visión-lenguaje-acción (VLA) derivada de π0.5, el modelo base de Physical Intelligence, y ajustada con la librería openpi por el usuario Superstar111. Resuelve una tarea muy concreta: atar un nudo de as de guía (overhand knot) en una cuerda que parte en forma de arco sobre una mesa, usando dos brazos robóticos YAM, cada uno con una mano Sharpa Wave (56 articulaciones en total). Toda la información del episodio se condensa en un único comando de texto fijo: "tie an overhand knot in the rope".

El checkpoint corresponde al paso 6.000 de entrenamiento (final de la primera etapa, con decaimiento de learning rate aplicado) y se ha entrenado exclusivamente en simulación: no se ha probado en un robot real. Los datos de entrenamiento son 300 trayectorias simuladas correctas, re-renderizadas con path tracing sobre fotografías del banco de laboratorio, en tres vistas (cámara de cabeza y dos cámaras de muñeca), con 259.001 filas de entrenamiento y fragmentos de acción de horizonte 20 a 10 Hz.

El modelo es relevante como ejemplo de pipeline completo de openpi para manipulación bimanual diestra con manos de muchos grados de libertad, y como caso de estudio de generalización limitada: en la evaluación preliminar en simulación, los primeros 8 de 50 arranques de cuerda frescos dieron 0 nudos reales en 8 episodios juzgados. El repositorio ocupa 12,4 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 de openpi; transformador con proyecciones de acción ensanchadas de 32 a 56 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada de estado discreta con máximo 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de entrenamiento es una frase fija en inglés) |
| Licencia | no disponible (sujeta a los términos del modelo base `pi05_base` de Physical Intelligence; consultar openpi) |
| Formato de pesos | parámetros de openpi (checkpoint/params), con norm_stats.json y SHA256SUMS; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de una política π0.5 ajustada con openpi mediante la configuración `pi05_knot_h20`. La entrada de estado es discreta (máximo 512 tokens), el horizonte de acción es 20 a 10 Hz y el ancho de acción es 56: las proyecciones de acción del modelo base se ensancharon de 32 a 56 conservando sus valores. El entrenamiento usó AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64. La etapa 1 arranca desde `pi05_base`, dura 6.000 pasos, usa learning rate coseno de 5e-5 a 5e-6 con 500 pasos de warm-up y se ejecutó en 4 GPU H200.

Los datos son 300 trayectorias simuladas correctas generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase. En la variante "video", el agente trabajó con vídeos humanos de atado de nudos; los modelos "clean" se entrenaron con 300 trayectorias de una segunda ejecución sin vídeos humanos. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas: ambos robots y la cuerda con path tracing sobre fotografías del banco, en tres vistas (cabeza y ambas muñecas), imágenes de 284 x 160 en JPEG calidad 95. En total, 259.001 filas de entrenamiento, una por instante de consulta, cada una con un fragmento de 20 filas de objetivos articulares. No se documenta RLHF ni DPO.

## Capacidades

- Generación de acciones motoras bimanuales: devuelve `actions` de forma (20, 56) a 10 Hz para dos brazos YAM con manos Sharpa Wave.
- Control con condicionamiento visual multi-vista: consume `observation/image` (cámara de cabeza), `observation/right_wrist_image` y `observation/left_wrist_image`, cada una uint8 RGB de (160, 284, 3).
- Entrada de estado propioceptivo: `observation/state` con 56 ángulos articulares medidos en radianes (28 del robot derecho, 6 de brazo y 22 de mano, seguidos de 28 del izquierdo).
- Entrada de comando previo: `observation/previous_command_rad` con los 56 objetivos articulares enviados por última vez; las columnas de brazo (0-5 y 28-33) son offsets respecto a ese comando y las de mano son objetivos absolutos en radianes.
- Condicionamiento por prompt de texto, limitado en la práctica a la frase de entrenamiento "tie an overhand knot in the rope".
- Ejecución en bucle cerrado: la política se consulta cada 20 pasos y se ejecutan las 20 filas predichas sin recorte, hasta un máximo de 2.000 pasos (200 s).
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, matemáticas, código, visión general, audio ni modo de pensamiento.

## Casos de uso

- Investigación en manipulación bimanual diestra: sirve como punto de partida para estudiar políticas VLA con 56 articulaciones y manos de 22 grados de libertad, cargando el checkpoint en openpi y evaluando en el simulador MuJoCo-Warp.
- Reproducción de experimentos de openpi: el repositorio incluye `RUN_INFO.txt`, `norm_stats.json` y `SHA256SUMS`, lo que permite verificar la integridad de los pesos y reproducir la configuración `pi05_knot_h20`.
- Estudio de generalización en tareas de deformables: útil para analizar por qué una política entrenada con 300 trayectorias correctas obtiene 0 nudos reales en 8 arranques frescos, y para diseñar experimentos de aumento de datos o currículos.
- Aprendizaje por imitación desde datos sintéticos: caso práctico de generación de trayectorias con un agente de código autónomo y re-renderizado fotorrealista para entrenar políticas, replicable en otras tareas de una sola frase.
- Base para ajuste fino en una tarea concreta: al estar construida sobre `pi05_base` y openpi, puede servir de inicialización para otras tareas de atado o manipulación de cuerdas, sustituyendo el prompt y los datos.
- Evaluación de infraestructura de simulación: el protocolo de renderizado desde estado simulado con las mismas cámaras que en entrenamiento es reutilizable para validar pipelines de percepción-acción antes de pasar a hardware real.
- Docencia y divulgación: ejemplo compacto de ficha técnica de un checkpoint VLA con métricas de éxito explícitas y protocolo de evaluación reproducible.

## Benchmarks y rendimiento

| Metrica | Resultado | Protocolo |
|---|---|---|
| Nudos reales en arranques frescos | 0 de 8 episodios juzgados (de los primeros 8 de 50 arranques de evaluación) | Bucle cerrado en MuJoCo-Warp, 10 Hz, consulta cada 20 pasos, máximo 2.000 pasos (200 s) |
| Criterio de nudo real | Nudo de as de guía mantenido en cada uno de los últimos 10 pasos, al menos 3 cruces vistos desde arriba al final, ninguna mano sujetando la cuerda al final y arranque inicial no anudado | Evaluación a fecha de 10 de diciembre de 2026 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU de entrenamiento documentadas: 4 GPU H200 para la etapa de 6.000 pasos.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint, se requiere al menos una GPU con memoria suficiente para cargar los parámetros completos más el estado del simulador, pero no se especifica.
- ¿Cabe en GPU de consumo? no disponible; no se documenta cuantización ni versión GGUF.
- Opciones de despliegue: openpi (commit `cf1fba9`, no incluido en el repositorio) con la configuración `pi05_knot_h20` y las transformaciones de política; el simulador de evaluación es MuJoCo-Warp.
- Latencia y throughput: no disponibles; se conoce la frecuencia de control de 10 Hz y la consulta cada 20 pasos, pero no el tiempo de inferencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible | 0 nudos reales en 8 episodios juzgados (simulación) | no disponible (sujeta a términos de `pi05_base`) | Hugging Face, 0 descargas, 0 likes |
| `Superstar111/pi05-yam-sharpa-knot14-video-h20-5k` | no disponible | no disponible | no disponible (mismo run en el paso 5.000) | no disponible | Hugging Face |
| `pi05_base` (Physical Intelligence) | no disponible | no disponible | no disponible | términos de openpi | openpi / Physical Intelligence |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación: no se ha ejecutado en un robot real, y la cámara de muñeca izquierda se sitúa en la imagen especular del asiento de la derecha, sin medida en robot físico.
- Generalización muy limitada: 0 nudos reales en los 8 primeros episodios de evaluación con arranques de cuerda no vistos, sobre 50 arranques previstos.
- Prompt restringido: en la práctica solo funciona con la frase "tie an overhand knot in the rope"; no se documenta soporte multilingüe ni de instrucciones variadas.
- Dependencia de una versión modificada de openpi (commit `cf1fba9`) que no se incluye en el repositorio; sin ella no se pueden reconstruir las transformaciones de política ni la configuración.
- Licencia no declarada en el repositorio; el uso comercial queda sujeto a los términos del modelo base `pi05_base` de Physical Intelligence, que deben consultarse en openpi.
- Riesgo de sobreajuste a las condiciones de renderizado del simulador (path tracing sobre fotografías del banco, JPEG calidad 95, 284 x 160), lo que puede degradar el rendimiento ante cambios de iluminación, cámara o textura.
- Sin datos publicados de sesgos, alucinación en el sentido lingüístico, cuantización ni latencia; el modelo es de robótica y no un modelo de lenguaje de propósito general.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h20-6k
- Checkpoint relacionado (paso 5.000): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h20-5k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
