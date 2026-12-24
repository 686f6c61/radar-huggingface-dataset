# WhyNotZJ/taffy-classifier

## Resumen

TAFFY classifier es un modelo fundacional para clasificacion de datos tabulares desarrollado por el autor de Hugging Face WhyNotZJ, publicado bajo el identificador `WhyNotZJ/taffy-classifier`. Resuelve el problema de clasificacion tabular mediante aprendizaje en contexto (in-context learning): el usuario proporciona una tabla de entrenamiento etiquetada y el modelo predice las filas de test en una sola pasada hacia delante, sin ajuste fino ni pasos de gradiente. Corresponde a la variante de 4 bucles (Loop = 4) empleada en todos los resultados de clasificacion del articulo asociado.

El modelo tiene 27.568.960 parametros en FP32 (393 tensores) y se distribuye en formato `safetensors` con un tamano de repositorio de 0,1 GB. Su relevancia actual radica en que aplica el paradigma de los modelos fundacionales tabulares (aprendizaje en contexto sobre tablas) a tareas de clasificacion con un protocolo de inferencia bien definido: 32 miembros de ensamblado, ordenacion de caracteristicas mediante permutaciones Latin-square y desplazamientos ciclicos de clases. La licencia BSD 3-Clause permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular con aprendizaje en contexto (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 27.568.960 (393 tensores, FP32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor indica que el tamano de contexto esta limitado por la memoria: conjuntos de entrenamiento grandes o muchas caracteristicas requieren una GPU grande) |
| Tipos de cuantizacion | no disponible (solo se publican pesos FP32) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de bloques, mecanismo de atencion o diseno de la red). Se sabe que es un modelo fundacional tabular entrenado para clasificacion mediante aprendizaje en contexto: la funcion `fit` almacena el conjunto de entrenamiento como contexto y `predict` ejecuta una pasada hacia delante por cada miembro del ensamblado. El modelo corresponde a la configuracion de 4 bucles (Loop = 4) usada en los resultados de clasificacion del articulo.

El preentrenamiento se realizo sobre tablas sinteticas generadas por el prior TAFFY descrito en el articulo. Ese prior emplea ademas estadisticas de columnas de tablas reales publicas, por lo que, segun el propio autor, las comparaciones en benchmarks sobre esas fuentes no estan completamente fuera de muestra. No se especifica el numero de tokens ni el volumen del dataset sintetico, ni si hubo etapas de RLHF o DPO (poco habituales en este tipo de modelos tabulares). El protocolo de inferencia del articulo fija 32 miembros de ensamblado, tamano de lote 8, umbral de valores atipicos 4.0, temperatura softmax 0.9, promedio de logits entre miembros y `random_state` 42. Toda la inferencia se realiza en FP32, sin AMP, sin Flash Attention y sin cache KV.

## Capacidades

- Clasificacion tabular supervisada en una sola pasada hacia delante, dado un conjunto de entrenamiento etiquetado como contexto.
- Aprendizaje en contexto: no requiere ajuste fino ni actualizacion de gradientes.
- Soporte nativo de hasta 20 clases por pasada hacia delante; con mas de 20 clases emplea clasificacion jerarquica.
- Estimacion de probabilidades por clase (`predict_proba`) y prediccion de etiquetas (`predict`).
- Ensamblado interno de 32 miembros con permutaciones de caracteristicas y desplazamientos ciclicos de clases para robustez.
- Entrada mediante arrays de NumPy o DataFrames de pandas; con DataFrames aplica el preprocesamiento del articulo ajustado solo sobre las filas de entrenamiento.
- Deteccion de valores atipicos con umbral configurable (4.0 por defecto en el protocolo del articulo).
- Ejecucion en GPU y CPU con resultados equivalentes salvo redondeo en coma flotante.

## Casos de uso

