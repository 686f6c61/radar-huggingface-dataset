# saken6/cupstack_act_fill_light

## Resumen

`cupstack_act_fill_light` es una política ACT (Action Chunking Transformer) entrenada con la librería LeRobot 0.4.4 para la tarea de apilamiento de vasos `HCIS-CupStacking-SingleArm-v0` del entorno de simulación Isaac Sim, dentro del curso Physical AI (TAICA, otoño de 2026). El modelo ha sido desarrollado por el usuario `saken6` y se publica en Hugging Face como un checkpoint de robótica (pipeline `robotics`) con 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB.

Se trata de un modelo pequeño y especializado, no de un modelo de lenguaje: mapea observaciones visuales y de estado del brazo robótico a secuencias de acciones discretas (chunks de 100 acciones). Fue entrenado desde cero durante 40.000 actualizaciones sobre 145 demostraciones del dataset `saken6/cupstack_fill_light`, con batch size 8, learning rate 1e-5 y semilla 1000.

Su relevancia es acotada: es un artefacto de proyecto académico con una tasa de éxito de 8/50 en la evaluación del curso (semilla 42), útil como referencia reproducible de entrenamiento ACT en LeRobot y como ejemplo de pipeline completo de imitación en simulación, pero sin pretensiones de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk size de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo implementa una política ACT, un transformer encoder-decoder que recibe observaciones (imágenes de cámara y estado propioceptivo del brazo) y predice un chunk de 100 acciones consecutivas, lo que reduce el error de acumulación típico de políticas paso a paso. La configuración de entrenamiento indicada en la model card es: chunk size 100, batch size 8, learning rate 1e-5, semilla 1000, 40.000 actualizaciones sobre 145 demostraciones.

El dataset de entrenamiento es `saken6/cupstack_fill_light`, que según la model card corresponde a las demostraciones tras aplicar los rellenos de posición de vasos e iluminación (`training_episodes.json`). No se especifica el número de tokens ni la composición detallada del dataset, ni si hubo fases de RL o ajuste posterior; el entrenamiento es de imitación supervisada desde cero con LeRobot 0.4.4.

## Capacidades

- Generación de acciones robóticas en chunks de 100 pasos para el brazo único del entorno `HCIS-CupStacking-SingleArm-v0`.
- Control de política visual-motora (visuomotor policy) a partir de observaciones de cámara y estado del robot.
- Ejecución de la tarea de apilamiento de vasos en simulación Isaac Sim.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Reproducción de experimentos académicos: sirve como checkpoint de referencia para comparar configuraciones de ACT (chunk size, batch, learning rate) en la tarea de cup stacking del curso Physical AI.
- Línea base de imitación en simulación: permite medir la tasa de éxito de una política ACT entrenada con 145 demostraciones antes de probar variantes con más datos o data augmentation.
- Estudio de sensibilidad al dataset: al haberse entrenado tras los rellenos de posición e iluminación, es útil para analizar cómo afectan esas modificaciones del dataset al rendimiento (8/50 en la evaluación del curso).
- Integración en pipelines LeRobot: se carga directamente con la librería `lerobot` y puede encadenarse en scripts de evaluación sobre Isaac Sim para generar logs comparables.
- Docencia y formación: ejemplo completo y reproducible de entrenamiento desde cero de una política ACT con hiperparámetros documentados.
- Prototipado de evaluación en robótica: punto de partida para construir harness de evaluación con semillas fijas (la model card reporta semilla 42) y comparar políticas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Evaluación del curso (seed 42) | 8/50 |
| Actualizaciones de entrenamiento | 40.000 |
| Demostraciones de entrenamiento | 145 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros en safetensors, el peso en FP32 ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el cuello de botella real es la simulación Isaac Sim, que requiere GPU con soporte RTX (por ejemplo, RTX 3060 o superior) y no la política en sí.
- Cabe en GPU consumer: sí, la política ocupa ~0,2 GB; la simulación Isaac Sim es la que impone requisitos.
- Opciones de despliegue: carga mediante la librería `lerobot` (formato safetensors); no se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, otras políticas ACT publicadas en LeRobot (por ejemplo, checkpoints de tareas como `aloha` o `pusht`) comparten arquitectura y formato, pero no se han incluido datos de parámetros, contexto, rendimiento ni licencia en la información disponible para establecer una comparativa numérica.

## Limitaciones y advertencias

- Tasa de éxito baja: 8/50 en la evaluación del curso con semilla 42, insuficiente para uso en producción.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro.
- Dominio muy restringido: solo cubre la tarea `HCIS-CupStacking-SingleArm-v0` en Isaac Sim; no generaliza a otras tareas ni a robots reales sin reentrenamiento.
- Dependencia del entorno: requiere LeRobot 0.4.4 e Isaac Sim para evaluación; no hay evidencia de transferencia sim-to-real.
- Sesgos y alucinación: no aplican en el sentido de modelos de lenguaje, pero la política puede fallar de forma sistemática ante condiciones de iluminación o posiciones de vasos fuera de la distribución de entrenamiento.
- Documentación escasa: no se detallan composición del dataset, número de episodios por variante ni métricas intermedias de entrenamiento.
- Sin garantías de mantenimiento: repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto académico.

## Enlaces

- Hugging Face: https://huggingface.co/saken6/cupstack_act_fill_light
- Dataset: https://huggingface.co/datasets/saken6/cupstack_fill_light
- Código y logs de evaluación: https://github.com/midnightsun6/physical-ai26-course-project
