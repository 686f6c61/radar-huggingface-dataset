# willalexm/instant-svm

## Resumen

Instant-SVM v5 es un modelo de hiperred (hypernetwork) desarrollado por willalexm que compila instrucciones en inglés en clasificadores lineales SVM sobre embeddings congelados de pasajes de E5-base-v2. En una sola pasada, la hiperred genera 768 pesos y un sesgo que definen un clasificador binario yes/no para una instrucción dada, reutilizando los mismos embeddings de pasajes para múltiples clasificadores. El modelo base es intfloat/e5-base-v2, con 110 millones de parámetros totales y un repositorio de 1,3 GB.

La relevancia de este enfoque radica en que evita el reentrenamiento por tarea: en lugar de ajustar un clasificador para cada nueva instrucción, la hiperred produce los pesos del SVM en tiempo de inferencia, lo que permite clasificación zero-shot con coste computacional mínimo (la inferencia se ejecuta en CPU). La tarea principal es zero-shot-classification sobre texto en inglés, con un pipeline de embeddings congelados más un cabezal lineal generado dinámicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred (hypernetwork) sobre backbone E5-base-v2 congelado; genera un clasificador lineal SVM (768 pesos + 1 sesgo) |
| Parametros totales | 110.075.905 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone E5-base-v2; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | intfloat/e5-base-v2 |
| Pipeline | zero-shot-classification |
| Dimension de embedding objetivo | 768 |
| Dataset de entrenamiento | willalexm/instant-svm-tasks |

## Arquitectura y entrenamiento

Instant-SVM v5 es una hiperred que toma una instrucción en lenguaje natural (con el prefijo de consulta de E5) y genera en una sola pasada los parámetros de un clasificador lineal: un vector de pesos de 768 dimensiones y un sesgo. La clasificación se realiza puntuando embeddings de pasajes congelados de E5-base-v2 (normalizados) mediante el producto escalar con esos pesos generados. La configuración incluye parámetros como `hidden_mult`, `dropout`, `pooling`, `use_residual_w` y `use_cone_centering`, además de un `probability_map` opcional (sigmoide sobre `slope * score + intercept`) ajustado sobre tareas sintéticas.

El entrenamiento partió de la versión v2 y muestreó tareas de detección del dataset `willalexm/instant-svm-tasks` con una mezcla de 20% v2, 55% v3 y 25% v4, durante 6.400 actualizaciones de 96 reglas cada una. La función objetivo combinó entropía cruzada binaria, pérdida hinge cuadrática y regularización. Los pesos liberados corresponden a la variante `v5_mix6400`, entrenada para clasificación yes/no de propósito general, y la decisión reportada utiliza el margen cero original.

## Capacidades

- Clasificación binaria zero-shot yes/no a partir de una instrucción en inglés, generando un clasificador lineal en una sola pasada de la hiperred.
- Reutilización de embeddings de pasajes: los mismos embeddings de E5-base-v2 pueden emplearse para evaluar múltiples clasificadores generados por distintas instrucciones.
- Generación dinámica de pesos SVM (768 pesos + sesgo) sin reentrenamiento por tarea.
- Puntuación mediante márgenes con signo; umbral de decisión en margen cero.
- Mapa de probabilidad opcional (sigmoide) para convertir márgenes en probabilidades calibradas sobre tareas sintéticas.
- Inferencia en CPU sin necesidad de GPU.
- Soporte de prefijos de consulta y pasaje propios de E5 y normalización de embeddings de pasaje.
- Capacidades multilingües: no disponibles (evaluación y entrenamiento en inglés).

## Casos de uso

- Filtrado de solicitudes de reembolso en atención al cliente: la hiperred compila la instrucción "Detect requests for a refund" en un SVM que puntúa embeddings de mensajes entrantes, permitiendo enrutar tickets en tiempo real sin entrenar un clasificador específico.
- Moderación de contenido configurable: generar clasificadores ad hoc para distintas políticas (por ejemplo, detectar lenguaje ofensivo o spam) reutilizando los embeddings de pasajes ya calculados.
- Enrutamiento de correo y documentación: clasificar documentos entrantes según instrucciones definidas por el equipo, con la ventaja de que un cambio de criterio solo requiere una nueva instrucción, no un reentrenamiento.
- Detección de intención en asistentes conversacionales: generar clasificadores yes/no para intenciones concretas (por ejemplo, "¿el usuario pide cancelar su suscripción?") sobre embeddings de turnos de conversación.
- Anotación y curación de datasets: prefiltrar ejemplos candidatos con clasificadores zero-shot generados rápidamente para reducir el coste de etiquetado humano.
- Sistemas de recomendación o ranking binario: usar los márgenes del SVM como señal de relevancia para pares consulta-pasaje en pipelines de recuperación.
- Clasificación en entornos sin GPU: al ejecutarse en CPU, es adecuado para despliegues en dispositivos o servidores con recursos limitados donde no se dispone de aceleradores.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto canónico (media con la primera instrucción y umbral fijo en cero), comparando v2 y v5:

