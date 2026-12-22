# ZhengPeng7/BiRefNet-V2-HRSOD

## Resumen

BiRefNet-V2-HRSOD es un modelo de segmentación de imágenes desarrollado por ZhengPeng7 (Zheng Peng) que implementa la arquitectura BiRefNet-V2, una evolución de la red bilateral de referencia para segmentación dicotómica de alta resolución (DIS). El checkpoint está especializado en detección de objetos salientes de alta resolución (HRSOD) y emplea como backbone un ViT-Large de DINOv3 (`timm/vit_large_patch16_dinov3.lvd1689m`).

El modelo resuelve el problema de generar máscaras de segmentación precisas sobre imágenes de alta resolución (hasta 4K), una tarea relevante para eliminación de fondos, generación de máscaras y pipelines de edición de imagen en producción. Con 312 millones de parámetros y pesos publicados en safetensors y ONNX, es desplegable tanto en servidores como en entornos web mediante transformers.js.

Su relevancia actual radica en que combina un backbone de última generación (DINOv3) con una arquitectura específicamente diseñada para alta resolución, ofreciendo métricas SOTA en benchmarks como DAVIS-S (S-measure 0.979) y soporte nativo en ComfyUI desde la versión v0.48.0, lo que facilita su integración en flujos de trabajo de generación de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone ViT-Large (DINOv3, patch 16) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX; cuantizaciones específicas no declaradas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2 es una arquitectura de segmentación binaria de imagen basada en una red bilateral de referencia, que combina un encoder ViT-Large preentrenado con DINOv3 y un decoder que produce máscaras de segmentación de alta resolución. El backbone `vit_large_patch16_dinov3.lvd1689m` aporta representaciones visuales autosupervisadas de alta calidad, mientras que el diseño bilateral de BiRefNet procesa simultáneamente información de bajo y alto nivel para refinar los bordes de la máscara.

El checkpoint HRSOD se entrenó sobre los conjuntos de entrenamiento DUTS-TR, HRSOD-TR y UHRSD-TR, orientados a detección de objetos salientes en imágenes de alta resolución. La model card no detalla el número exacto de tokens de imagen, la composición completa del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de segmentación). El checkpoint corresponde a la fila `sota_hrsod_canonical_dhu_1--epoch_16` de los registros de evaluación publicados con el modelo.

## Capacidades

- Segmentación binaria de objetos salientes en imágenes de alta resolución (hasta 4K y superiores).
- Eliminación de fondo (background removal) y generación de máscaras (mask generation).
- Segmentación dicotómica de imagen (DIS), detección de objetos camuflados (COD) y detección de objetos salientes (SOD), según las etiquetas del modelo.
- Inferencia en navegador mediante transformers.js y exportación ONNX.
- Integración nativa en ComfyUI desde la versión v0.48.0.
- Soporte en la librería transformers con `custom_code`.
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente visual).

## Casos de uso

- Eliminación de fondo en comercio electrónico: el modelo genera máscaras precisas sobre fotos de producto en alta resolución, adecuado para catálogos donde los bordes finos (pelos, transparencias, tejidos) requieren precisión subpíxel.
- Edición de imagen en pipelines de diseño gráfico: integrado en ComfyUI, permite segmentar sujetos en imágenes 4K antes de aplicar composiciones, retoques o cambios de fondo sin pérdida de detalle.
- Procesado de vídeo frame a frame: al estar entrenado sobre DAVIS-S (imágenes derivadas del dataset de segmentación de vídeo DAVIS), es adecuado para extraer máscaras consistentes en secuencias de vídeo de alta definición.
- Segmentación en navegador para aplicaciones web: la disponibilidad de pesos ONNX y soporte transformers.js permite ejecutar la segmentación en cliente sin enviar imágenes a servidores, útil en herramientas de privacidad.
- Automatización de recortes en marketing y redes sociales: generación masiva de máscaras para adaptar creatividades a distintos formatos y fondos.
- Análisis de imágenes aéreas o de satélite de alta resolución: la capacidad de trabajar con imágenes 4K o superiores facilita la extracción de objetos salientes en escenas complejas.
- Preprocesado para modelos generativos: producción de máscaras de segmentación que alimentan pipelines de inpainting o control de composición en modelos de difusión.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (mayor es mejor excepto MAE):

| Test set | S-measure | max F | mean E | MAE |
|---|---|---|---|---|
| DAVIS-S | 0.979 | 0.984 | 0.993 | 0.00396 |
| TE-HRSOD | 0.968 | 0.969 | 0.980 | 0.010 |
| TE-UHRSD | 0.960 | 0.967 | 0.973 | 0.015 |
| TE-DUTS | 0.950 | 0.949 | 0.969 | 0.016 |
| DUT-OMRON | 0.895 | 0.864 | 0.916 | 0.035 |

Los datos provienen de los registros de evaluación liberados con el checkpoint (fila `sota_hrsod_canonical_dhu_1--epoch_16`). No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 312 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,25 GB, y en fp16 aproximadamente 625 MB, a lo que hay que sumar activaciones según la resolución de entrada (las imágenes 4K incrementan notablemente el consumo).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 para resoluciones moderadas, y en A100/H100 para lotes grandes o resoluciones 4K.
- Cabe en consumer GPU: sí, previsiblemente en GPUs con 8 GB o más de VRAM para resoluciones estándar; para 4K se recomienda más memoria.
- Opciones de despliegue: transformers (con `custom_code`), ONNX Runtime, transformers.js (navegador), ComfyUI (soporte nativo desde v0.48.0). No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento, licencia) para construir una comparativa rigurosa. Los benchmarks publicados solo incluyen los resultados del propio modelo sobre los conjuntos de test, sin filas de comparación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre datasets de saliencia (DUTS, HRSOD, UHRSD) puede heredar sesgos de composición y de objetos predominantes en esas colecciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir máscaras incorrectas en escenas ambiguas o con múltiples objetos salientes.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada condiciona el rendimiento y el consumo de memoria.
- Restricciones de licencia: el modelo se publica bajo licencia MIT, lo que permite uso comercial. No obstante, algunos datasets de evaluación y entrenamiento (DAVIS, DUTS, DUT-OMRON) tienen licencias no declaradas o con derechos reservados en sus anotaciones; conviene revisar el uso de datos derivados en productos comerciales.
- Caveats para producción: el modelo está especializado en HRSOD y puede no generalizar igual de bien a tareas DIS o COD fuera de su dominio de entrenamiento; verificar el rendimiento en el caso de uso concreto antes de desplegar. Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentación ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Dataset DUTS: https://saliencydetection.net/duts/
- Dataset HRSOD: https://github.com/yi94code/HRSOD
- Dataset UHRSD: https://github.com/iCVTEAM/PGNet
- Dataset DUT-OMRON: https://saliencydetection.net/dut-omron/
- Paper HRSOD (ICCV 2019): https://arxiv.org/abs/1908.07274
- Paper UHRSD (CVPR 2022): https://arxiv.org/abs/2204.05041
