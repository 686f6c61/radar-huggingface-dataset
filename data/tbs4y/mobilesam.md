# Tbs4y/MobileSAM

## Resumen

MobileSAM (ONNX) es una redistribucion sin modificaciones de dos ficheros ONNX derivados de MobileSAM, un modelo de segmentacion de imagenes propuesto por Zhang et al. (2023) como version ligera de Segment Anything (SAM) de Meta AI. El modelo resuelve el problema de la segmentacion de imagenes guiada por prompts (puntos, cajas o mascaras) en entornos con recursos computacionales limitados, reduciendo drasticamente el coste del codificador de imagen respecto al SAM original.

Esta ficha corresponde al repositorio `Tbs4y/MobileSAM`, que no introduce cambios tecnicos: empaqueta dos ficheros ONNX exportados por HRusby (`MobileSAM Encoder INT8.onnx` y `MobileSAM Decoder.onnx`) en el formato empleado por transformers.js para el pipeline SAM. El codificador de imagen se distribuye cuantizado a int8, mientras que el decodificador de prompts y mascaras se mantiene en el fichero complementario.

Es relevante porque permite ejecutar segmentacion tipo SAM en navegador o en dispositivos de borde mediante ONNX Runtime, sin necesidad de GPU de datacenter, manteniendo la interfaz de prompts del SAM original. El repositorio no incluye pesos en safetensors ni GGUF, solo los dos ONNX citados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer ligero (MobileSAM: TinyViT como codificador de imagen + prompt encoder y mask decoder tipo SAM) |
| Parametros totales | No disponible (MobileSAM original: aproximadamente 9,66 M en el codificador de imagen; total exacto no indicado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | Codificador de imagen en int8; decodificador sin cuantizar segun los nombres de fichero |
| Idiomas soportados | No disponible (modelo de segmentacion de imagenes, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`MobileSAM Encoder INT8.onnx`, `MobileSAM Decoder.onnx`) |

## Arquitectura y entrenamiento

MobileSAM sustituye el codificador ViT-H pesado de SAM por un TinyViT destilado, manteniendo el esquema de prompt encoder y mask decoder de SAM. El resultado es un modelo de segmentacion guiada por prompts (puntos, cajas, mascaras) con un codificador de imagen mucho mas ligero, pensado para aplicaciones moviles. En este repositorio, el codificador se exporta a ONNX con pesos int8 y el decodificador se entrega como un segundo ONNX, siguiendo el layout de transformers.js para SAM.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens o imagenes, ni sobre si hubo destilacion concreta desde SAM en esta redistribucion. El modelo card indica que los ficheros son copias sin modificar de `HRusby/mobilesam-onnx` (commit `c67a738797c29b09d4eb593e46578719e67a926f`) y que la conversion a ONNX fue realizada por HRusby, no por el autor de este repositorio. Se incluyen hashes SHA-256 de ambos ficheros para verificacion de integridad.

## Capacidades

- Segmentacion de imagenes guiada por prompts: puntos, cajas y mascaras, con la interfaz propia de SAM.
- Generacion de mascaras de segmentacion para objetos individuales o multiples.
- Ejecucion via ONNX Runtime, compatible con el pipeline `image-segmentation` de Hugging Face y con el layout de transformers.js para SAM.
- Inferencia en entornos ligeros (navegador, CPU, dispositivos de borde) gracias al codificador int8.
- No soporta generacion de texto, razonamiento linguistico, codigo ni matematicas: es un modelo puramente visual.
- No dispone de tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Segmentacion interactiva en navegador: integrar los dos ONNX en una aplicacion web con transformers.js u ONNX Runtime Web para que el usuario seleccione objetos con clics y obtener mascaras al instante sin backend GPU.
- Edicion de imagen en dispositivos moviles: usar el codificador int8 para segmentar objetos en apps de recorte o retoque, aprovechando el bajo coste del TinyViT frente al ViT-H de SAM.
- Etiquetado asistido de datasets: generar mascaras iniciales a partir de cajas o puntos para acelerar la anotacion manual en pipelines de vision por computador.
- Preprocesado en pipelines de vision: aislar regiones de interes antes de tareas posteriores como clasificacion, deteccion u OCR, reduciendo el area a procesar.
- Automatizacion de fondos en catalogos de producto: segmentar el objeto principal a partir de un punto o caja y aplicar recorte o reemplazo de fondo en lote.
- Prototipado rapido de aplicaciones de analisis de imagen: validar ideas de segmentacion en CPU o en el navegador antes de invertir en infraestructura GPU.
- Verificacion de integridad en despliegues: usar los hashes SHA-256 publicados para comprobar que los ficheros ONNX no han sido alterados antes de servirlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta en la informacion proporcionada; al tratarse de un modelo MobileSAM con codificador int8, el consumo es bajo y cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: no se indican GPU concretas en la informacion disponible; el modelo esta pensado para ejecucion en CPU, navegador y dispositivos de borde.
- Compatibilidad con GPU de consumo: si, por el diseno ligero de MobileSAM y la cuantizacion int8 del codificador; no se especifican modelos concretos (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), ONNX Runtime Web, transformers.js (layout SAM), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileSAM (ONNX, este repo) | No disponible (MobileSAM original ~9,66 M en el codificador) | Imagen + prompts (puntos, cajas, mascaras) | No disponible en la informacion | Apache 2.0 | ONNX en Hugging Face |
| Segment Anything (SAM, Meta AI) | No disponible en la informacion | Imagen + prompts | No disponible en la informacion | No disponible en la informacion | Repositorio oficial de Meta AI |
| MobileSAM original (ChaoningZhang) | No disponible en la informacion | Imagen + prompts | No disponible en la informacion | No disponible en la informacion | GitHub y pesos originales |

No se dispone de datos suficientes en la informacion proporcionada para comparar metricas de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Este repositorio no es el trabajo original: redistribuye sin modificaciones ficheros exportados por HRusby; los posibles errores de conversion a ONNX son atribuibles a esa exportacion.
- El codificador esta cuantizado a int8, lo que puede introducir perdida de precision en las mascaras frente a los pesos originales en punto flotante.
- Riesgo de mascaras imprecisas en objetos pequenos, con bordes complejos o en escenas con oclusiones, comportamiento inherente a la segmentacion guiada por prompts.
- No es un modelo de texto: no debe usarse para tareas linguisticas, de razonamiento ni de generacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y los hashes de integridad al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB reportado, lo que sugiere que los ficheros pueden no estar subidos o que el tamano no se refleja correctamente; conviene verificar la disponibilidad real de los ONNX antes de usarlo en produccion.
- No se especifican idiomas ni requisitos de prompt textual; la interfaz es exclusivamente visual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tbs4y/MobileSAM
- Repositorio de origen de los ONNX: https://huggingface.co/HRusby/mobilesam-onnx
- Codigo y pesos originales de MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Segment Anything (Meta AI): https://github.com/facebookresearch/segment-anything
- Paper de MobileSAM: Zhang et al., 2023, "MobileSAM: Faster Segment Anything: Towards Lightweight SAM for Mobile Applications" (referenciado en el model card; no se proporciona URL directa en la informacion disponible)
