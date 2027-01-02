# zymogen/auraface-onnx

## Resumen

`zymogen/auraface-onnx` es una exportación a ONNX del grafo de reconocimiento facial de AuraFace v1, un modelo de extracción de características desarrollado originalmente por fal. La arquitectura sigue el esquema ArcFace con un backbone ResNet100, entrenado sobre datos de acceso comercial y público, y se distribuye como un único fichero ONNX de aproximadamente 260 MB pensado para inferencia en lote.

El modelo resuelve la tarea de generar embeddings de identidad facial: dada una cara recortada y alineada, produce un vector de características que permite verificar si dos rostros pertenecen a la misma persona o realizar búsqueda 1:N en una base de datos de identidades. Es relevante porque separa explícitamente la parte con licencia permisiva (el reconocedor, Apache 2.0) de los modelos de detección y puntos clave de InsightFace, cuyos pesos son solo para uso no comercial y no se incluyen en este repositorio.

La ficha cubre únicamente el reconocedor exportado; no incluye detector de caras ni estimador de landmarks, por lo que cualquier pipeline que lo use debe aportar esas etapas por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet100 con cabeza ArcFace (estilo ArcFace) |
| Parametros totales | no disponible (el fichero ONNX ocupa 260.694.211 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye el grafo ONNX sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`auraface.onnx`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor facial de tipo ArcFace con backbone ResNet100, una arquitectura convolucional profunda cuyo objetivo de entrenamiento es maximizar la separación angular entre embeddings de identidades distintas. La exportación a ONNX se realizó desde `fal/AuraFace-v1` en el commit `af6d057c9b0ec4071d4c49c80e3539258798b609` mediante el script `export_faces.py`, que documenta las entradas y salidas de los grafos y verifica cada grafo contra su fuente antes de escribirlo.

Según la model card, AuraFace fue entrenado con datos de acceso comercial y público. No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni si se aplicó alguna fase de ajuste posterior. Tampoco se describe ninguna innovación técnica adicional más allá del propio esquema ArcFace con ResNet100.

Conviene subrayar que en este repositorio solo está el grafo de reconocimiento (`glintr100.onnx`). Los modelos de detección y de puntos clave de InsightFace que acompañaban al modelo original no se copian porque sus pesos son de uso no comercial.

## Capacidades

- Extracción de embeddings faciales (feature extraction) para verificación 1:1 y búsqueda 1:N.
- Inferencia en lote, según indica el título de la model card ("ONNX, batched").
- Reconocimiento de identidad facial sobre recortes de cara ya alineados.
- Compatible con el formato ONNX, ejecutable en runtimes como ONNX Runtime.
- No incluye generación de texto, razonamiento, código ni matemáticas.
- No incluye detección de caras ni estimación de landmarks.
- No incluye capacidades multilingüísticas ni de texto.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Control de acceso por rostro: el modelo genera un embedding del rostro capturado que se compara con el embeddings de referencia almacenado para decidir si se concede el acceso; su salida vectorial es adecuada para esta tarea de verificación 1:1.
- Búsqueda de identidades 1:N en una base de galería: los embeddings producidos permiten recuperar la identidad más cercana mediante similitud coseno sobre un índice vectorial, siempre que el pipeline aporte detección y alineación previas.
- Detección de duplicados de cuenta: en una plataforma con millones de registros, los embeddings permiten agrupar cuentas asociadas a la misma persona y reducir el fraude por multisuscripción.
- Procesamiento por lotes en servidor: el ONNX exportado está pensado para infencia en lote, lo que encaja con trabajos de galería masiva como la recatalogación de archivos de una fototeca o la deduplicación de un archivo de imágenes.
- Integración en aplicaciones con ONNX Runtime: al ser un único fichero ONNX y con licencia Apache 2.0, puede embeberse en servicios web, aplicaciones de escritorio o procesos edge sin depender del stack Python de PyTorch.
- Auditoría de permisos de personal: comparar los embeddings de individuos autorizados frente a las capturas de acceso para generar trazabilidad, usando el vector como prueba biométrica no reversible en la base de datos.
- Filtrado de imágenes en pipelines de datos: extraer embeddings faciales para etiquetar o excluir rostros en un conjunto de fotografías, evitando usar el detector con licencia no comercial de InsightFace cuando el producto final sea comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un fichero ONNX de 260.694.211 bytes, el peso en memoria ronda los 0,25 GB; con overhead de activaciones, la inferencia en FP32 puede situarse en torno a 1-2 GB según el tamaño del lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para la inferencia; en servidor, tarjetas tipo T4, L4, A10G, A100 o H100 aportan margen para lotes grandes.
- Consumer GPU: cabe en tarjetas de consumo como RTX 3060, RTX 4060 o superiores, y es viable incluso en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), y en general cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `zymogen/auraface-onnx` | ResNet100 ArcFace (ONNX) | no aplica | Apache 2.0 | Hugging Face | Solo grafo de reconocimiento |
| InsightFace `glintr100` | ResNet100 ArcFace (ONNX) | no aplica | Pesos no comerciales según la model card | Hugging Face / paquete InsightFace | Sujeto a restricción de uso no comercial |
| Otros reconocedores faciales de código abierto | no disponible | no disponible | variable | variable | no se dispone de datos en la información proporcionada |

La principal ventaja de esta exportación frente a otras distribuciones de AuraFace es que aísla el componente de reconocimiento con licencia Apache 2.0 y deja fuera los modelos con pesos no comerciales.

## Limitaciones y advertencias

- Solo contiene el grafo de reconocimiento: el usuario debe aportar su propio detector de caras y estimador de landmarks; sin alineación previa, la calidad del embeddings se degrada.
- Sesgos no documentados: no se detalla la composición demográfica del conjunto de entrenamiento ni evaluaciones de sesgo o rendimiento por etnia, género o edad.
- Riesgo de falsos positivos y falsos negativos en verificación biométrica; el modelo no es un sistema de seguridad completo por sí solo.
- Riesgo de uso indebido: es un modelo biométrico y su uso está sujeto a normativa de protección de datos y de IA (por ejemplo, RGPD en España y el Reglamento de IA de la UE).
- Licencia Apache 2.0 del reconocedor, pero la model card recuerda que los modelos de InsightFace originales tienen pesos no comerciales; no asumir permiso comercial sobre todo el pipeline original.
- No se documentan capacidades multilingües ni de procesamiento de texto por ser un modelo de visión.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, sin evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/zymogen/auraface-onnx
- Upstream AuraFace v1: https://huggingface.co/fal/AuraFace-v1
- Perfil del autor en Hugging Face: https://huggingface.co/zymogen
- Commit de origen citado en la model card: `af6d057c9b0ec4071d4c49c80e3539258798b609` (en `fal/AuraFace-v1`)
