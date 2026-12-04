# OzzyGT/auraface_custom_blocks

## Resumen

AuraFace custom blocks es un conjunto de bloques modulares para la libreria diffusers que implementa un pipeline completo de identidad facial: deteccion de rostros, extraccion de embeddings de 512 dimensiones por rostro y comparacion de similitud entre caras. Lo desarrolla el usuario OzzyGT y se apoya en dos componentes externos: YuNet, el detector de rostros de OpenCV, y AuraFace v1, el modelo de reconocimiento facial de fal. Los bloques incluyen el codigo del modelo y cargan los pesos desde el repositorio OzzyGT/auraface_diffusers.

El proposito del proyecto es resolver tareas de agrupacion de fotos por persona, busqueda y matching facial, y verificacion de que una edicion de imagen ha preservado la identidad de un sujeto. Para ello expone tres modos de uso sobre la misma tuberia: generacion de embeddings para todas las caras de un lote de imagenes, comprobacion de identidad contra imagenes de referencia con veredictos categorizados y deteccion pura de rostros con cajas, landmarks y estimacion de pose.

Es relevante porque empaqueta en una unica interfaz Python (ModularPipelineBlocks) un flujo que normalmente requiere orquestar dos modelos por separado, y porque toda la cadena es de licencia permisiva: los bloques son Apache-2.0, AuraFace v1 es Apache-2.0 y YuNet es MIT, lo que facilita su uso comercial. No es un modelo generativo ni un LLM: es un pipeline de vision para extraccion de caracteristicas faciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular diffusers: detector YuNet + extractor de embeddings AuraFace v1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float32 y float16 (soportados via load_components) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 (bloques); AuraFace v1 Apache-2.0; YuNet MIT |
| Formato de pesos | pesos cargados desde OzzyGT/auraface_diffusers (formato no especificado en la model card) |

## Arquitectura y entrenamiento

El pipeline combina dos etapas. La primera es YuNet, un detector de rostros ligero de OpenCV Zoo que localiza cada cara y devuelve una caja delimitadora en pixeles, cinco landmarks (ojos, nariz y comisuras de la boca), una puntuacion de confianza y una estimacion aproximada de yaw y pitch en grados. La segunda es AuraFace v1, un modelo de reconocimiento facial de fal que proyecta cada rostro recortado en un embedding de 512 dimensiones float32; el producto escalar entre dos embeddings actua como medida de similitud, con un umbral orientativo de 0,3 o superior para considerar que dos caras son la misma persona.

Los bloques estan construidos sobre el sistema ModularPipelineBlocks de diffusers, que permite cargar el codigo con trust_remote_code y componer la tuberia con init_pipeline. El procesamiento por lotes se controla con el parametro batch_size (32 por defecto, aproximadamente 15 MiB de VRAM por rostro), y las imagenes se leen bajo demanda, de modo que se puede pasar un numero arbitrario de ellas en una sola llamada. La model card no detalla el volumen ni la composicion de los datos de entrenamiento de AuraFace v1 ni si hubo fases de ajuste fino especificas para estos bloques.

## Capacidades

