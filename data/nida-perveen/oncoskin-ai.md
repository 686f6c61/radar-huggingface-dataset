# Nida-Perveen/OncoSkin-AI

## Resumen

OncoSkin-AI es un modelo de clasificacion de imagenes basado en una red neuronal convolucional (CNN) desarrollado por Nida-Perveen y publicado en Hugging Face. Su proposito es clasificar lesiones cutaneas a partir de imagenes dermatoscopicas, una tarea de apoyo al diagnostico en dermatologia conocida como deteccion de cancer de piel. El modelo se distribuye como un archivo Keras/TensorFlow (`best_skin_model.h5`) bajo licencia MIT, con el pipeline `image-classification` y etiquetas que apuntan a imagenes medicas, cancer de piel y CNN.

El modelo es relevante en la interseccion de IA medica e imagen digital: la clasificacion automatica de lesiones pigmentadas mediante CNN es una aplicacion consolidada de aprendizaje profundo en dermatologia, y la disponibilidad de pesos bajo licencia permisiva (MIT) facilita su evaluacion y reutilizacion experimental. No obstante, la informacion publicada es muy limitada: no se detallan parametros, conjunto de datos de entrenamiento, clases de salida, metricas ni requisitos de hardware, y el repositorio figura con 0.0 GB de tamano y 0 descargas.

Dado el estado incipiente de la ficha publica, cualquier uso debe considerarse experimental y no apto para decisiones clinicas sin validacion adicional, ajuste fino y supervision profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) en Keras/TensorFlow |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | Keras H5 (`best_skin_model.h5`, TensorFlow/Keras) |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de una CNN para clasificacion de lesiones cutaneas a partir de imagenes dermatoscopicas, con pesos en formato Keras (`best_skin_model.h5`). No se especifica la topologia concreta (por ejemplo, si emplea una red tipo ResNet, EfficientNet o una arquitectura propia), el numero de capas ni los parametros totales.

Tampoco se detallan el conjunto de datos de entrenamiento, el numero de imagenes, la composicion de las clases, las tecnicas de aumento de datos ni si hubo etapas de validacion cruzada o ajuste fino. No consta informacion sobre procesos de regularizacion, funcion de perdida, optimizador ni metricas de evaluacion (exactitud, sensibilidad, AUC). Todo ello debe marcarse como no disponible hasta que el autor publique actualizaciones o artefactos adicionales.

## Capacidades

- Clasificacion de imagenes dermatoscopicas de lesiones cutaneas en categorias (las clases concretas no estan declaradas en la informacion disponible).
- Inferencia sobre imagenes individuales mediante el pipeline `image-classification` de Hugging Face.
- Carga directa en entornos Keras/TensorFlow mediante el archivo `best_skin_model.h5`.
- Demo publica disponible en Spaces (segun la model card).
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, generacion de texto ni multimodalidad texto-imagen.
- Sin capacidades multilingues: al ser un clasificador de imagenes, no procesa lenguaje natural.

## Casos de uso

- Triaje preliminar de lesiones cutaneas en investigacion dermatologica: el modelo puede preclasificar imagenes dermatoscopicas para priorizar revisiones por especialistas en estudios retrospectivos.
- Docencia y formacion: integracion en entornos educativos para ilustrar como una CNN discrimina patrones visuales en imagenes medicas.
- Evaluacion comparativa de pipelines de imagen medica: puede servir como referencia inicial frente a otros clasificadores dermatoscopicos en entornos de investigacion.
- Prototipos de aplicacion movil de tamizaje: el formato H5 permite desplegar el modelo en backends TensorFlow/Keras para pruebas de concepto en escenarios controlados.
- Deteccion exploratoria de sesgo y robustez: util para analizar el comportamiento de CNN entrenadas en subconjuntos pequenos de imagenes dermatoscopicas.
- Base para ajuste fino: por su licencia MIT, puede reentrenarse con datasets propios cumpliendo requisitos de gobernanza de datos medicos y validacion regulatoria.
- Automatizacion de etiquetado asistido en repositorios de imagenes clinicas, siempre con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano real de la CNN, que no se declara. Para una CNN tipica de clasificacion de imagenes (del orden de millones de parametros) cabria esperar unos cientos de megabytes a pocos gigabytes en precision completa, pero no es un dato confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en modelos CNN de tamano moderado, pero no verificable con la informacion proporcionada.
- Despliegue: carga mediante Keras/TensorFlow (`best_skin_model.h5`); no constan conversiones a formatos como ONNX, TFLite, TensorRT, GGUF ni soporte documentado de servidores como vLLM, TGI o Triton.
- Latencia y throughput estimados: no disponible.
- Alternativa CPU: la inferencia en CPU es viable para CNN pequenas, pero sin datos de latencia publicados no puede confirmarse.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OncoSkin-AI | CNN (Keras) | no disponible | no aplica | MIT | Hugging Face (repo con 0.0 GB y 0 descargas) |
| Alternativas de clasificacion dermatoscopica | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no constan arquitectura detallada, parametros, dataset, clases de salida ni metricas; cualquier afirmacion de rendimiento seria especulativa.
- Riesgo de alucinacion y falsos positivos/negativos: en imagen medica, errores de clasificacion pueden tener consecuencias clinicas graves; el modelo no debe usarse como herramienta diagnostica autonoma.
- Sesgos potenciales derivados de un conjunto de entrenamiento no documentado (distribucion de tonos de piel, tipos de lesiones, condiciones de captura), no verificables.
- Limitaciones de dominio: solo procesa imagenes dermatoscopicas; no maneja texto, contexto conversacional ni otros tipos de imagen.
- Licencia MIT: permite uso comercial y modificaciones, pero impone mantener el aviso de copyright y la declaracion de licencia; no existe garantia de aptitud clinica.
- Uso en produccion: no recomendado sin validacion externa, aprobacion regulatoria pertinente (por ejemplo, marcado CE como dispositivo medico) y supervision de profesionales sanitarios.
- Repositorio con 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere madurez muy temprana y falta de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nida-Perveen/OncoSkin-AI
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Nida-Perveen/OncoSkin-AI
