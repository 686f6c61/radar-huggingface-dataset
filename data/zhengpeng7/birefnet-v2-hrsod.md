# ZhengPeng7/BiRefNet-V2-HRSOD

## Resumen

BiRefNet-V2-HRSOD es un modelo de segmentacion de imagenes desarrollado por ZhengPeng7, especializado en deteccion de objetos salientes en alta resolucion (HRSOD, por sus siglas en ingles). Se trata de un checkpoint de la familia BiRefNet-V2, presentada en el articulo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272), y esta disenado para tareas de eliminacion de fondo, generacion de mascaras y segmentacion dicotomica de imagenes.

El modelo emplea un backbone DINOv3-L (ViT-Large con patch de 16 pixeles) combinado con la arquitectura de referencia bilateral de BiRefNet-V2, lo que le permite procesar imagenes de alta resolucion (hasta 4K) manteniendo detalles finos en los bordes de los objetos segmentados. Con aproximadamente 312 millones de parametros, se posiciona como una solucion especializada para pipelines de vision por computador que requieren mascaras de alta precision.

Su relevancia actual radica en su licencia MIT, su compatibilidad con el ecosistema transformers y ONNX, y su soporte nativo en ComfyUI desde la version v0.48.0, lo que facilita su integracion en flujos de trabajo de edicion de imagen y produccion de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-L (ViT-Large, patch 16) |
| Parametros totales | 312.370.807 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (soporte ONNX y safetensors) |
| Idiomas soportados | No disponible (modelo de vision, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2-HRSOD se basa en la arquitectura BiRefNet-V2, que emplea un mecanismo de referencia bilateral para la segmentacion dicotomica de imagenes. El backbone es un DINOv3-L (ViT-Large con patch de 16 pixeles, preentrenado por Facebook Research), que proporciona representaciones visuales de alta calidad. La arquitectura combina caracteristicas multi-escala para preservar detalles finos en imagenes de alta resolucion, lo que es critico para la tarea de HRSOD.

El modelo fue entrenado sobre los conjuntos de datos DUTS-TR, HRSOD-TR y UHRSD-TR, que contienen imagenes de alta resolucion con anotaciones de objetos salientes. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo de segmentacion). El checkpoint corresponde a la fila `sota_hrsod_canonical_dhu_1--epoch_16` de los registros de evaluacion publicados por el autor.

## Capacidades

- Segmentacion de imagenes de alta resolucion (hasta 4K) para deteccion de objetos salientes.
- Eliminacion de fondo (background removal) con mascaras de alta precision.
- Generacion de mascaras (mask generation) para objetos individuales o multiples.
- Segmentacion dicotomica de imagenes (DIS), orientada a separar primer plano y fondo.
- Deteccion de objetos camuflados (COD) y objetos salientes (SOD).
- Compatibilidad con transformers.js para inferencia en navegador.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- Integracion nativa en ComfyUI (desde v0.48.0) para flujos de edicion de imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Eliminacion de fondo en produccion de contenido: el modelo genera mascaras de alta precision para separar sujetos de fondos complejos en imagenes de hasta 4K, adecuado para estudios de diseno, marketing y edicion fotografica.
- Segmentacion de productos en comercio electronico: permite extraer automaticamente productos de imagenes de catalogo para generar fichas de producto con fondo transparente, aprovechando su capacidad de manejar objetos multiples y fondos complejos.
- Edicion de imagen asistida en ComfyUI: al estar integrado nativamente en ComfyUI, se puede usar como nodo de segmentacion en pipelines de generacion y edicion de imagen, facilitando flujos de trabajo de inpainting y composicion.
- Procesamiento de imagenes satelitales o aereas de alta resolucion: su entrenamiento en UHRSD (imagenes 4K) lo hace adecuado para detectar objetos salientes en imagenes de dron o satelite, aunque requiere validacion especifica en ese dominio.
- Segmentacion en aplicaciones web o moviles: la exportacion a ONNX y el soporte de transformers.js permiten ejecutar el modelo en navegador o en dispositivos con recursos limitados, sin necesidad de servidor GPU.
- Automatizacion de pipelines de vision por computador: puede integrarse como etapa de preprocesamiento en sistemas de analisis de imagen, generando mascaras que alimenten etapas posteriores de clasificacion, deteccion o medicion.
- Investigacion en segmentacion de objetos camuflados: el modelo esta entrenado para COD, lo que lo hace util en estudios de deteccion de objetos ocultos en entornos naturales o medicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (mayor es mejor excepto MAE):

| Conjunto de prueba | S-measure | max F | mean E | MAE |
|---|---|---|---|---|
| DAVIS-S | 0.979 | 0.984 | 0.993 | 0.00396 |
| TE-HRSOD | 0.968 | 0.969 | 0.980 | 0.010 |
| TE-UHRSD | 0.960 | 0.967 | 0.973 | 0.015 |
| TE-DUTS | 0.950 | 0.949 | 0.969 | 0.016 |
| DUT-OMRON | 0.895 | 0.864 | 0.916 | 0.035 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 312 millones de parametros, una estimacion razonable en precision FP16 seria de aproximadamente 1-2 GB de VRAM para los pesos, mas memoria adicional para activaciones en funcion de la resolucion de entrada (las imagenes 4K requieren mas memoria).
- GPU recomendadas: no disponible. Por tamano, deberia ejecutarse en GPUs consumer como RTX 3060/4060 en adelante, y en GPUs de datacenter como A100 o H100 para procesamiento por lotes.
- Cabe en GPU consumer: previsiblemente si, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), ComfyUI (integracion nativa).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia de categoria, BiRefNet-V2-HRSOD compite con otros modelos de segmentacion de objetos salientes y eliminacion de fondo como los de la familia BiRefNet original, U2-Net, IS-Net y SAM (Segment Anything Model), pero no se han incluido metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa (modelo de segmentacion, no generativo de texto), pero puede producir mascaras incorrectas en imagenes fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo de vision). La resolucion maxima soportada no se especifica, aunque el entrenamiento incluye imagenes 4K.
- Restricciones de licencia: el modelo tiene licencia MIT, lo que permite uso comercial. Sin embargo, algunos conjuntos de datos de evaluacion (DAVIS-S, TE-DUTS, DUT-OMRON) tienen licencias no especificadas o con derechos reservados, lo que puede afectar a la redistribucion de resultados o datos derivados.
- Caveats para produccion: el modelo es un checkpoint especializado en HRSOD; para otras tareas de segmentacion (segmentacion semantica, instancias multiples) puede requerir fine-tuning. No se dispone de informacion sobre latencia en produccion ni sobre el rendimiento en dominios fuera de los conjuntos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Articulo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentacion ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- DINOv3: https://github.com/facebookresearch/dinov3
- DUTS: https://saliencydetection.net/duts/
- HRSOD: https://github.com/yi94code/HRSOD
- UHRSD/PGNet: https://github.com/iCVTEAM/PGNet
- DUT-OMRON: https://saliencydetection.net/dut-omron/
- Articulo HRSOD (ICCV 2019): https://arxiv.org/abs/1908.07274
- Articulo UHRSD (CVPR 2022): https://arxiv.org/abs/2204.05041
- Articulo DUTS (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Wang_Learning_to_Detect_CVPR_2017_paper.html
- Articulo DUT-OMRON (CVPR 2013): https://openaccess.thecvf.com/content_cvpr_2013/html/Yang_Saliency_Detection_via_2013_CVPR_paper.html
