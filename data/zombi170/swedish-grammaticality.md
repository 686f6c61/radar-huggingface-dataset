# zombi170/swedish-grammaticality

## Resumen

Swedish grammaticality es un modelo de clasificación de texto en sueco que asigna a cada fragmento una puntuación entre 0 y 1, donde los valores altos indican texto gramatical y los bajos texto con errores gramaticales. Lo desarrolla el usuario zombi170 y se construye como un ajuste fino de AI-Sweden-Models/ModernBERT-base, un transformer encoder de 149,6 millones de parámetros. La salida es un único logit y la puntuación final se obtiene aplicando la función sigmoide sobre él.

El modelo resuelve la detección automática de errores gramaticales en sueco, una tarea relevante para la corrección de textos de estudiantes, la evaluación de sistemas de generación de lenguaje y el control de calidad en pipelines editoriales. Se entrena sobre 111.843 textos que combinan corpus de errores reales (DaLAJ-GED, ScaLA-sv) con errores sintéticos verificados contra el léxico SALDO y ejemplos de Wikipedia en sueco.

Es relevante porque aplica la arquitectura ModernBERT, con atención de contexto largo y eficiencia mejorada, a una tarea lingüística de baja cobertura como es la gramaticalidad del sueco, y porque publica los datos de entrenamiento y el código de reproducción, algo poco habitual en modelos de esta categoría. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), ajustado para clasificación de secuencias con una única salida logit |
| Parametros totales | 149.605.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | sueco (sv) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de AI-Sweden-Models/ModernBERT-base, un encoder de la familia ModernBERT con 149,6 millones de parámetros, y sustituye la cabeza de clasificación por una capa con una sola salida logit. La puntuación de gramaticalidad se obtiene como sigmoid(logit), de modo que el modelo produce un valor continuo entre 0 y 1. El ajuste fino se realizó con AutoModelForSequenceClassification de la librería Transformers.

El entrenamiento usó 111.843 textos: el conjunto de entrenamiento de DaLAJ-GED, ScaLA-sv, los ejemplos de entrenamiento de la tarea original y oraciones de Wikipedia en sueco y de DaLAJ a las que se inyectaron errores sintéticos validados con SALDO. Los objetivos asignados fueron 0,95 para texto correcto y 0,45, 0,25 y 0,10 para 1, 2 y 3 o más errores, con pérdida de entropía cruzada binaria. Se entrenó durante 2 épocas con tamaño de lote efectivo 32, tasa de aprendizaje 3e-5, 6 % de warm-up, decaimiento lineal, precisión bf16 y semilla 0. El checkpoint se seleccionó por el mejor Spearman en el conjunto de desarrollo de DaLAJ-GED. Los errores sintéticos son locales (flexión, preposiciones, orden de palabras, omisiones y compuestos separados), lo que condiciona el tipo de error que el modelo detecta mejor.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 para cada texto de entrada.
- Detección de errores locales: flexión, preposiciones, orden de palabras, omisiones y compuestos separados.
- Clasificación por lotes eficiente: procesa múltiples textos con padding y truncamiento mediante el tokenizador de Transformers.
- Integración con pipelines de clasificación de texto: compatible con AutoModelForSequenceClassification y AutoTokenizer.
- Ejecución en CPU con throughput alto: 11.600 textos por minuto en un Apple M4 Pro, incluida la carga del modelo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No soporta visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección de textos de estudiantes de sueco: el modelo puntúa redacciones y permite priorizar las que contienen más errores gramaticales para revisión humana, gracias a su correlación de 0,721 con las etiquetas de DaLAJ-GED.
- Evaluación de sistemas de generación de texto en sueco: se puede usar como métrica automática de fluidez gramatical en pipelines de evaluación de modelos de lenguaje entrenados para sueco.
- Control de calidad editorial: filtrado previo de textos antes de publicación, marcando fragmentos con puntuaciones bajas para revisión.
- Detección de errores en aprendizaje de lenguas: integración en herramientas de feedback para estudiantes de sueco como segunda lengua, aprovechando el entrenamiento sobre el corpus de aprendices DaLAJ-GED.
- Filtrado de datos de entrenamiento: descartar oraciones mal formadas de corpus web antes de usarlas para entrenar otros modelos.
- Procesamiento por lotes a gran escala: con 11.600 textos por minuto en CPU, es viable puntuar corpus completos sin GPU.
- Monitorización de contenido generado en producción: detectar degradación gramatical en textos generados automáticamente y activar alertas cuando la puntuación media cae por debajo de un umbral.

## Benchmarks y rendimiento

| Conjunto de prueba | Spearman | ROC-AUC |
|---|---|---|
| Conjunto de prueba de la tarea (120 textos) | 0,806 | 0,962 |
| DaLAJ-GED test (4.371 oraciones de aprendices) | 0,721 | 0,916 |

Rendimiento medido en CPU Apple M4 Pro, incluida la carga del modelo: 11.600 textos por minuto con 1.200 textos; el conjunto de prueba de 120 textos tarda 2,4 s.

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 149,6 millones de parámetros y el repositorio ocupa 0,6 GB en safetensors; en fp32 necesita aproximadamente 0,6 GB de memoria y en bf16 alrededor de 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100. Funciona bien en RTX 4090, RTX 3060 o incluso en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, incluidas las integradas con memoria compartida suficiente.
- Opciones de despliegue: Transformers con AutoModelForSequenceClassification, el script predict.py del repositorio para archivos JSONL, y cualquier servidor de inferencia compatible con modelos de clasificación de Transformers (por ejemplo, pipelines de Hugging Face o endpoints de inferencia). No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: 11.600 textos por minuto en CPU Apple M4 Pro con 1.200 textos; el conjunto de 120 textos tarda 2,4 s. No se proporcionan datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zombi170/swedish-grammaticality | 149,6 M | no disponible | Puntuación de gramaticalidad en sueco | apache-2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | no disponible en la información proporcionada | no disponible | Modelo base encoder para sueco | no disponible en la información proporcionada | Hugging Face |
| Modelos de DaLAJ-GED | no disponible | no disponible | Detección de errores gramaticales en sueco | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los errores sintéticos usados en el entrenamiento son locales (flexión, preposiciones, orden de palabras, omisiones, compuestos separados); el modelo es más débil en errores de elección léxica, semánticos y de discurso.
- El texto de entrenamiento es mayoritariamente enciclopédico (Wikipedia) y sueco de aprendices, por lo que otros géneros pueden obtener puntuaciones distintas.
- Las puntuaciones están graduadas por número de errores, no son probabilidades calibradas; un 0,5 no implica necesariamente una probabilidad del 50 % de ser gramatical.
- Riesgo de sesgo de dominio: al entrenarse sobre todo con Wikipedia y DaLAJ, puede penalizar variedades dialectales, registros coloquiales o textos especializados que se desvían de esos estilos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir falsos positivos y falsos negativos en la detección de errores, especialmente en errores semánticos o de discurso.
- Solo soporta sueco; no es multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre el rendimiento en dominios distintos a los de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zombi170/swedish-grammaticality
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base
- Repositorio de código, paper y reproducción: https://github.com/zombi170/swedish-grammaticality
- Datos de entrenamiento: https://huggingface.co/datasets/zombi170/swedish-grammaticality-data
