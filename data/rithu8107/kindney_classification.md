# Rithu8107/KINDNEY_CLASSIFICATION

## Resumen

KINDNEY_CLASSIFICATION es un proyecto de clasificación de imágenes de tomografía computarizada (CT) de riñón desarrollado por el usuario Rithu8107. El sistema emplea tres modelos de deep learning entrenados con TensorFlow y Keras para clasificar las imágenes en cuatro categorías: quiste (Cyst), normal, cálculo (Stone) y tumor. El proyecto incluye una interfaz Gradio que permite comparar las predicciones de los tres modelos, analizar puntuaciones de confianza y generar informes en PDF.

El repositorio ocupa 0,1 GB y no cuenta con descargas ni likes en el momento de la consulta. La model card describe una aplicación completa con funcionalidades de comparación de modelos y recomendaciones de precauciones de salud renal, pero no proporciona detalles sobre la arquitectura específica de las redes neuronales empleadas, el dataset de entrenamiento ni métricas de rendimiento.

Se trata de un proyecto con fines educativos y de investigación, según indica el propio autor, y no está destinado a sustituir el diagnóstico médico profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deep learning con TensorFlow y Keras (arquitectura específica no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene artefactos de TensorFlow/Keras, formato exacto no especificado) |

## Arquitectura y entrenamiento

La model card indica que el proyecto utiliza tres modelos de deep learning entrenados con TensorFlow y Keras para clasificar imágenes CT de riñón en cuatro categorías. No se especifica qué arquitecturas concretas se emplean (por ejemplo, CNN, ResNet, EfficientNet u otras), ni el número de parámetros de cada modelo.

Tampoco se detallan el tamaño del dataset de entrenamiento, su composición, el número de épocas, las técnicas de aumento de datos ni si se aplicaron métodos de regularización. Las tecnologías auxiliares mencionadas son NumPy, Gradio, Matplotlib, Pandas y Scikit-learn, lo que sugiere un pipeline de entrenamiento y evaluación con métricas calculadas mediante Scikit-learn e interfaz de usuario construida con Gradio.

## Capacidades

- Clasificación de imágenes CT de riñón en cuatro categorías: quiste, normal, cálculo y tumor.
- Comparación de predicciones entre tres modelos entrenados simultáneamente.
- Análisis de puntuaciones de confianza por predicción.
- Comparación de probabilidades por clase.
- Identificación del mejor modelo para cada imagen analizada.
- Generación de informes en PDF con los resultados.
- Presentación de precauciones de salud renal asociadas a cada clasificación.
- Interfaz web interactiva mediante Gradio.

## Casos de uso

- Apoyo educativo en radiología: el sistema permite a estudiantes de medicina visualizar cómo distintos modelos de deep learning clasifican imágenes CT de riñón y comparar sus niveles de confianza, lo que facilita la comprensión de las diferencias entre arquitecturas.
- Investigación en clasificación de imágenes médicas: los tres modelos comparados permiten evaluar qué arquitectura ofrece mejores resultados en las cuatro categorías, sirviendo como punto de partida para experimentos reproducibles.
- Prototipado de herramientas de triaje asistido: la interfaz Gradio con generación de informes PDF permite demostrar un flujo completo de clasificación y documentación en entornos de laboratorio.
- Docencia en procesamiento de imágenes con TensorFlow: el proyecto ilustra un pipeline completo desde la carga de imágenes CT hasta la inferencia con comparación de modelos y métricas con Scikit-learn.
- Demostración de sistemas de soporte a la decisión: la combinación de probabilidades por clase y puntuaciones de confianza sirve para explicar conceptos de calibración y incertidumbre en modelos de visión.
- Evaluación comparativa de modelos en entornos sanitarios simulados: el módulo de identificación del mejor modelo permite estudiar estrategias de selección dinámica de clasificadores según la imagen de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,1 GB, lo que sugiere modelos ligeros que probablemente quepan en GPU de consumo, pero no se confirma).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio (0,1 GB) es plausible que los tres modelos quepan en GPUs con 4-8 GB de VRAM, aunque no hay datos que lo respalden.
- Opciones de despliegue: la model card menciona Gradio como interfaz de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de visión en TensorFlow/Keras).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre modelos comparables en la información disponible.

## Limitaciones y advertencias

- El autor indica explícitamente que el proyecto es solo para fines educativos y de investigación, y que las predicciones no sustituyen un diagnóstico médico profesional.
- No se especifica la licencia, por lo que el uso comercial queda sin definir y requiere contactar con el autor.
- No se detallan los datos de entrenamiento, lo que impide evaluar sesgos por composición del dataset (por ejemplo, desbalance entre clases o sesgos demográficos).
- No se han publicado métricas de rendimiento (precisión, sensibilidad, especificidad, AUC), por lo que no es posible evaluar la fiabilidad clínica del sistema.
- El riesgo de falsos negativos o falsos positivos en un contexto médico es alto y no está cuantificado.
- El repositorio no tiene descargas ni likes, lo que indica que no ha sido validado por la comunidad.
- No se especifica la arquitectura de los tres modelos, lo que dificulta la reproducibilidad.
- No se indica el formato exacto de los pesos ni si son compatibles con herramientas de despliegue estándar más allá de TensorFlow/Keras.

## Enlaces

- Hugging Face: https://huggingface.co/Rithu8107/KINDNEY_CLASSIFICATION
