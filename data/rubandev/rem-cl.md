# rubandev/rem-cl

## Resumen

REM-CL (Riemannian Equilibrium Manifolds for Continual Learning) es un modelo de clasificación de imágenes desarrollado por el autor rubandev, asociado a un trabajo de investigación sobre aprendizaje continuo. El modelo combina Deep Equilibrium Models (DEQ) con un preacondicionador de variedad de Fisher riemanniana y Elastic Weight Consolidation (EWC) para mitigar el olvido catastrófico, es decir, la pérdida de rendimiento sobre tareas previas al entrenar sobre nuevas tareas.

El repositorio incluye dos checkpoints: uno entrenado en una tarea de CIFAR-100 con una precisión del 33,11 % y otro en MNIST con un 94,62 %. El modelo está orientado a la investigación en aprendizaje continuo más que a producción, y su relevancia actual radica en la combinación poco habitual de equilibrio profundo con geometría riemanniana y regularización tipo EWC.

La información disponible es escasa: no se detallan parámetros totales, longitud de contexto (no aplica a un clasificador de imágenes), composición del dataset de entrenamiento ni resultados de benchmarks comparativos. La ficha refleja fielmente lo publicado en la model card y en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Deep Equilibrium Model (DEQ) con preacondicionador de variedad de Fisher riemanniana y EWC |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés; las etiquetas de clase del dataset están en inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio PyTorch; tamaño del repo 0,0 GB) |

## Arquitectura y entrenamiento

REM-CL se basa en Deep Equilibrium Models, una familia de arquitecturas que sustituye la profundidad explícita de un transformer por la resolución iterativa de un punto fijo. Sobre esta base, el modelo incorpora un preacondicionador construido sobre la variedad de Fisher riemanniana, que modula la actualización de los pesos según la curvatura de la distribución de parámetros. A ello se suma Elastic Weight Consolidation (EWC), un mecanismo clásico de regularización que penaliza los cambios en los pesos considerados importantes para tareas anteriores.

El entrenamiento se ha realizado, según la model card, sobre tareas de CIFAR-100 y MNIST, con dos checkpoints separados por tarea. No se especifica el número de tokens ni de ejemplos, la composición exacta del dataset, la presencia de RLHF/DPO (no aplica en clasificación de imágenes) ni detalles sobre el proceso de optimización del punto fijo. La innovación técnica declarada es la combinación de equilibrio profundo con geometría riemanniana y EWC para el aprendizaje continuo.

## Capacidades

- Clasificación de imágenes en 100 clases (CIFAR-100) y 10 clases (MNIST).
- Mitigación del olvido catastrófico mediante EWC y preacondicionamiento riemanniano, orientada a escenarios de aprendizaje secuencial de tareas.
- Modelado de punto fijo mediante Deep Equilibrium Models, con resolución iterativa de la representación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingües no aplicables: solo etiquetas en inglés.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Investigación en aprendizaje continuo: el checkpoint permite reproducir y comparar experimentos de olvido catastrófico sobre CIFAR-100 y MNIST, sirviendo como línea base frente a métodos como EWC puro o replay.
- Evaluación de preacondicionadores geométricos: útil para estudiar el efecto de la variedad de Fisher riemanniana en la estabilidad del entrenamiento secuencial.
- Docencia y divulgación: los dos checkpoints (CIFAR-100 y MNIST) permiten ilustrar conceptos de equilibrio profundo y regularización en cursos de aprendizaje profundo.
- Prototipado de clasificadores de dígitos: el checkpoint MNIST (94,62 %) puede emplearse en demos educativas de reconocimiento de dígitos manuscritos.
- Experimentos de ablación: al separar checkpoints por tarea, se puede analizar la contribución de cada componente (DEQ, Fisher riemanniano, EWC) de forma aislada.
- Base para extensión a otras tareas secuenciales: el código del repositorio de GitHub permite adaptar el método a nuevos datasets de clasificación.

## Benchmarks y rendimiento

| Checkpoint | Dataset | Métrica | Resultado |
|---|---|---|---|
| cifar100_single_task | CIFAR-100 (tarea 0) | Precisión | 33,11 % |
| mnist_single_task | MNIST | Precisión | 94,62 % |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni medidas de olvido (forgetting-measure) pese a estar declaradas como métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros totales).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo; el tamaño del repositorio (0,0 GB) sugiere pesos muy ligeros, pero no se confirma.
- Opciones de despliegue: PyTorch nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de aprendizaje continuo ni con clasificadores de referencia sobre CIFAR-100 o MNIST.

## Limitaciones y advertencias

- Precisión baja en CIFAR-100 (33,11 %), muy por debajo del estado del arte en clasificación de imágenes; no apto para producción.
- No se documentan sesgos conocidos, pero al entrenar sobre CIFAR-100 y MNIST puede heredar los sesgos de esos datasets.
- Riesgo de alucinación no aplicable (no es un modelo generativo de texto), pero sí riesgo de clasificaciones erróneas en clases poco representadas.
- Limitación de idioma: solo etiquetas en inglés.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Ausencia de datos sobre parámetros, cuantización y formato de pesos, lo que dificulta la reproducibilidad y el despliegue.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rubandev/rem-cl
- GitHub (código de entrenamiento y evaluación): https://github.com/rajajayarubantt/rem-cl
