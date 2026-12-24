# UGREENDEV/RK182X-VIT-dinov2_vits14

## Resumen
RK182X-VIT-dinov2_vits14 es una conversión a formato RKNN del modelo DINOv2 ViT-S/14 de Meta (facebookresearch/dinov2), publicada por el usuario UGREENDEV para su despliegue en los aceleradores NPU Rockchip RK1820 y RK1828. Se trata de un codificador visual de tipo Vision Transformer que extrae características de imágenes, no de un modelo generativo: su salida es un vector de embedding por imagen o por parche, sin cabezal de clasificación incluido.

El interés de esta publicación reside en que permite ejecutar DINOv2 sobre hardware de bajo consumo (SoC con NPU Rockchip de la familia RK182X) con cuantización de pesos en 4 bits y activaciones en 16 bits (w4a16), a una resolución fija de 224x224 y usando 8 núcleos NPU. El paquete se distribuye con runtime RKNN v1.1.0, ficheros de configuración, sumas SHA-256 y documentación en inglés y chino.

Al estar orientado a inferencia en borde, la ficha debe leerse como la de un artefacto de despliegue derivado, no como la del modelo original: los pesos no son los de Meta sin modificar y no hay información pública sobre métricas de rendimiento tras la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14) basado en DINOv2, convertido a RKNN |
| Parametros totales | no disponible (el modelo original ViT-S/14 ronda los ~21-22 M, pero la model card no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución fija de entrada 224x224) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | Apache 2.0 (licencia del modelo fuente; aplican además las licencias del RKNN Toolkit y Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0); el repositorio incluye config.json, SHA256SUMS y NOTICE |

## Arquitectura y entrenamiento
El modelo fuente es DINOv2 ViT-S/14 de Meta AI, un Vision Transformer con parches de 14x14 píxeles entrenado mediante aprendizaje auto-supervisado (combinación de objectives de tipo DINO e iBOT, con destilación a partir de un modelo mayor). La conversión incluida en este repositorio transforma esos pesos a un grafo RKNN optimizado para los NPU RK1820 y RK1828, con cuantización w4a16 y una única configuración publicada: `dinov2_vits14-224x224-w4a16-8`, que implica resolución de 224x224 y 8 núcleos NPU.

No se documentan en la model card datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO ni fine-tuning posterior), ni detalles de la recalibración empleada durante la cuantización. Tampoco se especifica qué modificaciones concretas se han aplicado a los pesos originales más allá de la conversión a RKNN; el fichero NOTICE indica que se trata de derivados convertidos y no de pesos upstream sin modificar.

## Capacidades
- Extracción de características de imágenes (image feature extraction): genera embeddings por imagen y/o por parche a partir de entradas de 224x224.
- Sirve como backbone para tareas downstream (clasificación, recuperación de imágenes, segmentación, detección) siempre que se añada un cabezal o un pipeline posterior; el repositorio no incluye cabezal de clasificación.
- No incluye generación de texto, razonamiento, código, matemáticas ni capacidades multimodales de lenguaje.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de texto; los idiomas no son aplicables.
- No incluye modo thinking ni etiquetas think; es un modelo puramente visual.
- El artefacto está empaquetado para ejecución en NPU Rockchip RK1820/RK1828 con RKNN Runtime v1.1.0.

## Casos de uso
- Búsqueda y recuperación de imágenes en el borde: usar los embeddings de DINOv2 para indexar imágenes localmente en un dispositivo con NPU RK1820/RK1828 y hacer búsqueda por similitud coseno sin enviar datos a la nube.
- Clasificación de imágenes con cabezal ligero: congelar el backbone RKNN y entrenar un clasificador lineal o MLP sobre los embeddings extraídos para tareas específicas (control de calidad industrial, clasificación de productos).
- Deduplicación y agrupamiento de catálogos visuales: calcular embeddings de un conjunto de imágenes en el dispositivo y aplicar clustering (k-means, DBSCAN) para detectar duplicados o agrupar por similitud.
- Detección de anomalías visuales: comparar el embedding de una imagen nueva con la distribución de referencia almacenada para marcar desviaciones en líneas de inspección.
- Segmentación y detección con cabezales externos: emplear los features por parche como entrada de modelos de segmentación (por ejemplo, cabezales tipo DPT) en pipelines de visión por computador.
- Filtrado previo en cámaras inteligentes: ejecutar la extracción de features en la NPU para decidir si una captura merece procesamiento adicional o envío a un servidor, reduciendo ancho de banda y consumo.
- Prototipado de sistemas de visión en hardware Rockchip: validar pipelines de embeddings en placas RK1820/RK1828 antes de portar a producción, aprovechando la cuantización w4a16 para reducir huella de memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión tras la cuantización w4a16, ni latencia o throughput medidos en RK1820/RK1828, ni comparaciones con el modelo DINOv2 original.

