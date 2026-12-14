# Pandi-18/blood_cancer

## Resumen

Blood Cancer Detection Using CNN es un modelo de visión artificial publicado en Hugging Face por el usuario Pandi-18. Se trata de una red neuronal convolucional (CNN) implementada con TensorFlow y Keras, entrenada para realizar clasificación binaria de imágenes de células sanguíneas. El repositorio contiene un único artefacto, `model.h5`, junto con un archivo `requirements.txt` y la documentación del proyecto. El tamaño total del repositorio es de aproximadamente 0,1 GB.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un clasificador de imágenes de propósito específico orientado al ámbito biomédico educativo. Su relevancia es limitada y estrictamente académica, ya que el propio autor declara que no ha sido validado clínicamente y que no debe emplearse para diagnóstico médico ni para decisiones de tratamiento.

La información disponible en la model card es muy escasa: no se especifican los parámetros totales, el número de tokens de entrenamiento, la composición del dataset, el origen de las imágenes ni los resultados de evaluación. Cualquier uso en producción requeriría una validación independiente completa y una revisión regulatoria que el proyecto no ofrece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | H5 (Keras) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de una CNN construida con TensorFlow y Keras, orientada a clasificación binaria de imágenes. No se detalla el número de capas, los filtros por capa, la función de activación, el tamaño de entrada de las imágenes ni si se emplearon técnicas de regularización como dropout o batch normalization. Tampoco se especifica el número de épocas, el optimizador, la función de pérdida ni el tamaño del conjunto de entrenamiento.

No hay información sobre la procedencia del dataset de células sanguíneas, la composición de las dos clases, el balance entre ellas ni si se aplicaron aumentos de datos. No se menciona el uso de RLHF, DPO ni ninguna técnica de ajuste fino posterior. Tampoco se documentan innovaciones técnicas como atención lineal, decodificación especulativa o mecanismos híbridos, algo esperable en un clasificador convolucional de este tipo.

## Capacidades

- Clasificación binaria de imágenes de células sanguíneas en dos categorías definidas por las etiquetas de entrenamiento del autor.
- Carga e inspección del modelo mediante `tensorflow.keras.models.load_model` y `model.summary()`.
- Integración con un pipeline de Python que incluye TensorFlow, Keras, NumPy, OpenCV y Scikit-learn, según las dependencias declaradas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Docencia en visión artificial: el modelo sirve como ejemplo práctico de CNN de clasificación binaria para cursos introductorios de deep learning con TensorFlow y Keras, cargándolo con `load_model` y ejecutando `summary()` para inspeccionar la arquitectura.
- Prácticas de pregrado en bioingeniería: permite a estudiantes experimentar con preprocesado de imágenes de células sanguíneas usando OpenCV y evaluar métricas con Scikit-learn, siempre en un entorno controlado y no clínico.
- Reproducción de experimentos académicos: investigadores pueden usar el archivo `model.h5` como línea base para comparar con sus propias CNN o con arquitecturas preentrenadas, dado que el repositorio incluye `requirements.txt` para replicar el entorno.
- Prototipado de pipelines de clasificación de imágenes médicas: el modelo ejemplifica el flujo completo (carga de imagen, preprocesado, inferencia, salida de dos clases) que puede trasladarse a otros dominios con datasets propios.
- Demostración de despliegue de modelos Keras: el formato H5 permite integrar el modelo en un servicio sencillo de inferencia con TensorFlow Serving o una API Flask, útil para talleres de MLOps básico.
- Evaluación crítica de modelos no validados: el modelo puede emplearse como caso de estudio sobre los riesgos de publicar clasificadores médicos sin documentación de dataset, métricas ni validación clínica, ilustrando buenas y malas prácticas en model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye accuracy, precision, recall, F1, AUC ni matrices de confusión, y tampoco se especifica el conjunto de validación empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una CNN de tamaño desconocido dentro de un repositorio de 0,1 GB, es probable que quepa en GPU de gama baja, pero no se puede confirmar sin conocer la arquitectura.
- GPU recomendadas: no disponible. Cualquier GPU con soporte CUDA compatible con TensorFlow podría ejecutar el modelo, pero no hay datos para recomendar modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio sugiere que podría caber en GPUs de consumo, pero es una inferencia no verificada.
- Opciones de despliegue: TensorFlow Serving, API Flask con TensorFlow, o inferencia directa en Python con `load_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo Keras H5 de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de clasificación binaria de células sanguíneas, ni ofrece métricas que permitan una comparación rigurosa con alternativas como ResNet, EfficientNet o Vision Transformers ajustados al mismo dominio.

## Limitaciones y advertencias

- El autor declara explícitamente que el proyecto es solo para fines educativos y de investigación, y que no es un sistema de diagnóstico médico validado clínicamente.
- No debe usarse para diagnóstico, tratamiento ni ninguna decisión clínica sobre pacientes.
- No se documenta el dataset de entrenamiento: se desconoce su procedencia, tamaño, balance de clases y posibles sesgos demográficos o de adquisición de imagen.
- No se publican métricas de rendimiento, por lo que se desconoce la tasa de acierto, los falsos positivos y los falsos negativos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza aparente en imágenes fuera de la distribución de entrenamiento.
- No hay información sobre el rango de idiomas ni sobre el formato de las etiquetas de salida.
- La licencia MIT permite uso comercial del código y los pesos, pero ello no exime de las responsabilidades regulatorias aplicables a software sanitario.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se especifica la versión de TensorFlow ni de Keras necesaria, lo que puede provocar problemas de compatibilidad al cargar el archivo H5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pandi-18/blood_cancer
