# ZhengPeng7/BiRefNet-V2-COD

## Resumen

BiRefNet-V2-COD es un modelo de segmentacion de imagenes especializado en deteccion de objetos camuflados (Camouflaged Object Detection, COD), desarrollado por ZhengPeng7 como parte de la familia BiRefNet-V2. Se trata de un checkpoint de la arquitectura BiRefNet-V2 —que reformula la referencia bilateral para segmentacion dicotomica de alta resolucion— equipado con un backbone DINOv3-L (ViT-Large, patch 16) de Meta. El modelo genera mascaras binarias de alta precision para separar objetos camuflados del fondo en escenas naturales.

El modelo resuelve un problema particularmente dificil dentro de la segmentacion: localizar y delimitar objetos que se confunden deliberadamente con su entorno (animales camuflados, objetos artificiales, personas ocultas). Con 312 millones de parametros y un backbone ViT-Large preentrenado con DINOv3, alcanza valores de S-measure superiores a 0,92 en los cuatro conjuntos de test reportados (TE-CAMO, TE-COD10K, NC4K y CHAMELEON), lo que lo situa como un referente en la tarea.

Es relevante ahora porque BiRefNet-V2 incorpora el backbone DINOv3 de Meta y ofrece pesos en formatos safetensors y ONNX, con soporte para transformers.js, lo que facilita su despliegue tanto en servidor como en navegador. Su licencia MIT permite uso comercial del modelo, aunque los conjuntos de datos de evaluacion tienen restricciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (transformer con backbone ViT-Large DINOv3, patch 16) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Tamano del repositorio | 3,2 GB |
| Modelo base | timm/vit_large_patch16_dinov3.lvd1689m |
| Pipeline | image-segmentation |
| Libreria | transformers (custom_code), transformers.js |
| Tarea | Camouflaged Object Detection (COD), Dichotomous Image Segmentation (DIS), Salient Object Detection (SOD), background removal, mask generation |

## Arquitectura y entrenamiento

BiRefNet-V2-COD emplea la arquitectura BiRefNet-V2, una red de segmentacion bicapa que reformula el mecanismo de referencia bilateral para segmentacion dicotomica de alta resolucion. El backbone es un ViT-Large con patch de 16 pixeles preentrenado con DINOv3 (variante `vit_large_patch16_dinov3.lvd1689m` de timm), lo que aporta representaciones visuales densas y robustas. El modelo tiene 312.370.807 parametros totales y produce mascaras binarias de alta resolucion.

El entrenamiento se realizo sobre los conjuntos COD10K-TR y CAMO-TR, con un total de 4.040 imagenes, durante 30 epocas segun el plan de entrenamiento del repositorio de codigo (`scripts/train.sh`). Los pesos publicados corresponden a la epoca 12. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens o pasos, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision). El modelo forma parte del paper "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272).

## Capacidades

