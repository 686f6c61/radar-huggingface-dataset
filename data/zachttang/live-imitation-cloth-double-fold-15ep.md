# zachttang/live-imitation-cloth-double-fold-15ep

## Resumen

Live Imitation for cloth double fold es una política de imitación (diffusion policy) entrenada para el plegado doble de tela en un entorno robótico real. Lo desarrolla el usuario zachttang y se distribuye como un checkpoint de JAX/Flax alojado en Hugging Face. El modelo resuelve una tarea de manipulación deformable concreta: dado el estado articular del robot y tres vistas RGB, predice secuencias de posiciones articulares absolutas para completar el plegado.

Se trata de un modelo de robótica de nicho, no de un modelo de lenguaje: no procesa ni genera texto. Su relevancia es práctica para quien trabaja en imitación visual-motora con LeRobot y quiera reproducir o adaptar una política de plegado de tela. La model card indica que fue entrenado offline sobre 200 demostraciones de LeRobot, con 15 épocas, batch de 960 y 4.740 actualizaciones del optimizador.

El repositorio ocupa 0,4 GB y contiene los pesos en formato Flax (checkpoint.msgpack) junto con el fichero de normalización (norm.json). No se especifican arquitectura detallada de la red, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion policy (JAX/Flax); detalles de la red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Flax msgpack (checkpoint.msgpack) + norm.json |
| Entradas | 14 posiciones articulares + 3 vistas RGB (cámara alta, muñeca derecha, muñeca izquierda) a 128 × 128 |
| Salidas | 5 pasos de 14 objetivos articulares absolutos a 30 Hz |
| Entrenamiento | 200 demostraciones LeRobot, 15 épocas, batch 960, 4.740 updates |

## Arquitectura y entrenamiento

La política es una diffusion policy implementada en JAX/Flax, entrenada de forma offline sobre 200 demostraciones de LeRobot de la tarea de plegado doble de tela. El entrenamiento se realizó con 15 épocas, un tamaño de batch de 960 y 4.740 actualizaciones del optimizador. El checkpoint incluye tanto los parámetros de la política como el estado del optimizador, lo que permite reanudar el entrenamiento.

La entrada combina 14 posiciones articulares con tres vistas RGB (cámara alta, muñeca derecha y muñeca izquierda), cada una redimensionada a 128 × 128 píxeles manteniendo la relación de aspecto y rellenando con negro. La política predice cinco pasos de 14 objetivos articulares absolutos a la cadencia de 30 Hz del dataset. El fichero norm.json recoge la normalización de posiciones articulares y acciones usada durante el entrenamiento. No se detalla la composición del dataset más allá del número de demostraciones ni si hubo etapas de RLHF/DPO.

## Capacidades

- Control robótico por imitación para plegado doble de tela: genera trayectorias articulares a partir de observaciones visuales y propioceptivas.
- Fusión multimodal de tres vistas RGB con el estado articular (14 dimensiones).
- Predicción de secuencias de acción de horizonte corto (5 pasos de 14 objetivos absolutos) a 30 Hz.
- Ejecución de una tarea de manipulación deformable concreta; no es un modelo generalista.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto, visión general o audio.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Reproducción de la tarea de plegado doble de tela: desplegar el checkpoint en un robot con las tres cámaras configuradas (alta, muñeca derecha, muñeca izquierda) para ejecutar la política a 30 Hz.
- Base para fine-tuning con LeRobot: el checkpoint incluye estado del optimizador, por lo que se puede reanudar o adaptar el entrenamiento a variantes de la tarea de plegado.
- Investigación en imitación visual-motora: usar la política como referencia para comparar arquitecturas de diffusion policy en manipulación deformable.
- Evaluación de robustez ante cambios de cámara o iluminación: al depender de tres vistas RGB a 128 × 128, sirve para estudiar sensibilidad a la percepción.
- Recolección de datos y análisis de normalización: norm.json permite inspeccionar los rangos articulares y de acción esperados en la tarea.
- Docencia y prototipado en robótica: ejemplo completo y ligero (0,4 GB) de pipeline JAX/Flax para políticas de imitación.
- Integración en pipelines de simulación a realidad: validar la política en simulador antes de transferirla al robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponibles; al ser JAX/Flax, se puede ejecutar en GPU NVIDIA o en CPU, aunque no se documentan requisitos.
- Cabe en GPU de consumo: probablemente sí por el tamaño del checkpoint, pero no confirmado en la información disponible.
- Opciones de despliegue: JAX/Flax con el código upstream de Live Imitation (github.com/Aneeshers/live-imitation); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la política opera a 30 Hz según la cadencia del dataset.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de diffusion policy para plegado de tela ni sus métricas.

## Limitaciones y advertencias

- Modelo de nicho: solo realiza plegado doble de tela; no generaliza a otras tareas sin reentrenamiento.
- Dependencia estricta de la configuración de entrada: 14 posiciones articulares y tres vistas RGB en un orden concreto (alta, muñeca derecha, muñeca izquierda) a 128 × 128 con padding negro; cualquier desviación puede degradar el rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Sin métricas publicadas: no hay benchmarks de éxito de la tarea ni comparaciones, lo que impide evaluar su rendimiento de forma objetiva.
- Riesgo de sobreajuste: entrenado con solo 200 demostraciones y 15 épocas; la variabilidad de escenarios reales puede reducir la robustez.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, ya que no es un modelo de lenguaje.
- Fecha de creación futura en los metadatos (2026-12-09), lo que conviene verificar antes de asumir su vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/zachttang/live-imitation-cloth-double-fold-15ep
- Código upstream Live Imitation: https://github.com/Aneeshers/live-imitation
