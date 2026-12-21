# RoadToMaster21/condyle-segmentation

## Resumen

El modelo `RoadToMaster21/condyle-segmentation` es una red de segmentación semántica 3D basada en nnU-Net v2 (configuración `3d_fullres` con encoder residual ResEnc L) entrenada para delimitar el cóndilo mandibular en exploraciones CBCT de la articulación temporomandibular (ATM). Lo publica el grupo de investigación de Trang Thi Huyen Tu y Ilwoo Park, asociado a un artículo en *Scientific Reports* (2026) sobre segmentación mediante aprendizaje profundo entrenada en CBCT unilaterales de ATM y su transferencia a exploraciones bilaterales.

El modelo resuelve una tarea clínica concreta: la segmentación volumétrica automática del cóndilo mandibular, estructura pequeña y de morfología compleja cuya delineación manual en CBCT es lenta y sujeta a variabilidad interobservador. Al tratarse de un pipeline nnU-Net estándar, se integra directamente en flujos de trabajo clínicos y de investigación existentes mediante los comandos oficiales de inferencia de nnU-Net.

Es relevante porque publica los pesos entrenados (checkpoint del fold 0) junto con los ficheros `plans.json` y `dataset.json`, lo que permite reproducir la inferencia sin reentrenar. El repositorio ocupa 0,8 GB y se distribuye bajo licencia MIT, aunque el propio autor restringe su uso a investigación y advierte de que no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 `3d_fullres` con encoder residual (ResEnc L) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`fold_0/checkpoint_final.pth`) con `plans.json` y `dataset.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nnU-Net v2 en su configuración `3d_fullres`, que procesa volúmenes CBCT completos en 3D sin remuestreo a 2D. El encoder es de tipo residual (ResEnc L), una variante que sustituye los bloques convolucionales estándar por bloques residuales para mejorar la propagación de gradientes y la representación de estructuras pequeñas en volúmenes médicos. La configuración concreta de parches, resolución y normalización viene definida en el fichero `plans.json` que acompaña a los pesos.

El entrenamiento se realizó sobre CBCT unilaterales de la articulación temporomandibular, según indica el título del artículo asociado, con evaluación posterior de la transferencia a exploraciones bilaterales. No se dispone en la información proporcionada del número de volúmenes de entrenamiento, la composición del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos específicas más allá del pipeline estándar de nnU-Net. Los pesos publicados corresponden al fold 0 del esquema de validación cruzada de nnU-Net.

## Capacidades

- Segmentación volumétrica 3D del cóndilo mandibular en exploraciones CBCT de la articulación temporomandibular.
- Inferencia sobre volúmenes completos en configuración `3d_fullres`, sin necesidad de reformateo a 2D.
- Integración directa con el ecosistema nnU-Net v2 mediante `nnUNetv2_predict_from_modelfolder`.
- Transferencia a exploraciones bilaterales aunque el entrenamiento se realizó con CBCT unilaterales, según el artículo asociado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión por computador médica.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Planificación de cirugía ortognática: el modelo segmenta el cóndilo mandibular en el CBCT preoperatorio para que el cirujano disponga de un modelo 3D del cóndilo y pueda planificar osteotomías y reposicionamientos con medidas volumétricas objetivas.
- Evaluación morfológica de la ATM: permite extraer métricas de volumen, superficie y forma del cóndilo de forma automática y reproducible, reduciendo la variabilidad interobservador frente a la delineación manual.
- Estudios de investigación en odontología: al ser un pipeline nnU-Net reproducible con pesos publicados, facilita la comparación entre cohortes y la replicación de resultados en estudios sobre patología de la ATM.
- Seguimiento longitudinal de pacientes: la segmentación automática de CBCT seriados permite cuantificar cambios en el cóndilo a lo largo del tiempo (por ejemplo, en trastornos degenerativos) con un coste de tiempo muy inferior al trazado manual.
- Generación de datasets etiquetados: el modelo puede usarse como preetiquetador para acelerar la anotación de nuevos volúmenes CBCT, que después se revisan y corrigen manualmente.
- Integración en software de planificación dental: al ejecutarse mediante los comandos estándar de nnU-Net, puede embeberse en pipelines de procesamiento por lotes que alimenten visores 3D o sistemas de planificación de implantes y ortodoncia.
- Control de calidad de adquisiciones: la máscara predicha permite detectar volúmenes con artefactos o con el cóndilo fuera de campo antes de continuar con el análisis clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (Dice, HD95, etc.) ni comparaciones con otros métodos; dichos resultados, si existen, estarían en el artículo de *Scientific Reports* enlazado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al tratarse de nnU-Net `3d_fullres` con ResEnc L, la inferencia requiere GPU con memoria suficiente para procesar parches 3D; en la práctica suele necesitar entre 8 y 16 GB de VRAM según el tamaño de parche definido en `plans.json`.
- GPU recomendadas: no disponible en la información proporcionada. Por el tipo de modelo, GPU de datacenter como A100 o H100 aceleran notablemente la inferencia, aunque el modelo también puede ejecutarse en GPU de consumo.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque el dato exacto no está confirmado en la model card.
- Opciones de despliegue: nnU-Net v2 (`nnUNetv2_predict_from_modelfolder`) sobre PyTorch; no se publican versiones ONNX, TensorRT ni GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| RoadToMaster21/condyle-segmentation | Segmentación de cóndilo mandibular en CBCT | nnU-Net v2 3d_fullres ResEnc L | MIT | Pesos en Hugging Face |
| nnU-Net v2 (modelos oficiales) | Segmentación médica genérica | nnU-Net v2 | Apache 2.0 (código) | Código en GitHub; pesos por tarea |
| TotalSegmentator | Segmentación de estructuras anatómicas en TC | nnU-Net | Apache 2.0 (código) | Pesos y código públicos |
| Modelos específicos de ATM en literatura | Segmentación de cóndilo en CBCT | Diversas (U-Net, nnU-Net) | Variable | Habitualmente sin pesos públicos |

No se dispone en la información proporcionada de comparativas cuantitativas publicadas entre este modelo y alternativas concretas para segmentación de cóndilo mandibular.

## Limitaciones y advertencias

- Uso restringido: el autor indica explícitamente "for research use only. Not a medical device"; no debe emplearse como dispositivo médico ni para decisiones clínicas sin validación regulatoria.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con CBCT unilaterales de una única cohorte, el rendimiento puede degradarse en equipos, protocolos de adquisición o poblaciones diferentes.
- Riesgo de error en la segmentación: como todo modelo de segmentación médica, puede producir máscaras incompletas o con falsos positivos en presencia de artefactos metálicos, movimiento del paciente o anatomía atípica.
- Limitaciones de contexto: el modelo está especializado exclusivamente en el cóndilo mandibular; no segmenta otras estructuras de la ATM ni del macizo craneofacial.
- Restricciones de licencia: la licencia MIT permite uso comercial a nivel de código y pesos, pero la advertencia del autor de "solo investigación" debe respetarse en contextos clínicos; conviene revisar el artículo y contactar con los autores antes de cualquier uso clínico.
- Datos de entrenamiento no públicos: los CBCT no pueden compartirse por privacidad de pacientes, lo que limita la reproducibilidad completa del entrenamiento.
- Solo se publica el fold 0: no hay ensemble de los cinco folds habituales de nnU-Net, lo que puede reducir ligeramente el rendimiento frente a una predicción combinada.
- Idiomas: no aplica, pero la documentación y el soporte están orientados a usuarios familiarizados con nnU-Net.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoadToMaster21/condyle-segmentation
- Artículo en Scientific Reports: https://www.nature.com/articles/s41598-026-84148-0
- Repositorio de código en GitHub: https://github.com/RoadToMaster21/condyle-segmentation
- Documentación oficial de nnU-Net: https://github.com/MIC-DKFZ/nnUNet/tree/master/documentation
- Contacto para solicitudes de datos: trangtu@ump.edu.vn
