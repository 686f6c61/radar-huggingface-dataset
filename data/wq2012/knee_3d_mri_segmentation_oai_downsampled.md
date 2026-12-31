# wq2012/knee_3d_mri_segmentation_OAI_downsampled

## Resumen

`wq2012/knee_3d_mri_segmentation_OAI_downsampled` es el modelo baseline v1 de segmentación de 6 estructuras (3 huesos y 3 cartílagos) en resonancia magnética (MRI) 3D de rodilla, desarrollado por Quan Wang y publicado en Hugging Face dentro de la librería `kneeseg`. No es un modelo neuronal: es un conjunto de clasificadores Random Forest y Semantic Context Forests serializados con `joblib`, entrenados sobre el dataset OAI (Osteoarthritis Initiative) reescalado a 112 x 140 x 140 vóxeles con espaciado isotrópico de 1,0 mm.

El modelo resuelve el problema de segmentación automática multiestructura (fémur, cartílago femoral, tibia, cartílago tibial, rótula y cartílago rotuliano) mediante dos pasadas de inferencia de contexto, y se distribuye como referencia reproducible del pipeline `kneeseg`. Su relevancia actual es principalmente metodológica: el propio autor lo marca como obsoleto frente a las variantes con atlas subcondral, que alcanzan un DSC medio global de 0,9081 frente al rendimiento claramente inferior de este baseline.

