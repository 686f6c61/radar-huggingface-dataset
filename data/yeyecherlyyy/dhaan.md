# yeyecherlyyy/dhaan

## Resumen

El repositorio `yeyecherlyyy/dhaan` ocupa aproximadamente 2,5 GB en Hugging Face, pero no contiene una model card propia ni documentación que describa un modelo generativo. El README asociado reproduce la descripción del dataset CVRP ("A Rice Image Dataset with High-Quality Annotations for Image Segmentation and Plant Phenomics Research"), un conjunto de imágenes de arroz etiquetadas para segmentación.

Según ese texto, CVRP reúne 2.303 imágenes de campo con sus máscaras anotadas y 123 imágenes de interior de panículas individuales, con anotaciones en formato LabelMe y scripts de entrenamiento y evaluación basados en MM Segmentation (OpenMMLab), incluyendo configuraciones para DeepLabV3+, K-Net, Mask2Former y SegFormer. Se recomienda Mask2Former como opción principal.

No hay información pública sobre arquitectura, parámetros, contexto, cuantizaciones ni licencia en los datos disponibles. Cualquier evaluación del repositorio debe partir de esa ausencia de documentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el README referencia modelos de segmentación del framework MM Segmentation: DeepLabV3+, K-Net, Mask2Former, SegFormer) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el README menciona checkpoints `.pth` de PyTorch para MM Segmentation) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo ni sobre su proceso de entrenamiento. La model card no describe capas, número de tokens de entrenamiento, composición del dataset de entrenamiento, ni si se emplearon técnicas de alineación como RLHF o DPO.

El README sí documenta un flujo de trabajo para el dataset CVRP que combina anotación manual con predicción asistida por modelos (DeepLabV3+, K-Net, Mask2Former y SegFormer entrenados con MM Segmentation sobre el dataset de arroz). Ese flujo incluye scripts de conversión de anotaciones LabelMe a máscaras, división de conjuntos de entrenamiento y validación, configuración de pipelines de datos y comandos de entrenamiento y evaluación. Torch, CUDA y versiones de librerías sugeridas en el README: Python 3.7, CUDA 11.3, PyTorch 1.10.0, mmengine, mmcv 2.0.0, mmsegmentation v1.1.2 y mmdet >= 3.0.0rc4.

## Capacidades

- Segmentación semántica de imágenes de arroz (clases `background` y `panicle`) mediante modelos de MM Segmentation, según la documentación del README.
- Generación de máscaras de anotación asistida a partir de imágenes cargadas en una interfaz Gradio.
- Conversión entre formatos de anotación (LabelMe JSON y máscaras PNG) mediante scripts auxiliares (`labelme2mask.py`, `mask2json.py`, `json2png.py`, `transform.py`).
- Soporte para entrenamiento y evaluación reproducibles en MM Segmentation.
- No hay información que indique capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes o capacidades multilingües.

## Casos de uso

- Anotación asistida de imágenes de arroz: usar la UI Gradio y uno de los modelos de segmentación (por ejemplo, Mask2Former) para predecir máscaras de panícula y revisarlas manualmente antes de incorporarlas al dataset.
- Fenotipado de plantas en investigación agraria: entrenar modelos de segmentación con los 2.303 pares imagen-máscara de campo para medir automáticamente estructuras de la panícula.
- Segmentación de panículas en imágenes de interior: emplear las 123 imágenes con anotación detallada para ajustar o validar modelos sobre fondos controlados.
- Reentrenamiento y comparativa de arquitecturas: seguir el flujo de MM Segmentation con configuraciones para DeepLabV3+, K-Net, Mask2Former y SegFormer y comparar su rendimiento en el mismo conjunto de validación.
- Creación de datasets propios por analogía: reutilizar los scripts de conversión LabelMe a máscaras y de partición train/val para otros cultivos o tareas de segmentación.
- Integración en pipelines de bioinformática: descargar pesos `.pth` y configuraciones del repositorio `CVRPDataset/Model` y automatizar la inferencia sobre lotes de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: MM Segmentation (PyTorch), interfaz Gradio local. No hay información sobre vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentación.
- Latencia y throughput: no disponibles.
- Nota práctica: el repositorio ocupa 2,5 GB, lo que es compatible con checkpoints de modelos de segmentación, pero no hay desglose de tamaños por fichero en la información disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en los datos proporcionados modelos de la misma categoría y tamaño para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no incluye model card propia ni descripción del modelo; el README corresponde al dataset CVRP y no al modelo indicado por el ID `yeyecherlyyy/dhaan`. No es posible atribuir capacidades ni rendimiento al modelo a partir de esa documentación.
- Licencia no disponible: no se puede asumir uso comercial sin verificar la licencia real en el repositorio o contactar con el autor.
- Idiomas soportados no disponibles.
- Ausencia de benchmarks: no hay evidencia publicada de calidad de predicción.
- El README describe scripts y descargas de terceros (repositorio `CVRPDataset/Model`, servidores de Nanjing Agricultural University y URLs HTTP); conviene verificar su procedencia y disponibilidad antes de usarlos en producción.
- Riesgo de confusión entre el dataset CVRP y el supuesto modelo `dhaan`: no hay indicios de que el contenido del README documente el artefacto real del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/yeyecherlyyy/dhaan
- Model card del README original (según referencia): https://huggingface.co/datasets/CVRPDataset/CVRP
- Repositorio del modelo de referencia en el README: https://huggingface.co/CVRPDataset/Model
- Configuraciones de modelos: https://huggingface.co/CVRPDataset/Model/tree/main/model_configs
- Checkpoints: https://huggingface.co/CVRPDataset/Model/tree/main/checkpoint
- MM Segmentation: https://github.com/open-mmlab/mmsegmentation
- Servicio de bioinformática de la Nanjing Agricultural University: http://bic.njau.edu.cn/CVRP.html
- Conjunto de entrenamiento y validación (según el README): http://61.155.111.202:18080/cvrp
