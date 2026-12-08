# ZhengPeng7/BiRefNet-V2-HRSOD

## Resumen

BiRefNet-V2-HRSOD es un modelo de segmentación de imágenes especializado en detección de objetos salientes de alta resolución (HRSOD), desarrollado por ZhengPeng7 como parte del trabajo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation". El modelo emplea un backbone DINOv3-L (ViT-Large, parche 16) sobre el que se construye una arquitectura de referencia bilateral orientada a la generación de máscaras de alta calidad, incluyendo eliminación de fondo, segmentación dicotómica y detección de objetos camuflados.

Con 312,4 millones de parámetros, el checkpoint está afinado específicamente para la tarea HRSOD sobre los conjuntos DUTS-TR, HRSOD-TR y UHRSD-TR durante 20 épocas. Es relevante para pipelines de visión por computador que necesitan recortes precisos de sujetos en imágenes de alta resolución (Full HD, 4K y superiores), donde los modelos genéricos de segmentación suelen perder detalle en los bordes.

El modelo se distribuye bajo licencia MIT, con pesos en safetensors y ONNX, y es compatible con la librería transformers, transformers.js y endpoints de inferencia. Su tamaño de repositorio es de 3,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ViT-Large (DINOv3-L, patch 16) con módulo de referencia bilateral BiRefNet-V2 |
| Parámetros totales | 312.370.807 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Modelo base | timm/vit_large_patch16_dinov3.lvd1689m |
| Tarea | Segmentación de imágenes (HRSOD, DIS, COD, SOD) |
| Repositorio | 3,2 GB |
| Compatibilidad | transformers, transformers.js, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo combina un backbone ViT-Large preentrenado DINOv3 (variante `vit_large_patch16_dinov3.lvd1689m` de timm) con la arquitectura BiRefNet-V2, que reformula la referencia bilateral para segmentación dicotómica de alta resolución. La salida es una máscara de segmentación binaria o probabilística del objeto saliente. El checkpoint corresponde a la variante HRSOD del paper, afinada sobre DUTS-TR, HRSOD-TR y UHRSD-TR durante 20 épocas siguiendo el schedule de `scripts/train.sh` del repositorio oficial.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de los tres conjuntos citados, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de segmentación). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal, que no proceden en este tipo de arquitectura. La innovación principal es el esquema de referencia bilateral de BiRefNet-V2 aplicado a resolución alta.

## Capacidades

- Segmentación de objetos salientes en imágenes de alta resolución (Full HD, 4K y superiores).
- Generación de máscaras de alta calidad para eliminación de fondo (background removal).
- Segmentación dicotómica de imágenes (Dichotomous Image Segmentation, DIS).
- Detección de objetos camuflados (Camouflaged Object Detection, COD).
- Detección de objetos salientes (Salient Object Detection, SOD).
- Generación de máscaras (mask-generation) para pipelines de edición y composición.
- Exportación a ONNX y ejecución en navegador vía transformers.js.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, visión general, audio ni modo thinking.

## Casos de uso

- Eliminación de fondo en producción: el modelo genera máscaras de sujeto en imágenes de alta resolución, adecuado para estudios de fotografía, e-commerce y herramientas de diseño que necesitan recortes limpios en 4K sin intervención manual.
- Segmentación de sujetos en vídeo Full HD: al estar entrenado sobre DAVIS-S (1920x1080), puede aplicarse fotograma a fotograma en pipelines de postproducción para rotoscopia asistida y composición.
- Preprocesado para modelos generativos: las máscaras de alta calidad sirven como entrada para inpainting, outpainting y edición condicionada por máscara en flujos de difusión.
- Detección de objetos camuflados en imágenes aéreas o de vigilancia: la variante entrenada para COD permite localizar objetos que se confunden con el fondo, útil en inspección industrial y teledetección.
- Automatización de catálogos de producto: extracción del sujeto en imágenes 4K para normalizar fondos y generar fichas de producto consistentes.
- Herramientas de edición en navegador: gracias a la exportación ONNX y transformers.js, puede ejecutarse del lado del cliente para recortes interactivos sin enviar imágenes a un servidor.
- Segmentación asistida en investigación biomédica o microscopía: con ajuste fino sobre dominios específicos, el backbone DINOv3-L ofrece representaciones robustas para objetos de bajo contraste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los conjuntos de test de la tarea HRSOD. Mayor es mejor salvo en MAE.