## Requisitos de hardware
- Hardware objetivo: NPU Rockchip RK1820 y RK1828 (familia RK182X), con 8 núcleos NPU según la configuración publicada.
- Runtime requerido: RKNN Runtime v1.1.0 y driver compatible; verificar la versión en el dispositivo con `rknn-smi -v` antes de ejecutar.
- VRAM/VRAM equivalente: no disponible; el despliegue es sobre NPU integrada, no sobre GPU dedicada.
- GPU recomendadas: no aplica; el artefacto RKNN no está pensado para ejecutarse en A100, H100 ni RTX 4090. Para esas GPUs habría que usar los pesos originales de DINOv2 en PyTorch.
- Cabe en GPU consumer: no aplica para este formato; el modelo original ViT-S/14 sí es ligero y cabría en GPUs consumer, pero no es el artefacto distribuido aquí.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1820/RK1828; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión en RKNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Verificación de integridad: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuración antes del despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RK182X-VIT-dinov2_vits14 (este) | ViT-S/14 DINOv2 convertido a RKNN | no disponible | 224x224 fijo | RKNN (w4a16) | Apache 2.0 | Hugging Face, para RK1820/RK1828 |
| facebookresearch/dinov2 (ViT-S/14 original) | ViT-S/14 DINOv2 | ~21-22 M (aprox.) | Resolución variable (entrenado a 224 y adaptables) | PyTorch (safetensors/checkpoint) | Apache 2.0 | GitHub / Meta AI |
| Otros backbones ViT en RKNN (p. ej. conversiones ViT-B/16) | ViT | no disponible | variable según configuración | RKNN | según modelo fuente | repositorios de terceros |
| CLIP ViT-B/32 | ViT multimodal imagen-texto | no disponible | 224x224 | PyTorch / ONNX | según versión | Hugging Face / OpenAI |

La comparación directa con el DINOv2 original es la más relevante: mismo backbone y licencia, pero distinto formato de ejecución (RKNN cuantizado frente a PyTorch en precisión completa), resolución fija en la conversión y objetivo de despliegue en NPU Rockchip. No se dispone de datos de rendimiento del artefacto convertido para comparar numéricamente.

## Limitaciones y advertencias
- Es un derivado convertido: los pesos no son los originales de Meta y están sujetos a la licencia Apache 2.0 del modelo fuente y a las restricciones de uso del NOTICE.
- No incluye cabezal de clasificación; la salida son características y cualquier tarea supervisada requiere un componente posterior.
- La cuantización w4a16 puede degradar la calidad de los embeddings frente al modelo en precisión completa; no se publican métricas que cuantifiquen esa pérdida.
- Resolución fija de 224x224: no se documenta soporte para otras resoluciones ni para entradas de distinta relación de aspecto.
- Compatibilidad restringida a RK1820 y RK1828 con RKNN Runtime v1.1.0 y driver correspondiente; usar versiones distintas puede provocar fallos.
- Deben usarse conjuntamente todos los ficheros del directorio de configuración seleccionado; mezclar ficheros de configuraciones distintas no está soportado.
- Las licencias del RKNN Toolkit y del RKNN Runtime son adicionales y las bibliotecas de runtime no se incluyen en el paquete.
- No hay información sobre sesgos del modelo fuente ni sobre su comportamiento en dominios concretos; DINOv2 hereda los sesgos de sus datos de entrenamiento (no documentados aquí).
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir vecinos engañosos en dominios muy alejados de la distribución de entrenamiento.
- El repositorio figura con 0 descargas y 0 likes y tamaño 0.0 GB en la información de Hugging Face, lo que sugiere que los pesos pueden no estar materializados o que la metadata no refleja el contenido real; conviene verificar los ficheros antes de integrar en producción.

## Enlaces
- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VIT-dinov2_vits14
- Repositorio DINOv2 de Meta: https://github.com/facebookresearch/dinov2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de la configuración incluida: `dinov2_vits14-224x224-w4a16-8/README.md` y `README_CN.md` dentro del repositorio
- Fichero de atribución y modificaciones: `NOTICE` en el repositorio
- Sumas de verificación: `dinov2_vits14-224x224-w4a16-8/SHA256SUMS`