El repositorio ocupa 6,4 GB y contiene cuatro checkpoints en formato `joblib`, además del fichero de partición `oai_split.json`. La licencia es MIT y no se declara ningún idioma natural soportado (es un modelo de imagen médica, no de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense Auto-Context Random Forest (hueso) y Semantic Context Forest (cartilago), dos pasadas |
| Parametros totales | no disponible (modelos basados en arboles; el tamano se mide en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje); entrada de imagen de 112 x 140 x 140 voxeles a 1,0 x 1,0 x 1,0 mm |
| Tipos de cuantizacion | no disponible (checkpoints joblib en coma flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de segmentacion de imagen medica) |
| Licencia | MIT |
| Formato de pesos | joblib (`bone_rf_p1.joblib`, `bone_rf_p2.joblib`, `cartilage_rf_p1.joblib`, `cartilage_rf_p2.joblib`) |

Tamano de los ficheros publicados:

| Fichero | Tamano | Funcion |
|---|---|---|
| `bone_rf_p1.joblib` | 4,74 GB | Segmentacion de hueso, pasada 1 |
| `bone_rf_p2.joblib` | 739,96 MB | Segmentacion de hueso, pasada 2 |
| `cartilage_rf_p1.joblib` | 819,90 MB | Segmentacion de cartilago, pasada 1 |
| `cartilage_rf_p2.joblib` | 139,86 MB | Segmentacion de cartilago, pasada 2 |
| `oai_split.json` | no disponible | Definicion exacta del split 128 entrenamiento / 31 evaluacion |

Etiquetas de salida: `1` femur, `2` cartilago femoral, `3` tibia, `4` cartilago tibial, `5` rotula, `6` cartilago rotuliano.

## Arquitectura y entrenamiento

La arquitectura es un esquema de bosques aleatorios con contexto secuencial en dos pasadas: una pasada inicial (Pass 1) que produce una segmentacion aproximada y una segunda pasada (Pass 2) que vuelve a clasificar cada voxel incorporando la prediccion de la primera pasada como contexto, en linea con el planteamiento de auto-context y Semantic Context Forests. Los huesos se modelan con Dense Auto-Context Random Forest y los cartilagos con Semantic Context Forest.

Los datos provienen de OAI: 176 imagenes MRI 3D de 160 x 384 x 384 voxeles y resolucion 0,7 x 0,364 x 0,364 mm, reescaladas a 112 x 140 x 140 voxeles y 1,0 x 1,0 x 1,0 mm. Tras eliminar las imagenes sin etiquetas de verdad de terreno para las 6 estructuras quedan 159 imagenes (17 descartadas, listadas en la model card). El split es 80/20 a nivel de exploracion: 128 imagenes de entrenamiento y 31 de evaluacion, definido en `oai_split.json`. De los 84 sujetos unicos del conjunto, 82 estan en entrenamiento y 30 en evaluacion; 28 de las 31 exploraciones de evaluacion pertenecen a sujetos cuyo otro punto temporal (V00 o V01) esta en entrenamiento, y solo 3 exploraciones de evaluacion provienen de 2 sujetos completamente no vistos.

No se documenta el numero de arboles, profundidad, numero de caracteristicas por split ni hiperparametros de entrenamiento. La model card enlaza el paper arXiv:1307.2965 como referencia metodologica y cita el articulo "Semantic Context Forests for Learning-Based K..." (autores: Quan Wang, Dijia Wu, Le Lu, Meizhu Liu, Kim L. Boyer y Shaohua Kevin Zhou), truncado en la informacion disponible.

## Capacidades

- Segmentacion multiestructura en 6 clases sobre MRI 3D de rodilla: femur, cartilago femoral, tibia, cartilago tibial, rotula y cartilago rotuliano.
- Inferencia en dos pasadas con refinamiento de contexto (Pass 1 + Pass 2) para hueso y cartilago.
- Ejecucion via libreria `kneeseg` con las clases `BoneClassifier` y `CartilageClassifier`.
- Salida en volumen etiquetado a resolucion de 1,0 mm isotropico sobre rejilla de 112 x 140 x 140.
- Capacidad de evaluacion reproducible mediante `oai_split.json` (metricas Dice a nivel de estructura).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan modos especiales (thinking, vision multimodal, audio) ni otras modalidades de imagen distintas de MRI de rodilla OAI a la resolucion indicada.

## Casos de uso

- Investigacion reproducible en segmentacion de rodilla: replicar los resultados publicados del baseline v1 partiendo del split exacto `oai_split.json` y las cuatro checkpoints `joblib` con la libreria `kneeseg`.
- Linea base de comparacion (baseline) para nuevos metodos: sirve como referencia cuantitativa frente a las variantes con atlas subcondral, que superan ampliamente su DSC en las 6 estructuras.
- Segmentacion rapida de huesos en estudios OAI reescalados: los huesos obtienen DSC medio de 0,7130 (femur), 0,7545 (tibia) y 0,5209 (rotula), suficiente para tareas exploratorias de localizacion gruesa.
- Preprocesado de pipelines de analisis morfometrico: la salida de 6 etiquetas sobre volumen isotropico de 1,0 mm puede alimentar calculos volumetricos brutos o regiones de interes aguas abajo.
- Validacion de herramientas de imagen medica: usando el codigo abierto MIT y las checkpoints fijas como test de regresion de la libreria `kneeseg` (carga, inferencia y metricas).
- Prototipado educational o de laboratorio en entornos sin GPU: al ser bosques aleatorios sobre CPU, permite probar el flujo completo a pequena escala antes de pasar a modelos de mayor precision.
- Nota de uso: para casos con requisitos de precision clinica o de investigacion seriosa, el propio autor recomienda las variantes con atlas subcondral en lugar de este baseline.

## Benchmarks y rendimiento

Evaluado sobre las 31 exploraciones de test reservadas (`oai_split.json`; desviacion tipica indicada con `ddof=0` y, entre parentesis, con `ddof=1`):

| Estructura | Baseline v1 (media ± desv.) | Atlas subcondral v2 (media ± desv.) |
|---|---|---|
| Femur (`1`) | 0,7130 ± 0,0673 | 0,9408 ± 0,0339 (0,0345) |
| Tibia (`3`) | 0,7545 ± 0,0598 | 0,9669 ± 0,0129 (0,0131) |
| Rotula (`5`) | 0,5209 ± 0,0831 | 0,9639 ± 0,0210 (0,0214) |
| Cartilago femoral (`2`) | 0,5171 ± 0,0716 | 0,8811 ± 0,0188 (0,0191) |
| Cartilago tibial (`4`) | 0,4134 ± 0,0888 | 0,8698 ± 0,0230 (0,0233) |
| Cartilago rotuliano (`6`) | 0,3633 ± 0,1406 | 0,8263 ± 0,0677 (0,0688) |

Resumen agregado del modelo recomendado (variante atlas subcondral) sobre el mismo conjunto de test: 0,9572 DSC medio en los 3 huesos, 0,8591 en los 3 cartilagos y 0,9081 global en 6 estructuras. Para el baseline v1 no se publica el promedio global en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 6,44 GB en total (4,74 GB el checkpoint de hueso Pass 1, 739,96 MB hueso Pass 2, 819,90 MB cartilago Pass 1 y 139,86 MB cartilago Pass 2).
- Memoria RAM: no se publica cifra oficial de VRAM/RAM en inferencia. Por el tamano de los volumentes serializados, la carga requiere al menos del orden de los 6,5 GB de RAM libres para el conjunto de checkpoints; no disponible una medicion exacta.
- GPU: no es necesaria; los bosques aleatorios con `joblib` se ejecutan en CPU. No hay requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: irrelevante, no aplica al ser inferencia en CPU.
- Opciones de despliegue: libreria `kneeseg` (GitHub y PyPI), con `BoneClassifier` y `CartilageClassifier`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son herramientas aplicables a modelos `joblib` de bosques aleatorios).
- Latencia y throughput: no disponibles; la informacion proporcionada no incluye tiempos de inferencia por volumen.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | DSC 6 estructuras (medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/knee_3d_mri_segmentation_OAI_downsampled` (este) | 6,44 GB en `joblib` | MRI 3D 112 x 140 x 140 a 1,0 mm | Huesos 0,7130 / 0,7545 / 0,5209; cartilagos 0,5171 / 0,4134 / 0,3633 | MIT | Hugging Face, `kneeseg` |
| `wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas` | 1,33 GB en `joblib` (4,8x menor) | MRI 3D 112 x 140 x 140 a 1,0 mm | 0,9081 (3 huesos 0,9572; 3 cartilagos 0,8591) | MIT | Hugging Face, `kneeseg` |
| `wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas` | no disponible | SKI10 + OAI (dominio cruzado) | no disponible | MIT (segun repositorio de la coleccion) | Hugging Face, `kneeseg` |
| `wq2012/knee_3d_mri_segmentation_SKI10` | no disponible | SKI10 (4 estructuras) | no disponible | MIT (segun repositorio de la coleccion) | Hugging Face, `kneeseg` |

La comparativa relevante es interna de la familia `wq2012`: el baseline v1 queda muy por debajo de la variante con atlas subcondral en las 6 estructuras (diferencia de 0,23 a 0,44 puntos de DSC segun estructura) y ocupa 4,8 veces mas espacio en disco.

## Limitaciones y advertencias

- Precisión baja en cartílago: DSC medio de 0,3633 (cartilago rotuliano), 0,4134 (tibial) y 0,5171 (femoral), con desviaciones que llegan a ±0,1406, lo que desaconseja su uso para cuantificacion clinica de cartilago.
- Precisión limitada en rotula (0,5209): rendimiento moderado incluso en hueso.
- Riesgo de fuga de sujeto en la evaluacion: de las 31 exploraciones de test, 28 pertenecen a sujetos cuyo otro punto temporal (V00 o V01) esta en entrenamiento; solo 3 exploraciones provienen de 2 sujetos no vistos, por lo que las metricas pueden ser optimistas respecto a una generalizacion a sujetos nuevos.
- Dominio muy restringido: entrenado sobre OAI reescalado a 1,0 mm isotropico; no se documenta robustez con otras resoluciones, secuencias, fabricantes de escaner o conjuntos como SKI10 (para ellos existen modelos especificos y el modelo unificado SKI10 + OAI).
- No es un modelo de lenguaje: no hay capacidades de texto, razonamiento ni multilingues; no aplica tool calling ni uso como agente.
- Restricciones de licencia: MIT permite uso comercial, pero el conjunto de datos original OAI tiene sus propias condiciones de acceso y atribucion que deben respetarse al usar el modelo con datos derivados.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el propio autor desaconseja su uso frente a las versiones con atlas subcondral.
- No se documentan sesgos ni riesgos de alucinacion en el sentido de modelos generativos, pero si el riesgo de errores de segmentacion sistematicos en estructuras pequenas (cartilagos) y en sujetos con patologia severa o artefactos no representados en el split.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled
- GitHub de la libreria `kneeseg`: https://github.com/wq2012/kneeseg
- PyPI `kneeseg`: https://pypi.org/project/kneeseg/
- Coleccion Knee MRI Segmentation: https://huggingface.co/collections/wq2012/knee-mri-segmentation
- Modelo recomendado OAI 6 estructuras: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas
- Modelo recomendado SKI10 4 estructuras: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas
- Modelo unificado SKI10 + OAI: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas
- Baseline v1 SKI10: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10
- Paper referenciado (arXiv:1307.2965): https://arxiv.org/abs/1307.2965
- Cita del autor: Quan Wang, Dijia Wu, Le Lu, Meizhu Liu, Kim L. Boyer y Shaohua Kevin Zhou, "Semantic Context Forests for Learning-Based K..." (titulo truncado en la informacion disponible; enlace no disponible)