| Test set | S-measure | max F | mean E | MAE |
|---|---|---|---|---|
| DAVIS-S | 0,979 | 0,984 | 0,993 | 0,00396 |
| TE-HRSOD | 0,968 | 0,969 | 0,980 | 0,010 |
| TE-UHRSD | 0,960 | 0,967 | 0,973 | 0,015 |
| TE-DUTS | 0,950 | 0,949 | 0,969 | 0,016 |
| DUT-OMRON | 0,895 | 0,864 | 0,916 | 0,035 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la model card; las tablas completas están en el repositorio de GitHub del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,25 GB solo para pesos (312,4 M de parámetros), más activaciones; en la práctica se recomienda al menos 4-6 GB para imágenes de alta resolución.
- En FP16/BF16: alrededor de 0,65 GB de pesos, con picos de memoria por activaciones que dependen de la resolución de entrada.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes a 4K; RTX 4090, RTX 3090 o RTX 4080 para uso individual a alta resolución.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para imágenes Full HD; para 4K se recomienda 12 GB o más.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), endpoints de Hugging Face; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-HRSOD | 312,4 M | HRSOD / DIS / COD / SOD | Alta resolución (hasta 4K+) | MIT | Hugging Face, ONNX, transformers.js |
| BiRefNet (v1) | no disponible en la información | DIS / SOD | Alta resolución | MIT (según repo original) | Hugging Face |
| SAM 2 (Segment Anything 2) | no disponible en la información | Segmentación promptable | no disponible | Apache 2.0 (según Meta) | Hugging Face, repo oficial |
| U2-Net / IS-Net | no disponible en la información | SOD / DIS | Resolución media | Apache 2.0 (según repo original) | Hugging Face, GitHub |

No se dispone en la información proporcionada de datos comparativos de rendimiento frente a estos modelos; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de falsos positivos/negativos en la máscara: objetos poco contrastados, transparencias, pelo fino o bordes difusos pueden segmentarse de forma incompleta.
- El modelo está especializado en objetos salientes; no realiza segmentación semántica por clases ni instancias múltiples con etiquetas.
- No soporta entrada de texto ni instrucciones en lenguaje natural; la tarea está fijada por el checkpoint.
- Licencia MIT para los pesos, pero los conjuntos de datos de entrenamiento y evaluación tienen licencias dispares: DAVIS es CC BY-NC 4.0 (no comercial), y DUTS y DUT-OMRON no declaran licencia de datos y reservan derechos sobre las anotaciones. Revisar antes de uso comercial.
- El checkpoint está afinado para HRSOD; para otras tareas (COD, DIS) existen otros checkpoints del mismo proyecto que pueden rendir mejor.
- No se documentan sesgos demográficos ni de dominio; el rendimiento puede degradarse en imágenes médicas, satelitales o de microscopía sin ajuste fino.
- Para producción a gran escala conviene validar latencia y memoria en el hardware objetivo, ya que no se publican cifras de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Repositorio del proyecto: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset DUTS: https://saliencydetection.net/duts/
- Dataset HRSOD: https://github.com/yi94code/HRSOD
- Dataset UHRSD (PGNet): https://github.com/iCVTEAM/PGNet
- Dataset DUT-OMRON: https://saliencydetection.net/dut-omron/
- Paper HRSOD (ICCV 2019): https://arxiv.org/abs/1908.07274
- Paper UHRSD (CVPR 2022): https://arxiv.org/abs/2204.05041
- Paper DUTS (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Wang_Learning_to_Detect_CVPR_2017_paper.html
- Paper DUT-OMRON (CVPR 2013): https://openaccess.thecvf.com/content_cvpr_2013/html/Yang_Saliency_Detection_via_2013_CVPR_paper.html
