# ZhengPeng7/BiRefNet-V2-COD

## Resumen

BiRefNet-V2-COD es un modelo de segmentacion de imagenes especializado en deteccion de objetos camuflados (COD, por sus siglas en ingles), desarrollado por ZhengPeng7 como uno de los checkpoints de la familia BiRefNet-V2. Emplea una arquitectura de referencia bilateral con un backbone DINOv3-L (ViT-Large) y esta disenado para separar objetos que se confunden con su entorno, una tarea mas exigente que la segmentacion dicotomica clasica.

El modelo se distribuye bajo licencia MIT, con 312 millones de parametros y pesos en safetensors y ONNX, lo que facilita su despliegue tanto en Python (via transformers) como en entornos web (transformers.js) y en ComfyUI. Su relevancia actual radica en que ofrece resultados de vanguardia en deteccion de camuflaje con un modelo de tamano manejable y una integracion sencilla en pipelines de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (referencia bilateral) con backbone DINOv3-L (ViT-Large, patch 16) |
| Parametros totales | 312.370.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2-COD se basa en la arquitectura BiRefNet-V2, que reformula la referencia bilateral para segmentacion dicotomica de alta resolucion. El backbone es un ViT-Large de DINOv3 (`vit_large_patch16_dinov3.lvd1689m`), que aporta representaciones visuales densas y robustas. La cabeza de segmentacion produce una mascara binaria del objeto camuflado.

El checkpoint esta entrenado sobre los conjuntos de entrenamiento COD10K-TR y CAMO-TR, ambos orientados a deteccion de objetos camuflados. No se dispone de informacion detallada sobre el numero de tokens, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de segmentacion). La innovacion principal es la combinacion del backbone DINOv3-L con el modulo de referencia bilateral de BiRefNet-V2, que mejora la delimitacion de objetos con bajo contraste respecto al fondo.

## Capacidades

- Segmentacion de imagenes orientada a deteccion de objetos camuflados (COD).
- Generacion de mascaras binarias de alta calidad para objetos que se confunden con el entorno.
- Segmentacion dicotomica de imagenes (DIS) y deteccion de objetos salientes (SOD), segun las tareas declaradas en los tags.
- Eliminacion de fondo (background removal) y generacion de mascaras.
- Integracion con transformers, ONNX, transformers.js y ComfyUI (soporte nativo desde ComfyUI v0.48.0).
- No soporta tool calling, agentes ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Deteccion de fauna camuflada en estudios de biodiversidad: el modelo puede generar mascaras de animales que se confunden con la vegetacion, facilitando el conteo y seguimiento automatizado en imagenes de campo.
- Segmentacion en imagenes medicas o de inspeccion industrial: util para aislar defectos o estructuras de bajo contraste que otros modelos pasan por alto.
- Eliminacion de fondo en produccion creativa: integrado en ComfyUI o transformers.js, permite recortar objetos complejos en flujos de edicion de imagen.
- Pipelines de vision por computador en el navegador: gracias a la exportacion ONNX y transformers.js, puede ejecutarse en cliente para aplicaciones web de recorte de imagenes.
- Analisis de imagenes de satelite o drones: segmentacion de objetivos camuflados en entornos naturales con resolucion alta.
- Investigacion en segmentacion dicotomica: como checkpoint de referencia para comparar metodos de COD y DIS en experimentos academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (mayor es mejor excepto MAE):

| Test set | S-measure | weighted F | mean F | mean E | max E | MAE |
|---|---|---|---|---|---|---|
| TE-CAMO | 0.925 | 0.909 | 0.916 | 0.963 | 0.971 | 0.024 |
| TE-COD10K | 0.934 | 0.901 | 0.906 | 0.970 | 0.978 | 0.012 |
| NC4K | 0.928 | 0.908 | 0.918 | 0.959 | 0.967 | 0.020 |
| CHAMELEON | 0.938 | 0.913 | 0.918 | 0.970 | 0.980 | 0.016 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 312 millones de parametros, la inferencia en fp32 requiere aproximadamente 1,25 GB de pesos, mas memoria para activaciones segun la resolucion de entrada.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer como RTX 3090, RTX 4090 o superiores, y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para resoluciones moderadas.
- Opciones de despliegue: transformers (Python), ONNX Runtime, transformers.js (navegador), ComfyUI (soporte nativo desde v0.48.0).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia de categoria, BiRefNet-V2-COD compite con otros checkpoints de la familia BiRefNet y con modelos de segmentacion dicotomica como IS-Net o U2-Net, pero no se han incluido metricas de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado en datasets de camuflaje (COD10K, CAMO), puede tener sesgo hacia categorias de objetos presentes en esos conjuntos (animales, humanos).
- Riesgo de alucinacion: en segmentacion, el riesgo se traduce en mascaras erroneas o incompletas en escenas con objetos no camuflados o con fondos muy complejos.
- Limitaciones de contexto o idioma: no aplica (modelo visual); no se especifica resolucion maxima de entrada.
- Restricciones de licencia: el modelo es MIT, pero los datasets de evaluacion tienen licencias restrictivas (CAMO: CC BY-NC-SA 4.0; COD10K: solo uso no comercial), lo que afecta a la reutilizacion de datos, no al modelo.
- Caveats para produccion: verificar el rendimiento en el dominio concreto antes de desplegar; el modelo esta especializado en camuflaje y puede no generalizar bien a segmentacion generica.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- Demo online: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentacion ComfyUI: https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- DINOv3: https://github.com/facebookresearch/dinov3
- Dataset COD10K: https://github.com/DengPingFan/SINet
- Dataset CAMO: https://sites.google.com/view/ltnghia/research/camo
- Dataset NC4K: https://github.com/JingZhang617/COD-Rank-Localize-and-Segment
- Dataset CHAMELEON: https://www.polsl.pl/rau6/chameleon-database-animal-camouflage-analysis/
- Paper CAMO (CVIU 2019): https://arxiv.org/abs/2105.09451
- Paper COD10K (CVPR 2020): https://openaccess.thecvf.com/content_CVPR_2020/html/Fan_Camouflaged_Object_Detection_CVPR_2020_paper.html
- Paper NC4K (CVPR 2021): https://arxiv.org/abs/2103.04011
