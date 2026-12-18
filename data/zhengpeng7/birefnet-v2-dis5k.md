# ZhengPeng7/BiRefNet-V2-DIS5K

## Resumen

BiRefNet-V2-DIS5K es un modelo de segmentacion de imagenes de alta resolucion especializado en segmentacion dicotomica de imagenes (DIS), es decir, la extraccion de primer plano de alta precision con bordes finos. Lo desarrolla ZhengPeng7 (Peng Zheng) como parte del proyecto BiRefNet-V2, presentado en el articulo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272).

El modelo emplea un backbone DINOv3-L (timm/vit_large_patch16_dinov3.lvd1689m) con la arquitectura de referencia bilateral de BiRefNet-V2, y cuenta con 312.370.807 parametros. Se ha entrenado sobre el conjunto DIS5K-TR y es uno de los checkpoints oficiales publicados junto al articulo.

Su relevancia actual radica en que ofrece resultados de segmentacion de primer plano de muy alta calidad (max F de hasta 0,951 en DIS-TE3 y MAE de 0,019) con licencia MIT, y con soporte nativo en ComfyUI desde la version v0.48.0, exportacion a ONNX y compatibilidad con transformers.js, lo que facilita su integracion tanto en entornos de investigacion como en pipelines de produccion de eliminacion de fondos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-L (ViT-L/16, timm/vit_large_patch16_dinov3.lvd1689m) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Tarea (pipeline) | image-segmentation |
| Libreria | transformers (custom_code) |
| Tamano del repo | 3,2 GB |
| Modelo base | timm/vit_large_patch16_dinov3.lvd1689m |
| Dataset de entrenamiento | DIS5K-TR |
| Descargas / likes | 1225 / 10 |

## Arquitectura y entrenamiento

BiRefNet-V2 es una evolucion de la arquitectura BiRefNet, que combina una red troncal de vision (en este checkpoint, DINOv3-L, un ViT-Large con parches de 16x16) con modulos de referencia bilateral disenados para la segmentacion dicotomica de alta resolucion. La segmentacion dicotomica de imagenes busca separar el objeto de primer plano del fondo con precision subpixel en los contornos, algo especialmente exigente en objetos con estructuras finas (pelaje, ramas, encajes, etc.).

El checkpoint se ha entrenado sobre la particion de entrenamiento del conjunto DIS5K (DIS5K-TR) y se evalua sobre las cuatro particiones de test DIS-TE1 a DIS-TE4 y el conjunto de validacion DIS-VD. En la informacion disponible no se detallan el numero exacto de tokens/imagenes de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de refinamiento como RLHF o DPO (no aplicables directamente a un modelo de segmentacion). El articulo asociado (arXiv:2611.11272) contiene los detalles completos de la arquitectura y el procedimiento de entrenamiento.

## Capacidades

- Segmentacion dicotomica de imagenes (DIS): extraccion de primer plano con contornos de alta precision.
- Eliminacion de fondo (background removal) en imagenes de alta resolucion.
- Generacion de mascaras (mask generation) para objetos individuales.
- Deteccion de objetos camuflados (Camouflaged Object Detection, COD).
- Deteccion de objetos sobresalientes (Salient Object Detection, SOD).
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- Compatibilidad con transformers.js para inferencia en navegador.
- Soporte nativo en ComfyUI desde la version v0.48.0.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente de vision para segmentacion.

## Casos de uso