- Deteccion de fraude en transacciones financieras: el modelo recibe una tabla historica etiquetada de transacciones (importe, hora, comercio, historial del cliente) y clasifica nuevas transacciones en una sola pasada, sin reentrenamiento, lo que facilita actualizaciones frecuentes del conjunto de referencia.
- Scoring de riesgo crediticio: con un historico de solicitudes etiquetadas como concedidas o rechazadas, el modelo estima probabilidades por clase para nuevas solicitudes; la salida `predict_proba` alimenta directamente la politica de decision.
- Triaje en entornos sanitarios: clasificacion de registros tabulares de pacientes (signos vitales, analiticas, antecedentes) en categorias de prioridad, aprovechando que el modelo no necesita ajuste fino para incorporar nuevos criterios de etiquetado.
- Clasificacion de tickets de soporte por atributos estructurados: con columnas como canal, producto, antiguedad del cliente o historial de incidencias, el modelo asigna categoria o prioridad sin entrenar un modelo especifico.
- Mantenimiento predictivo industrial: a partir de lecturas tabulares de sensores etiquetadas como operacion normal o fallo, el modelo clasifica nuevas lecturas; el ensamblado de 32 miembros con permutaciones de caracteristicas aporta estabilidad frente a relevancia variable de sensores.
- Segmentacion de clientes en marketing: clasificacion de registros tabulares de clientes (demografia, comportamiento de compra) en segmentos definidos por el negocio, con la posibilidad de redefinir etiquetas cambiando solo el conjunto de contexto.
- Control de calidad en produccion: clasificacion de lotes a partir de mediciones tabulares de proceso; la ejecucion en CPU permite desplegar el modelo en linea de fabrica sin GPU dedicada, aunque con mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos FP32 ocupan aproximadamente 110 MB (27,5 millones de parametros x 4 bytes). El consumo real depende del tamano del conjunto de contexto (filas de entrenamiento y numero de caracteristicas), que el autor senala como limitado por la memoria.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que conjuntos de entrenamiento grandes o muchas caracteristicas requieren una GPU grande.
- Cabe en GPU de consumo: si, previsiblemente, para conjuntos de contexto moderados, dado el tamano reducido de los pesos; no hay datos publicados de consumo de memoria por configuracion.
- Opciones de despliegue: libreria `taffy` (instalacion desde el repositorio de GitHub del autor), con API estilo scikit-learn (`TaffyClassifier` con `fit`, `predict` y `predict_proba`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el protocolo ejecuta 32 pasadas hacia delante por prediccion (una por miembro del ensamblado) en FP32, sin AMP ni cache KV, y la ejecucion en CPU funciona pero es lenta segun el autor.
- Reproducibilidad: resultados identicos bit a bit requieren la misma clase de hardware y las mismas versiones de librerias (`requirements-paper.txt` del repositorio de codigo).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada; no se incluye comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TAFFY classifier (WhyNotZJ/taffy-classifier) | 27.568.960 | no disponible (limitado por memoria) | BSD 3-Clause | Hugging Face |
| Alternativas de modelos fundacionales tabulares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse con tablas sinteticas derivadas de un prior que usa estadisticas de tablas reales publicas, pueden heredarse sesgos presentes en esas fuentes.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero al ser un clasificador puede producir predicciones poco calibradas en dominios alejados de la distribucion del prior; el umbral de valores atipicos (4.0 por defecto) mitiga parcialmente entradas anomalas.
- Limitaciones de contexto: el tamano de contexto esta acotado por la memoria; conjuntos de entrenamiento muy grandes o con muchas caracteristicas exigen GPU grande o resultan lentos en CPU.
- Limite de clases: nativamente hasta 20 clases por pasada hacia delante; mas clases requieren clasificacion jerarquica, con mayor coste computacional.
- Advertencia sobre evaluacion: el prior de preentrenamiento emplea estadisticas de columnas de tablas reales publicas, por lo que las comparaciones en benchmarks sobre esas fuentes no estan completamente fuera de muestra; los resultados pueden ser optimistas.
- Restricciones de licencia: BSD 3-Clause permite uso comercial con atribucion y sin respaldo del autor; revisar el repositorio de codigo y sus avisos de terceros.
- Caveat de produccion: no hay cuantizaciones publicadas (solo FP32), no hay datos de latencia ni throughput, y la reproducibilidad bit a bit depende de hardware y versiones de librerias.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el articulo figura con autor "TODO" y los enlaces al repositorio de codigo estan pendientes de publicar; el modelo debe considerarse experimental.

## Enlaces

- Hugging Face: https://huggingface.co/WhyNotZJ/taffy-classifier
- Repositorio de codigo en GitHub: pendiente de publicar segun la model card
- Articulo: "TAFFY: A Task-Adaptive Tabular Foundation Model with In-Context Diversity" (2026), autor y enlace no disponibles en la informacion proporcionada
