# padiredd/dp-toythrow-visual-2k

## Resumen

dp-toythrow-visual-2k es una política de difusión (diffusion policy) para robótica entrenada con LeRobot, publicada por el usuario padiredd. No es un modelo de lenguaje: es un controlador visuomotor que aprende a ejecutar una tarea de manipulación concreta, en este caso coger un peluche (un mini panda de IKEA DJUNGELSKOG) y lanzarlo o depositarlo en una cesta. El modelo consume observaciones visuales de tres cámaras y produce comandos de acción para un brazo robótico, siguiendo el paradigma de políticas de imitación de LeRobot.

El repositorio contiene un checkpoint principal (paso 100000) en la raíz y nueve checkpoints intermedios (de 10000 a 90000 pasos). Se entrenó con el fork lerobot-cyclo de ROBOTIS, con receta de 100000 pasos, batch de 32 y semilla 1000, sobre el dataset local `toy-throw-visual-2k-3cam`. El modelo tiene 287.533.680 parámetros y el repositorio ocupa 11,5 GB.

Su relevancia es acotada y experimental: se trata de un artefacto de investigación reproducible con una evaluación en simulación documentada layout a layout (25 configuraciones), pero con un rendimiento modesto (12 de 25 aciertos en el aspecto de entrenamiento y 4 de 25 en el aspecto real) y sin licencia declarada. Es útil como referencia para quienes trabajan con políticas de difusión en LeRobot y quieran reproducir o comparar recetas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión (diffusion policy) sobre LeRobot |
| Parametros totales | 287.533.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política visuomotora) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es una política de difusión, un enfoque que modela la distribución de acciones condicionada a observaciones mediante un proceso de difusión (ruido añadido y eliminado iterativamente). En inferencia se usa decodificación DDIM con 10 pasos y una latencia declarada de 0,6 s por ciclo, según la evaluación del autor. La entrada es visual (tres cámaras, dataset `-3cam`) y la salida son comandos de acción para el brazo robótico.

El entrenamiento se realizó con el fork lerobot-cyclo de ROBOTIS, con 100000 pasos, batch de 32, semilla 1000 y aumento de imagen activado. No se especifica en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). Tampoco se detalla la arquitectura interna de la red de difusión (número de capas, dimensión de embeddings, tipo de backbone visual).

## Capacidades

- Control visuomotor para una tarea de manipulación concreta: coger un peluche y depositarlo o lanzarlo a una cesta.
- Procesamiento de observaciones de tres cámaras (dataset `-3cam`).
- Generación de secuencias de acción mediante difusión con decodificación DDIM de 10 pasos.
- Evaluación reproducible en simulación sobre 25 layouts documentados con coordenadas en metros y distancias en centímetros.
- Checkpoints intermedios disponibles para análisis de convergencia (pasos 10000 a 90000).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades de propósito general.

## Casos de uso

- Reproducción de experimentos de políticas de difusión en LeRobot: el repositorio incluye checkpoints intermedios y layouts de evaluación, lo que permite comparar curvas de aprendizaje y recetas de entrenamiento en un entorno controlado.
- Referencia para entrenamiento de manipulación con tres cámaras: sirve como punto de partida para quienes quieran adaptar la receta (100000 pasos, batch 32, aumento de imagen) a sus propios datasets.
- Evaluación de robustez ante variaciones de layout: los 25 layouts con coordenadas concretas permiten medir la sensibilidad del modelo a la posición del objeto y de la cesta, útil para estudiar generalización espacial.
- Análisis de latencia y seguridad en control robótico: la latencia de 0,6 s y el aviso de comandos bruscos detectados por la puerta de seguridad en aproximadamente la mitad de los episodios son datos relevantes para diseñar filtros de seguridad en producción.
- Docencia e investigación en imitación visual: el modelo y sus layouts documentados son material didáctico para cursos de robótica de manipulación y aprendizaje por imitación.
- Comparación de forks de LeRobot: al haberse entrenado con el fork lerobot-cyclo de ROBOTIS, permite contrastar el comportamiento frente a recetas del LeRobot estándar.
- Pruebas de integración en simulación: el modelo puede ejecutarse en el simulador del autor para validar pipelines de evaluación antes de trasladar la política a un robot físico.

## Benchmarks y rendimiento

La model card reporta resultados de evaluación en simulación sobre 25 layouts, comparando el aspecto de entrenamiento y el aspecto real del simulador:

| Metrica | Resultado |
|---|---|
| Aciertos en cesta (aspecto de entrenamiento) | 12 / 25 |
| Aciertos en cesta (aspecto real) | 4 / 25 |
| Episodios con comandos bruscos señalados por la puerta de seguridad | aproximadamente la mitad |
| Latencia de inferencia (DDIM 10 pasos) | 0,6 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 287,5 millones de parámetros, la inferencia en precisión completa requiere del orden de 1,2 GB solo para pesos, más el coste del backbone visual y de las tres cámaras.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU consumer con 8-12 GB de VRAM sería suficiente en principio para inferencia.
- Cabe en GPU consumer: probablemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no hay confirmación del autor.
- Opciones de despliegue: librería lerobot (carga con `from_pretrained("padiredd/dp-toythrow-visual-2k")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencia de 0,6 s por ciclo de control con DDIM de 10 pasos, según la evaluación del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-toythrow-visual-2k | 287,5 M | no aplica | 12/25 (aspecto entrenamiento), 4/25 (aspecto real) | no disponible | Hugging Face |
| Otras diffusion policies de LeRobot | no disponible | no aplica | no disponible | varía | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no aplica | no disponible | varía | Hugging Face |

No se dispone de datos comparativos verificables de modelos equivalentes en la información proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Rendimiento limitado: solo 12 de 25 aciertos en el aspecto de entrenamiento y 4 de 25 en el aspecto real del simulador.
- Comandos bruscos: la puerta de seguridad marcó movimientos bruscos en aproximadamente la mitad de los episodios, lo que indica riesgo para uso en robot físico sin filtros adicionales.
- Licencia no declarada: no se indica licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- Tarea única y específica: entrenado para un peluche y una cesta concretos; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del entorno: los resultados dependen del simulador, de las tres cámaras y de la configuración exacta de los layouts documentados.
- Sin información sobre sesgos, alucinación o multilingüismo: no aplica en el sentido habitual, pero tampoco hay análisis de robustez ante cambios de iluminación, texturas u objetos distintos.
- Repositorio grande (11,5 GB) por los múltiples checkpoints, lo que encarece la descarga y el almacenamiento.
- Sin documentación sobre la arquitectura interna de la red de difusión ni sobre el dataset de entrenamiento (número de episodios, diversidad, calidad de las demostraciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/padiredd/dp-toythrow-visual-2k
- Layouts de evaluación (ejemplo): https://huggingface.co/padiredd/dp-toythrow-visual-2k/resolve/main/eval_layouts/layout_00.png
- LeRobot (librería): https://github.com/huggingface/lerobot
- Fork lerobot-cyclo de ROBOTIS: no disponible en la información proporcionada
- Paper de diffusion policy: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
