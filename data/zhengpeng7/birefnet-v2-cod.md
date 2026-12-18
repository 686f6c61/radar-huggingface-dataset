# ZhengPeng7/BiRefNet-V2-COD

## Resumen

BiRefNet-V2-COD es un modelo de segmentación de imágenes especializado en detección de objetos camuflados (COD, por sus siglas en inglés), desarrollado por ZhengPeng7 como parte del proyecto BiRefNet-V2. Implementa una arquitectura de referencia bilateral de alta resolución sobre un backbone DINOv3-L (ViT-Large con patch size 16), con 312 millones de parámetros. Resuelve el problema de segmentar objetos que se confunden con su entorno, una tarea especialmente difícil dentro de la segmentación dicotómica de imágenes.

El modelo se publica bajo licencia MIT, con pesos en safetensors y ONNX, y es compatible con la librería transformers y transformers.js. Su relevancia actual radica en que ofrece un checkpoint especializado en COD dentro de la familia BiRefNet-V2, con resultados publicados en cuatro conjuntos de test (TE-CAMO, TE-COD10K, NC4K y CHAMELEON) y soporte nativo en ComfyUI desde la versión v0.48.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (referencia bilateral) con backbone DINOv3-L (ViT-Large, patch 16) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2 emplea una arquitectura de referencia bilateral (bilateral reference) diseñada para segmentación dicotómica de imágenes de alta resolución. El backbone es DINOv3-L (ViT-Large con patch size 16, variante `timm/vit_large_patch16_dinov3.lvd1689m`), sobre el que se construye la cabeza de segmentación de BiRefNet-V2. El modelo tiene 312.370.807 parámetros y está especializado en detección de objetos camuflados (COD).

El checkpoint fue entrenado sobre los conjuntos de entrenamiento COD10K-TR y CAMO-TR. Corresponde a la época 12 (`cod--epoch_12`) del entrenamiento y forma parte del paper "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). No se dispone en la información proporcionada de detalles sobre el número total de tokens/imágenes de entrenamiento, composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de segmentación).

## Capacidades

- Segmentación de imágenes para detección de objetos camuflados (COD).
- Generación de máscaras binarias de alta resolución.
- Eliminación de fondo (background removal).
- Segmentación dicotómica de imágenes (DIS).
- Detección de objetos salientes (salient object detection).
- Compatible con el pipeline `image-segmentation` de transformers.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- Soporte en transformers.js para inferencia en navegador.
- Integración nativa en ComfyUI desde la versión v0.48.0.

## Casos de uso

- Eliminación de fondo en flujos de diseño gráfico y edición fotográfica: el modelo genera máscaras de alta resolución que permiten recortar sujetos incluso cuando el contraste con el fondo es bajo, gracias a su especialización en objetos camuflados.
- Procesamiento de imágenes de fauna en estudios de biodiversidad: la detección de animales camuflados en fotografías de campo es una tarea donde los modelos genéricos fallan; este checkpoint está entrenado específicamente sobre COD10K y CAMO, con categorías de fauna natural.
- Automatización de pipelines de recorte en comercio electrónico: para productos fotografiados sobre fondos complejos o poco contrastados, el modelo produce máscaras limpias que se pueden usar para composición sobre fondos neutros.
- Integración en ComfyUI para flujos de generación de imágenes: al estar soportado nativamente desde ComfyUI v0.48.0, se puede encadenar con modelos de difusión para tareas de inpainting, composición o segmentación previa.
- Segmentación en aplicaciones web del lado del cliente: la disponibilidad de pesos ONNX y soporte en transformers.js permite ejecutar la segmentación en el navegador sin backend, útil para herramientas de edición de imagen ligeras.
- Preprocesado para visión por computador en robótica o vigilancia: la capacidad de aislar objetos camuflados en escenas naturales puede servir como etapa previa de detección o seguimiento en entornos donde el contraste es reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre los conjuntos de test de la tarea COD. Mayor es mejor excepto en MAE.

| Test set | S-measure | weighted F | mean F | mean E | max E | MAE |
|---|---|---|---|---|---|---|
| TE-CAMO | 0.925 | 0.909 | 0.916 | 0.963 | 0.971 | 0.024 |
| TE-COD10K | 0.934 | 0.901 | 0.906 | 0.970 | 0.978 | 0.012 |
| NC4K | 0.928 | 0.908 | 0.918 | 0.959 | 0.967 | 0.020 |
| CHAMELEON | 0.938 | 0.913 | 0.918 | 0.970 | 0.980 | 0.016 |

Nota: CHAMELEON no se reporta en el paper. Los resultados corresponden a la fila `cod--epoch_12` de los logs de evaluación publicados con el checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 312 millones de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 1,25 GB; en fp16 aproximadamente 0,62 GB, a lo que hay que sumar activaciones y memoria de la imagen de entrada.
- GPU recomendadas: no disponible. Por tamaño de modelo, cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) en fp16, aunque no se proporcionan cifras oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, pero no se confirma en la información disponible.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), ComfyUI (soporte nativo desde v0.48.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo pertenece a la familia BiRefNet-V2, cuyos otros checkpoints (DIS, HRSOD, etc.) se distribuyen en el mismo repositorio de GitHub, pero no se incluyen sus métricas en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- Es un modelo especializado en detección de objetos camuflados; su rendimiento en otras tareas de segmentación (por ejemplo, segmentación semántica genérica o instancias múltiples) no está documentado en la información disponible.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento con imágenes fuera de dominio.
- Riesgo de alucinación de máscaras: al ser un modelo de segmentación, puede generar máscaras espurias en escenas sin objeto camuflado claro; no se documenta en la información proporcionada.
- La licencia del modelo es MIT, pero los datasets de evaluación y entrenamiento tienen licencias propias: TE-CAMO es CC BY-NC-SA 4.0, TE-COD10K es solo para fines no comerciales, y NC4K y CHAMELEON no declaran licencia. Esto puede afectar al uso comercial derivado del entrenamiento, aunque la licencia del modelo en sí es MIT.
- No se dispone de información sobre cuantizaciones soportadas ni sobre requisitos de hardware oficiales.
- El idioma no es aplicable (modelo de imagen), pero no se documenta el comportamiento multilingüe ni la robustez ante distintos tipos de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper: https://arxiv.org/pdf/2611.11272
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentación ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset COD10K: https://github.com/DengPingFan/SINet
- Dataset CAMO: https://sites.google.com/view/ltnghia/research/camo
- Dataset NC4K: https://github.com/JingZhang617/COD-Rank-Localize-and-Segment
- Dataset CHAMELEON: https://www.polsl.pl/rau6/chameleon-database-animal-camouflage-analysis/