| Suite canonica | v2 AUC | v5 AUC | v2 F1 | v5 F1 |
|---|---:|---:|---:|---:|
| OOD-40 | 0,857 | 0,892 | 0,745 | 0,806 |
| OOD-5 | 0,965 | 0,974 | 0,896 | 0,913 |
| Commons | 0,718 | 0,861 | 0,578 | 0,676 |
| OpenAssistant | 0,786 | 0,845 | 0,538 | 0,584 |
| Challenge | 0,783 | 0,814 | 0,761 | 0,768 |

En instrucciones OOD-5 reformuladas, v5 rechazó el 81,7% de los negativos difíciles frente al 88,2% de v2; ambas versiones alcanzaron el 82,4% con la redacción canónica. La selección de la versión liberada se basó en la inspección de estas pruebas de regresión; la selección por AUC de desarrollo por sí sola favorecía a un modelo pairwise distinto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está diseñado para ejecutarse en CPU. El repositorio ocupa 1,3 GB, lo que da una cota superior del espacio en disco/memoria para cargar los pesos.
- GPU recomendadas: no se especifican; la model card indica explícitamente ejecución en CPU (`device="cpu"`).
- Cabe en GPU de consumo: sí, por el tamaño (110 millones de parámetros) y el diseño orientado a CPU; no se detallan modelos concretos de GPU.
- Opciones de despliegue: el ejemplo oficial usa `sentence_transformers` (SentenceTransformer para E5) junto con `safetensors` y el paquete del proyecto `instant-svm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, la model card compara la versión v5 con la versión anterior v2 del mismo modelo (ver tabla de benchmarks). No se dispone de comparativas con otros clasificadores zero-shot ni con otros modelos de la misma categoría.

## Limitaciones y advertencias

- En instrucciones OOD-5 reformuladas, v5 rechazó el 81,7% de negativos difíciles frente al 88,2% de v2 (ambas con 82,4% en la redacción canónica), lo que indica cierta pérdida de robustez ante reformulaciones.
- El entrenamiento utilizó ejemplos sintéticos con ruido en las etiquetas y sesgos de longitud; la evaluación empleó una sola semilla de entrenamiento y los conjuntos escritos por humanos tienen pocos grupos independientes. Se recomienda validar el límite de decisión y las probabilidades sobre ejemplos representativos antes de desplegar.
- El clasificador es lineal en el espacio de embeddings congelados de E5; puede tener dificultades con negación, distinciones finas y reglas que requieran contexto externo.
- La evaluación cubre únicamente inglés; no hay evidencia de rendimiento en otros idiomas.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si se permite uso comercial.
- El `probability_map` se ajustó sobre tareas sintéticas y es independiente de la regla de decisión de margen cero; las probabilidades deben interpretarse con cautela.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero los márgenes pueden ser poco fiables fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willalexm/instant-svm
- Repositorio del proyecto: https://github.com/WillMatthews/instant-svm
- Informe de experimentos v5: https://github.com/WillMatthews/instant-svm/blob/main/docs/v5.md
- Tablas completas v5: https://github.com/WillMatthews/instant-svm/blob/main/docs/v5-tables.md
- Splits y comandos de entrenamiento: https://github.com/WillMatthews/instant-svm/blob/main/docs/v5-training.md
- Dataset de tareas: https://huggingface.co/datasets/willalexm/instant-svm-tasks
- Modelo base: https://huggingface.co/intfloat/e5-base-v2
- Versión v2: https://huggingface.co/willalexm/instant-svm/tree/v2
- Diagrama del pipeline: https://huggingface.co/willalexm/instant-svm/resolve/main/docs/pipeline.svg