- Segmentacion de imagenes para deteccion de objetos camuflados (COD) en escenas naturales.
- Segmentacion dicotomica de alta resolucion (DIS) y generacion de mascaras binarias.
- Deteccion de objetos salient (SOD) y eliminacion de fondo (background removal).
- Generacion de mascaras para objetos que se confunden con el entorno (animales, objetos artificiales, personas ocultas).
- Inferencia en navegador mediante transformers.js gracias a los pesos ONNX.
- Integracion con la libreria transformers de Hugging Face (requiere `custom_code`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- **Deteccion de fauna en fotografia de naturaleza**: el modelo segmenta animales camuflados en escenas complejas, util para catalogacion automatica de biodiversidad y estudios de campo donde la localizacion manual es inviable.
- **Analisis de imagenes medicas o de inspeccion**: la capacidad de separar objetos de bajo contraste frente al fondo permite aplicaciones en deteccion de anomalias visuales, aunque requiere validacion especifica en el dominio.
- **Eliminacion de fondo en produccion**: con pesos ONNX y soporte de transformers.js, puede integrarse en pipelines de edicion de imagen en navegador o servidor para recortar sujetos con contornos complejos.
- **Vigilancia y seguridad**: deteccion de personas u objetos ocultos o camuflados en imagenes de camaras, aprovechando la especializacion del modelo en objetos de bajo contraste.
- **Automatizacion de anotacion de datasets**: generacion de mascaras preliminares para acelerar el etiquetado de conjuntos de datos de segmentacion, reduciendo el trabajo manual de anotadores.
- **Realidad aumentada y efectos visuales**: extraccion de mascaras de sujetos para composicion en tiempo real o postproduccion, con la ventaja de funcionar en el navegador mediante ONNX.
- **Analisis de imagenes satelitales o aereas**: segmentacion de objetivos camuflados en entornos complejos, siempre que se valide el rendimiento en el dominio concreto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en los conjuntos de test de la tarea COD. En todas las metricas, mayor es mejor excepto en MAE.

| Test set | S-measure | weighted F | mean F | mean E | max E | MAE |
|---|---|---|---|---|---|---|
| TE-CAMO | 0,925 | 0,909 | 0,916 | 0,963 | 0,971 | 0,024 |
| TE-COD10K | 0,934 | 0,901 | 0,906 | 0,970 | 0,978 | 0,012 |
| NC4K | 0,928 | 0,908 | 0,918 | 0,959 | 0,967 | 0,020 |
| CHAMELEON | 0,938 | 0,913 | 0,918 | 0,970 | 0,980 | 0,016 |

Notas sobre los conjuntos de test:

| Test set | Imagenes | Descripcion | Licencia de los datos |
|---|---|---|---|
| TE-CAMO | 250 | Objetos camuflados natural y artificialmente (animales y humanos) | CC BY-NC-SA 4.0 |
| TE-COD10K | 2.026 | Imagenes camufladas de escenas naturales, 78 categorias de objeto | Solo uso no comercial |
| NC4K | 4.121 | Objetos camuflados descargados de Internet | No declarada |
| CHAMELEON | 76 | Fotos de animales camuflados anotadas manualmente | No declarada |

CHAMELEON no se reporta en el paper. No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 312 millones de parametros y pesos de 3,2 GB en el repositorio (safetensors + ONNX), la inferencia en precision completa requiere aproximadamente 2-4 GB de VRAM, dependiendo de la resolucion de entrada y del backend.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM para inferencia; para procesamiento por lotes o alta resolucion se recomiendan GPUs de gama alta como A100, H100 o RTX 4090.
- **Consumer GPU**: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o superiores; en GPUs con 4-6 GB puede funcionar con resoluciones reducidas.
- **Opciones de despliegue**: transformers (con `custom_code`), ONNX Runtime, transformers.js para navegador. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables en los mismos benchmarks. La model card no incluye tablas comparativas con otras arquitecturas de segmentacion (como SINet, ZoomNet u otras variantes de BiRefNet). Como referencia estructural, el propio modelo se basa en BiRefNet-V2, y su backbone DINOv3-L lo diferencia de versiones anteriores basadas en Swin o PVT.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-V2-COD | 312,4 M | no disponible (vision) | MIT | Hugging Face (safetensors, ONNX) |
| Otros modelos COD | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse sobre COD10K-TR y CAMO-TR, puede heredar sesgos de composicion y categorias de esos conjuntos.
- **Riesgo de alucinacion**: al ser un modelo de segmentacion, no genera texto; el riesgo se traduce en mascaras erroneas o falsos positivos en escenas con objetos no camuflados o fuera de distribucion.
- **Limitaciones de contexto o idioma**: no aplica contexto textual ni idioma; la resolucion de entrada y el dominio visual condicionan el rendimiento.
- **Restricciones de licencia**: el modelo tiene licencia MIT (uso comercial permitido), pero los conjuntos de datos de evaluacion tienen restricciones: TE-CAMO es CC BY-NC-SA 4.0, TE-COD10K es solo no comercial, y NC4K y CHAMELEON no declaran licencia. Esto afecta al uso de los datos de evaluacion, no al modelo en si.
- **Caveats para produccion**: requiere `trust_remote_code` en transformers por el uso de `custom_code`; el rendimiento en dominios distintos a los de entrenamiento (medico, satelital, industrial) no esta garantizado y debe validarse; los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Repositorio de codigo: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset COD10K: https://github.com/DengPingFan/SINet
- Dataset CAMO: https://sites.google.com/view/ltnghia/research/camo
- Dataset NC4K: https://github.com/JingZhang617/COD-Rank-Localize-and-Segment
- Dataset CHAMELEON: https://www.polsl.pl/rau6/chameleon-database-animal-camouflage-analysis/
- Paper CAMO (CVIU 2019): https://arxiv.org/abs/2105.09451
- Paper COD10K (CVPR 2020): https://openaccess.thecvf.com/content_CVPR_2020/html/Fan_Camouflaged_Object_Detection_CVPR_2020_paper.html
- Paper NC4K (CVPR 2021): https://arxiv.org/abs/2103.04011
