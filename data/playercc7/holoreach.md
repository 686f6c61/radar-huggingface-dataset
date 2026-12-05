# playercc7/holoreach

## Resumen

HoloReach es un checkpoint de política de control corporal completo (whole-body control) entrenado mediante aprendizaje por refuerzo para el manipulador móvil humanoide Galaxea R1 Pro. Lo publica el usuario playercc7 en Hugging Face bajo licencia Apache 2.0, junto con el código de entrenamiento, preparación de datos, evaluación y exportación alojado en GitHub. No se trata de un modelo de lenguaje, sino de una política neuronal compacta (unos 14 MB de pesos) que mapea observaciones del robot a comandos de control de todo el cuerpo.

El modelo se distribuye en dos formatos: un checkpoint PyTorch (`holoreach-10k.pt`) y su exportación a ONNX (`holoreach-10k.onnx`), lo que facilita el despliegue en tiempo real sin depender del framework de entrenamiento. El nombre "10k" hace referencia a las 10.000 actualizaciones de entrenamiento a partir de las cuales se generó el checkpoint.

Su relevancia radica en que aborda una tarea difícil en robótica: el seguimiento de objetivos de alcance (reach) con estabilidad postural en un humanoide con base móvil, verificado tanto en simulación (MuJoCo) como en una batería de estrés sim-to-real. La model card reporta resultados de benchmark en CPU con cero caídas en la suite extendida de 28 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de redes neuronales para control robótico (RL); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible (pesos de 14.075.186 B en `.pt` y 14.137.044 B en `.onnx`) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la topología interna de la red (capas, dimensiones de observación o acción, tipo de encoder). Se sabe que es una política entrenada con aprendizaje por refuerzo para whole-body tracking sobre el Galaxea R1 Pro, un humanoide con base móvil y manipulador. El checkpoint publicado corresponde a 10.000 actualizaciones de entrenamiento ("10k"), y el repositorio de GitHub referenciado contiene el pipeline completo de preparación de datos, entrenamiento, evaluación y exportación.

Como innovación técnica destacable, el modelo incluye una exportación a ONNX verificada con paridad numérica frente a PyTorch en CPU: la diferencia absoluta máxima reportada es de 1,31e-6, por debajo del umbral de 1e-5. Esto indica que la política puede ejecutarse en runtimes de inferencia ligeros y portables, lo que es relevante para despliegue en hardware de control robótico. No se especifican en la información disponible el número de tokens o episodios de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Control corporal completo (whole-body control) del humanoide Galaxea R1 Pro: genera comandos de control para el conjunto del cuerpo.
- Seguimiento de objetivos de alcance (reach tracking) con estabilidad postural.
- Teleoperación: el modelo está etiquetado para este uso y forma parte del pipeline de HoloReach.
- Inferencia en simulación MuJoCo, según los tags del repositorio.
- Exportación ONNX con paridad numérica verificada frente a PyTorch en CPU.
- Robustez sim-to-real: evaluado en una batería de estrés específica (ver benchmarks).
- No dispone de tool calling, capacidades de agente, multilingües, visión, audio ni modo de razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Teleoperación de humanoides: el modelo puede servir como política base para que un operador controle el Galaxea R1 Pro con seguimiento corporal completo, reduciendo la carga de control manual.
- Investigación en aprendizaje por refuerzo para robótica: al publicarse con código de entrenamiento y evaluación, permite reproducir experimentos y comparar variantes de recompensa o currículos de entrenamiento.
- Punto de partida para fine-tuning: el checkpoint de 10k actualizaciones puede usarse como inicialización para tareas de manipulación específicas sobre el mismo robot.
- Validación de pipelines sim-to-real: la batería de estrés reportada (95/112 episodios asentados, 0 caídas) lo hace útil como referencia para medir la transferencia de políticas entrenadas en MuJoCo.
- Despliegue embebido con ONNX Runtime: dado el tamaño reducido (unos 14 MB) y la paridad numérica verificada, es adecuado para ejecutar la política en hardware de a bordo con runtime ONNX.
- Benchmarking de estabilidad postural: la suite de 28 casos con métricas de error de posición (6,91 mm global, 3,88 mm parcial, 25,12 mm completo) y tilt máximo de 2,34° permite usarlo como línea base en evaluaciones de control.

## Benchmarks y rendimiento

Resultados reportados en la model card (verificados en CPU):

| Suite | Resultado |
|---|---|
| Suite extendida de 28 casos | 28/28 asentados, 0 caídas; error global 6,91 mm; error parcial 3,88 mm; error completo 25,12 mm; tilt máximo 2,34° |
| Batería de estrés sim-to-real | 95/112 asentados, 0 caídas |
| Paridad ONNX Runtime vs PyTorch CPU | Diferencia absoluta máxima 1,31e-6 (< 1e-5) |

No se han publicado resultados de benchmarks estándar de robótica (por ejemplo, tasas de éxito en tareas de manipulación comparables entre políticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan unos 14 MB, por lo que la política cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU moderna es suficiente para la inferencia de la política. Para el entrenamiento (10.000 actualizaciones en MuJoCo) se requiere hardware más potente, no detallado en la información disponible.
- Compatibilidad con GPU consumer: sí, dado el tamaño reducido de los pesos.
- Opciones de despliegue: ONNX Runtime (paridad verificada en CPU) y PyTorch; el entorno de simulación de referencia es MuJoCo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de whole-body control para el Galaxea R1 Pro ni resultados de terceros con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Específico de hardware: la política está entrenada para el Galaxea R1 Pro; no se garantiza su transferencia a otras plataformas sin reentrenamiento o adaptación.
- Cobertura sim-to-real parcial: la batería de estrés reporta 95/112 episodios asentados (17 sin asentar), aunque sin caídas; conviene validar en el robot físico antes de uso en producción.
- Arquitectura no documentada: la model card no describe la topología de la red, las dimensiones de observación/acción ni el diseño de recompensa, lo que dificulta la auditoría técnica.
- Sin datos de sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco se documentan sesgos de política (por ejemplo, dependencia de condiciones iniciales o de distribución de entrenamiento).
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es la generalización fuera de distribución en escenarios no vistos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se indican restricciones adicionales en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/playercc7/holoreach
- Código, preparación de datos, entrenamiento, evaluación y exportación: https://github.com/TomCC7/holoreach
- Checkpoint PyTorch: https://huggingface.co/playercc7/holoreach/resolve/main/holoreach-10k.pt
- Exportación ONNX: https://huggingface.co/playercc7/holoreach/resolve/main/holoreach-10k.onnx
