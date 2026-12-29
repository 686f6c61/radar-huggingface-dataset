# stephenhwkin/krishti-plant-vision

## Resumen

Krishti Plant Vision es un modelo de clasificacion de imagenes basado en MobileNetV2 (variante 1.0 con resolucion de entrada 224x224) afinado para identificar enfermedades en cultivos y evaluar el estado sanitario de plantas. Lo desarrolla el usuario stephenhwkin y se publica en Hugging Face como un repositorio derivado de `google/mobilenet_v2_1.0_224`, entrenado con la libreria `transformers` y la utilidad `Trainer`.

El modelo resuelve un problema acotado de vision por computador: clasificar una imagen de hoja o planta en una de las 38 clases de enfermedades y estados sanos presentes en el conjunto New Plant Diseases Dataset, una version de Kaggle del Plant Village Dataset. Su utilidad practica radica en el bajo coste computacional de MobileNetV2, una red convolucional ligera pensada para inferencia en dispositivos con recursos limitados, lo que permite desplegarla en aplicaciones agricolas de campo o en entornos sin GPU dedicada.

Es relevante ahora como ejemplo de modelo de vision compacto y reentrenable para tareas de diagnostico fitosanitario, si bien el repositorio se encuentra en estado inicial (0 descargas, 0 likes, tamano de repo de 0.0 GB segun los metadatos disponibles) y la model card fue generada automaticamente por el Trainer, por lo que varios datos tecnicos no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (variante 1.0, entrada 224x224) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | other |
| Formato de pesos | no disponible (repo de 0.0 GB en los metadatos) |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV2, una red convolucional con bloques residuales invertidos y convoluciones separables en profundidad, disenada para maximizar la eficiencia computacional con un coste de parametros reducido. El modelo parte de los pesos preentrenados de `google/mobilenet_v2_1.0_224` y se ajusta mediante fine-tuning sobre el New Plant Diseases Dataset (version de Kaggle del Plant Village Dataset), que comprende 38 clases de enfermedades y estados sanos en cultivos comunes.

Los hiperparametros declarados en la model card son: learning rate de 5e-5, batch size de entrenamiento y evaluacion de 256, optimizador Adam con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con warmup ratio de 0.2, y 6 epocas de entrenamiento. El entrenamiento se realizo con Transformers 4.27.3, PyTorch 1.13.0, Datasets 2.1.0 y Tokenizers 0.13.2. No se documenta el uso de tecnicas de aumento de datos, RLHF/DPO (no aplicables en clasificacion de imagenes) ni estrategias de regularizacion adicionales.

## Capacidades

- Clasificacion de imagenes de plantas en 38 clases de enfermedades y estados sanos de cultivos comunes.
- Identificacion de enfermedades en hoja y evaluacion del estado sanitario de la planta.
- Inferencia ligera apta para dispositivos con recursos limitados gracias a la arquitectura MobileNetV2.
- No soporta tool calling ni function calling (modelo de vision puro).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento, vision generativa, audio ni otras modalidades.

## Casos de uso

- Diagnostico asistido en campo: clasificar fotografias de hojas capturadas con un movil para obtener una etiqueta de enfermedad entre las 38 clases, aprovechando la ligereza de MobileNetV2 para ejecucion en el propio dispositivo.
- Monitorizacion de cultivos en invernadero: integrar el clasificador en una camara fija que capture imagenes periodicamente y registre la incidencia de enfermedades a lo largo del tiempo.
- Triaje en aplicaciones agricolas: ofrecer una primera estimacion del estado sanitario antes de derivar el caso a un especialista, tal como indica la model card en su seccion de usos previstos.
- Filtrado de imagenes en bases de datos agricolas: etiquetar automaticamente conjuntos de imagenes de campo para construir inventarios de enfermedades por parcela.
- Prototipos de investigacion en vision aplicada: reentrenar o comparar arquitecturas ligeras sobre el Plant Village Dataset usando este modelo como linea base.
- Despliegue en dispositivos edge sin GPU: ejecutar el modelo en Raspberry Pi o moviles mediante ONNX o TorchScript (formato de exportacion no disponible en la documentacion).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Image Classification | New Plant Diseases Dataset (split: train) | Accuracy | 0.9541 |

El autor informa tambien en la model card de una Cross Entropy Loss de 0.15 y una Accuracy de 0.9541 sobre el conjunto de evaluacion. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por el tamano tipico de MobileNetV2 1.0 224, el modelo cabe en menos de 1 GB en precision FP32.
- GPU recomendadas: no especificadas por el autor. La arquitectura es lo suficientemente ligera para ejecutarse en cualquier GPU consumer, y tambien en CPU.
- Cabe en GPU consumer: si, por el bajo coste computacional de MobileNetV2; no se detallan modelos concretos.
- Opciones de despliegue: no documentadas en la model card; compatibilidad con frameworks estandar de PyTorch/Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krishti Plant Vision (este modelo) | MobileNetV2 1.0 224 | no disponible | no aplica | Accuracy 0.9541 (declarado) | other | Hugging Face, 0 descargas |
| google/mobilenet_v2_1.0_224 | MobileNetV2 1.0 224 | no disponible | no aplica | no disponible (modelo base preentrenado) | no disponible | Hugging Face |
| Otros clasificadores Plant Village | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se han identificado en la informacion disponible alternativas comparables con resultados publicados para el mismo conjunto de datos.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo no debe usarse como sustituto de un diagnostico real por parte de expertos.
- La model card fue generada automaticamente por el Trainer y no ha sido revisada ni completada por el autor.
- El resultado de accuracy (0.9541) procede del split de entrenamiento del dataset segun el model-index, no de un conjunto de test independiente; el autor menciona tambien una evaluacion con loss de 0.15, pero no se detallan las condiciones.
- No se documentan sesgos, cobertura geografica ni variedad de condiciones de captura (iluminacion, fondo, angulo) del dataset Plant Village, que suele estar compuesto por imagenes controladas.
- La licencia es "other" y no se especifican los terminos exactos; conviene revisar las condiciones del dataset de origen y del modelo base antes de cualquier uso comercial.
- El repositorio se encuentra en estado inicial (0 descargas, 0 likes, 0.0 GB), por lo que la calidad y reproducibilidad de los pesos no estan verificadas.
- No hay informacion sobre cuantizacion, exportacion ni soporte de despliegue en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stephenhwkin/krishti-plant-vision
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
- Dataset (Kaggle): https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset
- Plant Village Dataset (GitHub): https://github.com/spMohanty/PlantVillage-Dataset
