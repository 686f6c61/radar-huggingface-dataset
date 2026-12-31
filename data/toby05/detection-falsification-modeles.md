# Toby05/detection-falsification-modeles

## Resumen
`Toby05/detection-falsification-modeles` es un prototipo de clasificacion de imagenes orientado a la deteccion de falsificaciones en documentos, publicado por el usuario Toby05 en Hugging Face. El repositorio agrupa varios modelos entrenados con Keras y scikit-learn: una CNN, una ResNet50 y clasificadores clasicos (SVM y Random Forest) sobre 117 caracteristicas extraidas. La entrada son parches de imagen de 128x128 y la puntuacion de un documento se calcula como la media de los tres parches mas sospechosos, con umbrales almacenados en ficheros `*_seuils.json`. El CNN define una capa personalizada llamada `PasseHaut`.

El modelo se publica como demostracion tecnica, sin descargas ni likes en el momento de la consulta, y el repositorio ocupa 0,2 GB. No incluye informacion de licencia, idiomas soportados ni resultados de evaluacion publicados, por lo que su uso en produccion requeriria validacion propia. Es relevante ahora unicamente como referencia de una aproximacion hibrida (deep learning y machine learning clasico) a la verificacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN y ResNet50 (Keras) mas SVM y Random Forest (scikit-learn) sobre 117 caracteristicas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada de parches 128x128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio con libreria Keras y joblib) |

## Arquitectura y entrenamiento
El repositorio combina dos enfoques. Por un lado, modelos de vision profunda implementados en Keras: una CNN propia con una capa personalizada `PasseHaut` y una ResNet50. Por otro, clasificadores clasicos de scikit-learn (SVM y Random Forest) entrenados sobre un vector de 117 caracteristicas. La inferencia se realiza sobre parches de 128x128 y la puntuacion final del documento agrega los tres parches con mayor puntuacion de sospecha mediante su media, con umbrales definidos en ficheros `*_seuils.json`.

El dataset asociado es `Toby05/documents-falsifies`. No se han publicado datos sobre numero de ejemplos, composicion del dataset, proceso de etiquetado, numero de epocas, funciones de perdida ni si se aplico algun ajuste fino o tecnicas de regularizacion. Tampoco hay informacion sobre aumento de datos ni sobre el procedimiento de particion train/validacion/test.

## Capacidades
- Clasificacion de imagenes a nivel de parche (128x128) para distinguir documentos autenticos de falsificados.
- Agregacion de puntuaciones por documento mediante la media de los tres parches mas sospechosos.
- Clasificacion alternativa mediante SVM y Random Forest sobre 117 caracteristicas extraidas.
- Uso de umbrales configurables en ficheros `*_seuils.json` para decidir la clase final.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision mas alla de la clasificacion de parches: no disponibles.

## Casos de uso
- Verificacion preliminar de documentos escaneados en un flujo de digitalizacion: se trocea la imagen en parches de 128x128 y se aplica el modelo para marcar los tres parches con mayor puntuacion de sospecha.
- Filtro de triaje en un proceso de auditoria documental: el modelo sirve para priorizar manualmente los documentos con puntuacion superior al umbral definido en `*_seuils.json`.
- Prototipo academico para comparar enfoques de vision profunda (CNN, ResNet50) frente a clasificadores clasicos (SVM, Random Forest) sobre el mismo dataset.
- Base para construir un sistema de deteccion de manipulacion en justificantes o certificados, siempre que se reentrene y valide con datos propios.
- Integracion como componente de un pipeline de control de calidad que marque documentos para revision humana.
- Experimentacion en investigacion sobre deteccion de falsificaciones con datasets pequenos y modelos ligeros en Keras.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0,2 GB, lo que sugiere que la inferencia podria ejecutarse en GPU de consumo, aunque no hay datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del repositorio es plausible en tarjetas con 4-8 GB de VRAM, pero requiere verificacion.
- Opciones de despliegue: Keras (TensorFlow) para los modelos de vision y joblib/scikit-learn para SVM y Random Forest; no se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables en la informacion recibida.

## Limitaciones y advertencias
- Ausencia de licencia explicita: no se puede asumir uso comercial sin consultar al autor.
- Sin resultados de benchmarks ni metricas de evaluacion publicadas; no hay evidencia de precision, recall ni F1.
- Modelo en estado de prototipo, con 0 descargas y 0 likes en el momento de la consulta.
- Dependencia de una capa personalizada (`PasseHaut`) en el CNN: la carga del modelo requiere registrar esa capa en Keras.
- La agregacion por media de los tres parches mas sospechosos puede verse afectada por falsos positivos en parches con ruido o artefactos de escaneo.
- Los umbrales `*_seuils.json` son especificos del prototipo y no se documenta su calibracion.
- No se especifica el dominio de documentos usado en el entrenamiento, por lo que la generalizacion a otros tipos de documento es incierta.
- Riesgo de sesgo y de alucinacion en clasificacion no cuantificado; no hay analisis de subgrupos ni de robustez frente a compresion o cambios de resolucion.

## Enlaces
- Hugging Face: https://huggingface.co/Toby05/detection-falsification-modeles
- Dataset: https://huggingface.co/datasets/Toby05/documents-falsifies
