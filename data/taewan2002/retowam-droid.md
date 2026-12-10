# taewan2002/RetoWAM-DROID

## Resumen

RetoWAM-DROID es un modelo de mundo-acción (world-action model) para robótica desarrollado por el usuario taewan2002. Se trata de un fine-tuning sobre el backbone de visión-lenguaje RetoVLM-0.8B, que se mantiene congelado durante todo el entrenamiento. Dado un conjunto de observaciones de cámara, una instrucción de tarea y el estado del robot, el modelo predice una secuencia de 30 acciones junto con una representación latente de la escena futura en cada paso. Cada acción especifica un cambio en la posición y orientación del efector final, más un comando de pinza.

El modelo se ha preentrenado sobre demostraciones de robots de un solo brazo del dataset DROID. El checkpoint publicado corresponde a la actualización final de una ejecución de 100.000 pasos con un tamaño de lote global de 512, lo que supone 51,2 millones de ventanas de entrenamiento procesadas. Es relevante en el contexto de la robótica basada en aprendizaje porque combina predicción de acciones con modelado del mundo latente, una aproximación que busca mejorar la generalización en manipulación robótica.

El repositorio ocupa 1,4 GB y contiene únicamente los pesos de la política en formato PyTorch, junto con el codificador EMA, el corrector de estado inicial, las estadísticas de normalización de acciones y la configuración de entrenamiento. No se incluye el estado del optimizador. La inferencia completa requiere el runtime propietario RetoWAM y una copia local del backbone RetoVLM-0.8B, alojado en un repositorio privado con acceso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model sobre backbone VLM (RetoVLM-0.8B congelado) |
| Parametros totales | no disponible (backbone de 0,8B; total del sistema no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt, checkpoint con pesos de politica, encoder EMA, corrector de estado inicial y estadisticas de normalizacion) |

## Arquitectura y entrenamiento

RetoWAM-DROID se construye sobre el backbone de visión-lenguaje RetoVLM-0.8B, que permanece congelado durante todo el entrenamiento. El modelo combina la percepción visual y la comprensión de instrucciones del VLM con un cabezal de política que genera secuencias de 30 acciones. Cada acción codifica un delta de posición y orientación del efector final más un comando de pinza. Además de las acciones, el modelo predice una representación latente de la escena futura en cada paso, lo que constituye el componente de "modelo del mundo" (world model) que da nombre a la familia.

El entrenamiento se realizó sobre demostraciones de robots de un solo brazo del dataset DROID, con una ejecución de 100.000 pasos, tamaño de lote global de 512 y 51,2 millones de ventanas de entrenamiento procesadas. El checkpoint incluye un codificador EMA (exponential moving average) y un corrector de estado inicial, lo que sugiere técnicas de estabilización del entrenamiento y corrección de la condición inicial de la trayectoria. No se especifican en la información disponible detalles sobre el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Predicción de secuencias de acciones robóticas: genera 30 acciones por inferencia, cada una con delta de posición, orientación del efector final y comando de pinza.
- Modelado del mundo latente: predice una representación latente de la escena futura en cada paso de la secuencia.
- Percepción multivista: procesa observaciones de cámara (el runtime se denomina MultiViewRetoWAM, lo que indica soporte de múltiples vistas).
- Condicionamiento por instrucción de tarea: acepta una instrucción en lenguaje natural para guiar la política.
- Condicionamiento por estado del robot: incorpora el estado actual del robot como entrada, con un corrector de estado inicial.
- Manipulación de un solo brazo: entrenado específicamente sobre demostraciones de robots de un solo brazo de DROID.
- No se dispone de información sobre soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Manipulación robótica de un solo brazo en entornos de laboratorio: el modelo predice secuencias de acciones de efector final y pinza a partir de observaciones de cámara e instrucciones, adecuado para tareas de pick-and-place y manipulación guiada por lenguaje.
- Investigación en world-action models: la predicción de representaciones latentes del futuro permite estudiar cómo el modelado del mundo mejora la planificación y la generalización en robótica.
- Fine-tuning sobre dominios específicos: al ser un checkpoint preentrenado sobre DROID, sirve como punto de partida para adaptar políticas a tareas concretas con datos propios.
- Evaluación de políticas condicionadas por lenguaje: útil para comparar cómo distintas instrucciones afectan a las trayectorias generadas en un mismo entorno simulado o real.
- Reproducción de experimentos de aprendizaje por imitación: el checkpoint incluye estadísticas de normalización y configuración de entrenamiento, lo que facilita reproducir el pipeline de inferencia.
- Desarrollo de sistemas de control robótico con corrección de estado inicial: el corrector de estado inicial incluido permite arrancar la política desde estados del robot ligeramente distintos a los de entrenamiento.
- No se dispone de información sobre casos de uso fuera de robótica (texto, código, visión general).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,4 GB en disco; el backbone RetoVLM-0.8B añade carga adicional no cuantificada en la información disponible.
- GPU recomendadas: la model card indica cargar el modelo en un dispositivo CUDA (`device="cuda"`), sin especificar modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible (no se especifica el consumo de VRAM total del sistema).
- Opciones de despliegue: runtime propietario RetoWAM (`retowam.multiview_policy.MultiViewRetoWAM`) junto con PyTorch y el backbone RetoVLM-0.8B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un checkpoint de nicho (world-action model para robótica de un solo brazo) sin datos públicos de rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo, lo que impide determinar si el uso comercial está permitido.
- Dependencia de un backbone privado: la inferencia completa requiere RetoVLM-0.8B, alojado en un repositorio privado con acceso restringido, y el runtime RetoWAM, lo que limita la reproducibilidad y el despliegue por terceros.
- Restricción de dominio: entrenado exclusivamente sobre demostraciones de robots de un solo brazo de DROID; no se garantiza su funcionamiento en otras morfologías o entornos.
- Sin datos de benchmarks: no hay métricas publicadas de éxito en tareas, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Idiomas: no se especifican los idiomas soportados para las instrucciones de tarea.
- Estado del optimizador omitido: el checkpoint no incluye el estado del optimizador, por lo que no es directamente reanudable para entrenamiento sin reconstruirlo.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taewan2002/RetoWAM-DROID
- Backbone RetoVLM-0.8B: https://huggingface.co/taewan2002/RetoVLM-0.8B
- Manifiesto del checkpoint: https://huggingface.co/taewan2002/RetoWAM-DROID/blob/main/checkpoint.json