- Deteccion de rostros multiple por imagen, con cajas en pixeles, landmarks faciales, puntuacion de confianza y pose estimada (yaw y pitch).
- Extraccion de embeddings faciales de 512 dimensiones, uno por cara detectada, en el mismo orden que las detecciones.
- Comparacion de identidad mediante similitud de embeddings, con umbral orientativo de 0,3 para decidir si dos caras son la misma persona.
- Verificacion de identidad tras ediciones de imagen: compara cada cara de una imagen editada contra una o varias referencias y emite un veredicto categorizado (kept, check, drifted, different).
- Seleccion de una cara concreta dentro de un grupo, mediante indice o caja delimitadora, para dirigir la comparacion.
- Tolerancia a cambios de pose: el veredicto tiene en cuenta el giro de cabeza entre referencia e imagen (pose_change en grados, con categorias como moderate).
- Procesamiento por lotes de un numero ilimitado de imagenes con lectura bajo demanda.
- Soporte de entradas como rutas de fichero o imagenes PIL.
- No incluye generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Organizacion automatica de fototecas por persona: se pasan lotes de fotos al pipeline, se obtienen los embeddings de cada cara y se agrupan por similitud (producto escalar por encima de 0,3) para etiquetar albumes o construir indices de busqueda por rostro.
- Verificacion de identidad en pipelines de edicion de imagen: tras aplicar un modelo de edicion o un cambio de estilo, se compara la imagen resultante contra la original con output="report" y se comprueba que el veredicto sea kept antes de publicar el resultado.
- Moderacion y control de calidad en generacion de retratos: en un flujo de sintesis de imagenes de personas, se valida que la cara generada mantiene la identidad de la referencia y se descartan las salidas con veredicto drifted o different.
- Busqueda facial en archivos multimedia: se indexan los embeddings de un catalogo de imagenes y se consulta con la cara de una foto nueva para localizar coincidencias, aprovechando que el pipeline procesa cualquier numero de imagenes en una sola llamada.
- Analisis de pose y encuadre en datasets de vision: la salida de deteccion incluye yaw, pitch y landmarks, util para filtrar imagenes con giros excesivos o encuadres deficientes antes de entrenar otros modelos.
- Automatizacion de catalogacion en estudios fotograficos: agrupar las fotos de una sesion por sujeto y generar recuentos de caras por imagen, con lectura bajo demanda que evita cargar todo el lote en memoria.
- Verificacion de que un montaje o collage conserva a la persona correcta en cada celda, usando la seleccion por caja delimitadora para dirigir la comparacion a una cara concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 MiB por rostro procesado, segun la model card, con batch_size de 32 por defecto; la memoria total depende del tamano de las imagenes y del lote de caras en vuelo.
- El pipeline se ejecuta con pipe.to("cuda"); la model card no indica requisitos minimos de GPU.
- float16 es mas rapido en GPU con embeddings practicamente identicos; float32 es la opcion por defecto y la indicada para CPU.
- No se especifican GPU recomendadas ni modelos concretos (A100, H100, RTX 4090); al tratarse de un detector ligero y un extractor de caracteristicas, es previsible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la via documentada es diffusers con ModularPipelineBlocks y trust_remote_code; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| AuraFace custom blocks (OzzyGT) | Deteccion YuNet + embeddings AuraFace v1 | 512 dimensiones | Apache-2.0 (bloques y AuraFace), MIT (YuNet) | Hugging Face, via diffusers |
| InsightFace (buffalo_l) | Deteccion + reconocimiento facial | 512 dimensiones | MIT para el codigo; pesos con restricciones de uso no comercial | ONNX, ecosistema amplio |
| FaceNet | Reconocimiento facial | 128 o 512 dimensiones | Codigo MIT; pesos con licencias variables | Implementaciones multiples |

La comparativa se limita a estos modelos por categoria; no hay datos de benchmarks que permitan contrastar precision entre ellos. AuraFace custom blocks destaca por su licencia plenamente permisiva y su integracion nativa en diffusers, frente a las restricciones de uso comercial habituales en los pesos de InsightFace.

## Limitaciones y advertencias

- El umbral de similitud de 0,3 es orientativo; en produccion conviene calibrarlo con datos propios, ya que la tasa de falsos positivos y falsos negativos depende del dominio y de la calidad de las imagenes.
- Los veredictos de identidad (kept, check, drifted, different) incorporan heuristicas de pose; no se documentan las tasas de error ni la calibracion de estas categorias.
- La deteccion depende de YuNet: caras muy pequenas, ocluidas, de perfil extremo o con iluminacion deficiente pueden no detectarse y, por tanto, no evaluarse.
- Riesgo de sesgo: la model card no documenta la composicion demografica de los datos de entrenamiento de AuraFace v1, por lo que no puede descartarse un rendimiento desigual entre grupos.
- El uso de reconocimiento facial implica obligaciones legales en materia de proteccion de datos (RGPD en la UE), incluida la necesidad de base juridica y evaluacion de impacto; la licencia permisiva no exime de estas obligaciones.
- Requiere trust_remote_code=True al cargar los bloques, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegarlo.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado benchmarks; la validacion en produccion corre por cuenta del integrador.
- No procesa texto ni ofrece capacidades generativas; no es adecuado para tareas fuera del ambito de vision facial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/auraface_custom_blocks
- Pesos del pipeline: https://huggingface.co/OzzyGT/auraface_diffusers
- Modelo base AuraFace v1: https://huggingface.co/fal/AuraFace-v1
- Detector YuNet (OpenCV Zoo): https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- Licencia de los bloques: https://huggingface.co/OzzyGT/auraface_custom_blocks/blob/main/LICENSE
- Licencia de YuNet: https://huggingface.co/OzzyGT/auraface_custom_blocks/blob/main/LICENSE-YuNet
