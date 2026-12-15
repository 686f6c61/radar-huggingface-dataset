# ZhengPeng7/BiRefNet-V2-HRSOD

## Resumen

BiRefNet-V2-HRSOD es un modelo de segmentación de imágenes especializado en detección de objetos salientes de alta resolución (HRSOD), desarrollado por ZhengPeng7 como uno de los checkpoints de la familia BiRefNet-V2. Emplea un backbone DINOv3-L (ViT-Large con parches de 16x16) y está diseñado para tareas de eliminación de fondo, generación de máscaras, segmentación dicotómica de imágenes (DIS), detección de objetos camuflados (COD) y detección de objetos salientes (SOD).

El modelo resuelve el problema de segmentar objetos prominentes en imágenes de alta resolución (hasta 4K), un caso donde los modelos de segmentación convencionales pierden detalle fino. Con 312 millones de parámetros y un repositorio de 3,2 GB, se distribuye en formatos safetensors y ONNX, con soporte para transformers.js, lo que permite su despliegue tanto en servidor como en navegador.

Su relevancia actual radica en que forma parte de la línea BiRefNet-V2, que reformula la referencia bilateral para segmentación dicotómica de alta resolución, y en que ofrece métricas de vanguardia en conjuntos de test como DAVIS-S (S-measure 0,979) y TE-HRSOD (S-measure 0,968). La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 con backbone DINOv3-L (ViT-Large, patch 16) |
| Parametros totales | 312.370.807 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2-HRSOD se basa en la arquitectura BiRefNet-V2, que reformula el mecanismo de referencia bilateral para segmentación dicotómica de alta resolución. El backbone es DINOv3-L (ViT-Large con parches de 16x16, identificado como `timm/vit_large_patch16_dinov3.lvd1689m`), un vision transformer preentrenado con autosupervisión. La cabeza de segmentación produce máscaras binarias de alta resolución.

El entrenamiento se realizó sobre los conjuntos DUTS-TR, HRSOD-TR y UHRSD-TR durante 20 épocas, siguiendo el schedule de `scripts/train.sh` del repositorio de código. El checkpoint corresponde a la fila `sota_hrsod_canonical_dhu_1--epoch_16` de los logs de evaluación. No se dispone de información sobre el número total de tokens, composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de segmentación).

## Capacidades

- Segmentación de imágenes de alta resolución (hasta 4K) con detección de objetos salientes.
- Eliminación de fondo (background removal) y generación de máscaras binarias.
- Segmentación dicotómica de imágenes (DIS): separación primer plano/fondo.
- Detección de objetos camuflados (COD).
- Detección de objetos salientes (SOD) en imágenes naturales.
- Soporte de inferencia vía transformers, ONNX y transformers.js (ejecución en navegador).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente visual.

## Casos de uso

- Eliminación de fondo en producción fotográfica: el modelo genera máscaras precisas en imágenes de alta resolución (hasta 4K), adecuado para pipelines de e-commerce y edición automatizada donde se requiere conservar detalles finos del sujeto.
- Segmentación de objetos en imágenes aéreas o de vigilancia: su entrenamiento en UHRSD-TR (imágenes 4K) lo hace apto para extraer objetos prominentes en escenas de gran resolución.
- Detección de objetos camuflados en aplicaciones de búsqueda y rescate: el modelo está entrenado para COD, útil en escenarios donde el sujeto se confunde con el fondo.
- Generación de máscaras para edición y composición: integrable en herramientas de diseño para aislar sujetos y aplicar efectos o reemplazos de fondo.
- Preprocesado para modelos de visión posteriores: la máscara generada puede alimentar pipelines de clasificación, detección o reconocimiento que requieran aislar el objeto principal.
- Despliegue en navegador mediante transformers.js: al distribuirse en ONNX, permite ejecutar la segmentación en cliente sin servidor, útil para aplicaciones web de privacidad.
- Automatización de recorte en catálogos: procesamiento por lotes de imágenes de producto para generar fondos transparentes con métricas de alta precisión (MAE de 0,00396 en DAVIS-S).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (mayor es mejor excepto MAE):

| Test set | S-measure | max F | mean E | MAE |
|---|---|---|---|---|
| DAVIS-S | 0,979 | 0,984 | 0,993 | 0,00396 |
| TE-HRSOD | 0,968 | 0,969 | 0,980 | 0,010 |
| TE-UHRSD | 0,960 | 0,967 | 0,973 | 0,015 |
| TE-DUTS | 0,950 | 0,949 | 0,969 | 0,016 |
| DUT-OMRON | 0,895 | 0,864 | 0,916 | 0,035 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 312 millones de parámetros en precisión completa (fp32) se requerirían aproximadamente 1,25 GB solo para pesos, más memoria para activaciones; en fp16 aproximadamente 0,62 GB.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090 o superiores, así como en A100/H100 para procesamiento por lotes.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de 312M de parámetros, aunque la información no lo confirma explícitamente.
- Opciones de despliegue: transformers (librería declarada), ONNX, transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia de la misma familia, la model card menciona que este checkpoint es uno de los de BiRefNet-V2, pero no se incluyen métricas de otros checkpoints ni de modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2-HRSOD | 312.370.807 | No aplica | S-measure 0,979 en DAVIS-S | MIT | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo de segmentación visual, puede heredar sesgos de los datasets de entrenamiento (DUTS-TR, HRSOD-TR, UHRSD-TR), cuya composición no se detalla.
- Riesgo de alucinación: no aplica en el sentido textual, pero puede producir máscaras incorrectas en escenas complejas; el rendimiento baja en DUT-OMRON (S-measure 0,895), indicando dificultad con fondos complejos y múltiples objetos.
- Limitaciones de contexto o idioma: no aplica (modelo visual sin componente textual). La resolución de entrada máxima no está especificada.
- Restricciones de licencia: el modelo tiene licencia MIT, que permite uso comercial. Sin embargo, los datasets de evaluación tienen licencias variables (algunos con "all rights reserved" o CC BY-NC 4.0 en su origen), lo que puede afectar a la redistribución de datos, no al modelo.
- Caveats para producción: el modelo requiere GPU para inferencia en alta resolución; el tamaño del repositorio (3,2 GB) implica costes de almacenamiento y descarga; las métricas son declaradas por el autor y no verificadas (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Repositorio de código: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2: https://arxiv.org/pdf/2611.11272
- DINOv3: https://github.com/facebookresearch/dinov3
- Dataset DUTS: https://saliencydetection.net/duts/
- Dataset HRSOD: https://github.com/yi94code/HRSOD
- Dataset UHRSD: https://github.com/iCVTEAM/PGNet
- Dataset DUT-OMRON: https://saliencydetection.net/dut-omron/
- Paper HRSOD (ICCV 2019): https://arxiv.org/abs/1908.07274
- Paper UHRSD (CVPR 2022): https://arxiv.org/abs/2204.05041
- Paper DUTS (CVPR 2017): https://openaccess.thecvf.com/content_cvpr_2017/html/Wang_Learning_to_Detect_CVPR_2017_paper.html
- Paper DUT-OMRON (CVPR 2013): https://openaccess.thecvf.com/content_cvpr_2013/html/Yang_Saliency_Detection_via_2013_CVPR_paper.html