- Eliminacion de fondos en comercio electronico: el modelo genera mascaras de alta precision para fotografias de producto, lo que permite sustituir fondos de forma automatizada en catalogos con miles de imagenes. Su max F superior a 0,93 en todos los conjuntos de test lo hace adecuado para producción.
- Edicion fotografica y diseno grafico: extraccion de sujetos con contornos finos (pelo, tejidos, vegetacion) para composiciones en herramientas de diseno o flujos de trabajo en ComfyUI.
- Segmentacion en imagenes medicas o cientificas (uso de investigacion): la alta sensibilidad en bordes es util para aislar estructuras en imagenes de microscopia o radiologia dentro de proyectos de investigacion no comerciales, respetando los terminos del dataset DIS5K.
- Deteccion de objetos camuflados en imagen aerea o natural: aplicable a tareas de vigilancia, biologia o busqueda y rescate donde el objeto se confunde con el fondo, gracias a su entrenamiento en tareas COD.
- Generacion de mascaras para pipelines de vision por computador: integracion del modelo como etapa previa de segmentacion en sistemas de analisis de imagen, con exportacion ONNX para despliegue en servidores o en el navegador via transformers.js.
- Automatizacion de flujos en ComfyUI: nodos nativos de eliminacion de fondo en ComfyUI v0.48.0 o superior permiten incorporar el modelo en grafos de generacion de imagen sin escribir codigo.
- Procesamiento por lotes en la nube: con 312 millones de parametros y pesos en safetensors, el modelo puede servirse en GPU de gama alta para lotes de imagenes de alta resolucion en pipelines de produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fila `fish_d_2--epoch_32`). Mayor es mejor excepto en MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,914 | 0,890 | 0,022 | 0,927 | 0,949 | 94 |
| DIS-TE2 | 0,939 | 0,915 | 0,020 | 0,940 | 0,960 | 225 |
| DIS-TE3 | 0,951 | 0,926 | 0,019 | 0,942 | 0,968 | 473 |
| DIS-TE4 | 0,939 | 0,908 | 0,027 | 0,933 | 0,959 | 2150 |
| DIS-VD | 0,932 | 0,907 | 0,024 | 0,935 | 0,956 | 731 |

Los conjuntos DIS-TE1 a DIS-TE4 contienen 500 imagenes cada uno y estan ordenados en complejidad creciente de forma; DIS-VD es el conjunto de validacion. Los resultados no estan verificados por el Hub (verified: false). No se han publicado en la informacion disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 312 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 1,25 GB, y en fp16/bf16 unos 0,62 GB, a lo que hay que sumar la memoria de activaciones para imagenes de alta resolucion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es compatible con GPU de consumo modernas (por ejemplo, RTX 3090/4090) y con GPU de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU de consumo: si, previsiblemente en GPU con 8 GB o mas de VRAM, aunque no se especifica en la documentacion disponible.
- Opciones de despliegue: transformers (custom_code), ONNX Runtime, transformers.js (navegador), ComfyUI (soporte nativo desde v0.48.0). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (como versiones anteriores de BiRefNet, U2-Net, IS-Net o SAM) para realizar una comparativa cuantitativa. Los datos cualitativos disponibles son:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-V2-DIS5K | 312.370.807 | no disponible | MIT | Hugging Face, ONNX, transformers.js, ComfyUI |
| Alternativas de segmentacion dicotomica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre DIS5K, el rendimiento puede degradarse en dominios de imagen muy alejados de la distribucion del dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de mascaras incorrectas en objetos con estructuras muy finas o fondos complejos; el HCE aumenta en conjuntos mas complejos (2150 en DIS-TE4 frente a 94 en DIS-TE1).
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene capacidades multilingues; la resolucion de entrada y el comportamiento en imagenes de muy alta resolucion no se detallan en la informacion disponible.
- Restricciones de licencia: los pesos tienen licencia MIT, pero el dataset DIS5K tiene terminos de uso no comerciales (solo investigacion o educacion, sin redistribucion), lo que puede afectar a la interpretacion del uso comercial derivado del entrenamiento.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados por el Hub; el modelo requiere `trust_remote_code` en transformers por usar `custom_code`; el repo ocupa 3,2 GB, lo que puede ser relevante en despliegues con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Articulo BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Articulo DIS (ECCV 2022): https://arxiv.org/abs/2203.03041
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentacion ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- Dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Terminos de uso DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
