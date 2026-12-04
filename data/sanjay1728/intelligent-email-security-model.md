# Sanjay1728/intelligent-email-security-model

## Resumen

El modelo `Sanjay1728/intelligent-email-security-model` es un clasificador binario de correo electrónico (spam frente a ham) desarrollado por el usuario Sanjay1728 como parte de un proyecto académico de Máster en Aplicaciones Informáticas (MCA) titulado "Intelligent Email Security and Spam Detection System Using Machine Learning and Explainable AI". No se trata de un modelo de lenguaje ni de una red neuronal profunda: el autor indica explícitamente que el clasificador final es una Support Vector Machine lineal (Linear SVM) entrenada sobre características TF-IDF extraídas del texto del correo.

El repositorio contiene dos artefactos serializados en formato pickle: `model.pkl` (el clasificador SVM entrenado) y `trasformer.pkl` (la tubería de transformación de texto a vectores TF-IDF). El modelo se distribuye como pieza de una aplicación Streamlit que añade estimación de probabilidad de spam, análisis de riesgo de phishing basado en reglas y explicaciones de las características que motivan cada predicción.

Su relevancia es limitada fuera del ámbito docente: el repositorio no tiene descargas ni interacciones, no declara idiomas soportados, no publica arquitectura de red ni datos de entrenamiento más allá de las métricas del split de test, y la licencia figura como "other" sin términos concretos. Resulta útil como referencia de un pipeline clásico de clasificación de texto con scikit-learn, no como componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Support Vector Machine lineal (Linear SVM) sobre características TF-IDF |
| Parámetros totales | no disponible (modelo no neuronal; el número de vectores de soporte y coeficientes depende del ajuste y no se publica) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de modelos transformer; la longitud efectiva la fija el vectorizador TF-IDF) |
| Tipos de cuantización | no aplica (pesos serializados en pickle; no hay versiones GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | no disponible (el autor no declara idiomas; el comportamiento depende del corpus de entrenamiento, no especificado) |
| Licencia | other (sin términos concretos publicados) |
| Formato de pesos | pickle (`model.pkl`, `trasformer.pkl`) |

## Arquitectura y entrenamiento

El sistema no emplea una arquitectura de deep learning. El pipeline es el clásico de procesamiento de lenguaje natural con scikit-learn: vectorización TF-IDF de los mensajes de correo seguida de un clasificador SVM con kernel lineal. El autor indica que evaluó varios algoritmos de machine learning y seleccionó la Linear SVM como modelo final, aunque no detalla qué alternativas comparó ni con qué criterio. La transformación de texto se guarda por separado en `trasformer.pkl`, lo que permite reproducir la vectorización en inferencia.

No se publican datos sobre el corpus de entrenamiento: ni número de mensajes, ni procedencia del dataset, ni proporción de clases, ni proceso de limpieza, ni técnicas de validación cruzada. Tampoco hay evidencia de ajuste fino, RLHF, DPO ni de ningún mecanismo de alineación, algo esperable en un modelo de este tipo. La única información de evaluación son las métricas sobre el split de test retenido del propio proyecto, que el autor presenta como resultados experimentales y no como garantía de rendimiento en el mundo real.

## Capacidades

- Clasificación binaria de correo electrónico en las categorías spam y ham.
- Estimación de probabilidad de spam por mensaje (según la descripción de la aplicación Streamlit).
- Análisis de riesgo de phishing basado en reglas, sin verificación de reputación de URL en vivo.
- Explicabilidad: la aplicación muestra las características que contribuyen a cada predicción.
- Historial de predicciones y analíticas agregadas dentro de la aplicación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades multilingües declaradas, ni visión, ni audio, ni modo de razonamiento.

## Casos de uso

- Filtrado básico de spam en un prototipo académico: el clasificador puede integrarse en un script que vectorice el cuerpo del correo con el transformador guardado y devuelva la etiqueta spam o ham, útil para demostrar un pipeline completo de scikit-learn en un trabajo de fin de máster.
- Docencia de machine learning clásico: sirve como ejemplo reproducible de TF-IDF más SVM lineal, con métricas de test publicadas, para ilustrar el flujo de vectorización, entrenamiento y evaluación en asignaturas de NLP.
- Prueba de concepto de explicabilidad: la aplicación asociada muestra las características que empujan la predicción, lo que permite discutir en un aula cómo interpretar un modelo lineal sobre texto.
- Detección de señales de phishing en un entorno controlado: la capa de reglas puede marcar correos con patrones sospechosos, siempre como complemento y nunca como sustituto de un filtro comercial.
- Etiquetado asistido de corpus de correo: en un proyecto de investigación se podría usar para preetiquetar mensajes y revisar manualmente los casos dudosos antes de entrenar un modelo mayor.
- Comparación de referencia en experimentos: al ser un SVM lineal con métricas declaradas, puede servir como línea base frente a clasificadores neuronales o modelos de lenguaje en tareas de detección de spam.

## Benchmarks y rendimiento

El autor publica los siguientes resultados sobre el split de test retenido de su proyecto. No se aportan comparaciones con otros modelos ni detalles del conjunto de evaluación.

| Métrica | Valor |
|---|---|
| Accuracy | 99,51 % |
| Precision | 100 % |
| Recall | 97,12 % |
| F1-score | 98,54 % |
| False Positive Rate | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible, algo lógico dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU, ya que una SVM lineal sobre TF-IDF no requiere GPU.
- GPU recomendadas: ninguna; no hay soporte ni necesidad de aceleración por GPU.
- Cabe en cualquier GPU de consumo y en equipos sin GPU dedicada, siempre que haya memoria RAM suficiente para cargar los pickle y el vocabulario TF-IDF.
- Opciones de despliegue: carga directa con `pickle` o `joblib` en Python y servicio mediante la aplicación Streamlit incluida en el proyecto; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; en la práctica, una SVM lineal sobre TF-IDF suele responder en milisegundos por mensaje en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: el autor no compara con alternativas y el repositorio no incluye datos de entrenamiento ni artefactos de otros modelos. A modo orientativo de categoría, se indican clasificadores clásicos de spam con los que comparte enfoque, sin datos verificados de rendimiento comparable.

| Modelo | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| intelligent-email-security-model | TF-IDF + Linear SVM | no disponible | other | Hugging Face, 0 descargas |
| Clasificadores Naive Bayes de spam (implementaciones de referencia) | TF-IDF o bolsa de palabras + Naive Bayes | no aplica | variable según implementación | múltiples repositorios |
| Filtros bayesianos de correo (p. ej. los usados en clientes de correo) | Modelos probabilísticos sobre tokens | no aplica | variable | integrados en software de correo |

## Limitaciones y advertencias

- El propio autor advierte de que las métricas de test no garantizan rendimiento en producción; un accuracy del 99,51 % en un split concreto puede no transferirse a tráfico real.
- El detector de phishing es puramente basado en reglas y no verifica la reputación de URL en vivo, por lo que puede pasar por alto campañas sofisticadas.
- Las predicciones no deben interpretarse como garantía de que un correo es seguro.
- No se documenta el corpus de entrenamiento: se desconoce el sesgo respecto a idioma, dominio, formato o época, lo que impide evaluar su generalización.
- La licencia "other" no especifica condiciones de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Los artefactos están en pickle, formato con riesgos de seguridad al deserializar archivos de origen no verificado y sin portabilidad a runtimes distintos de Python.
- No hay versionado de modelo, ni tests, ni pipeline de evaluación reproducible más allá de las métricas declaradas.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento aparente ni comunidad que valide los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sanjay1728/intelligent-email-security-model
