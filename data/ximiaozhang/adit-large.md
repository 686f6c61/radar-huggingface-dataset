# XimiaoZhang/ADiT-Large

## Resumen

ADiT-Large es un backbone Transformer ligero desarrollado por XimiaoZhang para deteccion de anomalias visuales (visual anomaly detection). Con solo 9,68 millones de parametros, proporciona caracteristicas globales de imagen (CLS token) y caracteristicas densas por parche (patch tokens) que sirven como entrada a cabezas de deteccion de anomalias downstream. Forma parte de una familia de tres tamanos (Small, Base y Large) y se distribuye bajo licencia Apache-2.0.

El modelo resuelve el problema de la deteccion de anomalias industriales y visuales, donde el objetivo es identificar regiones o imagenes que se desvian de la distribucion normal de un conjunto de entrenamiento. A diferencia de los ViT de proposito general, ADiT se destila especificamente para esta tarea, lo que permite obtener representaciones mas utiles para deteccion con un coste computacional muy reducido (9,68M de parametros frente a los cientos de millones de un ViT convencional).

La relevancia actual radica en su eficiencia: el modelo procesa imagenes de 512x512 con patch size de 16, generando 1024 patch tokens de 256 canales, y reporta un I-AUC de 99,3 en MVTec-AD con deteccion multi-clase basada en recuperacion. Su tamano reducido lo hace desplegable en hardware modesto, lo que resulta atractivo para inspeccion industrial en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ligero (ADiT, destilado para deteccion de anomalias) |
| Parametros totales | 9.691.408 (9,68M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 512x512 con patch 16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo es de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, model_with_heads.safetensors) |
| Canales de caracteristicas | 256 |
| Tamano de parche | 16 |
| Resolucion de entrada | 512x512 |
| Tamano del repo | 0,1 GB |
| Libreria | pytorch |

## Arquitectura y entrenamiento

ADiT-Large es un Transformer de vision ligero disenado como backbone para extraccion de caracteristicas en deteccion de anomalias. La arquitectura sigue el esquema de un ViT con patch embedding de tamano 16, 256 canales de caracteristicas y 12 capas (las capas intermedias 2, 5, 8 y 11 se exponen para extraccion de mapas de caracteristicas). El modelo produce un token CLS global de 256 dimensiones y 1024 patch tokens (para entrada 512x512) de 256 dimensiones cada uno.

El entrenamiento se basa en destilacion de anomalias (anomaly distillation), segun el paper "Anomaly-Distilled Lightweight Transformers for Visual Anomaly Detection". No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo de vision de este tipo). El modelo se distribuye con dos checkpoints: uno solo con el backbone y otro con el backbone mas las cabezas de proyeccion para fine-tuning continuado. Los pesos no incluyen estado de optimizador ni scheduler.

## Capacidades

- Extraccion de caracteristicas globales de imagen mediante el token CLS (vector de 256 dimensiones).
- Extraccion de caracteristicas densas por parche (1024 tokens de 256 dimensiones para entrada 512x512).
- Extraccion de mapas de caracteristicas de capas intermedias (capas 2, 5, 8 y 11) con reshape espacial y token CLS opcional.
- Soporte para deteccion de anomalias visuales downstream mediante cabezas de proyeccion incluidas en el checkpoint `model_with_heads.safetensors`.
- Fine-tuning personalizado sobre el backbone con cabezas restauradas mediante el script `restore_training_checkpoint.py`.
- No dispone de generacion de texto, tool calling, capacidades de agente ni modo thinking (es un modelo puramente de vision).
- Capacidades multilingues no aplicables; el modelo procesa imagenes, no texto.

## Casos de uso

- Inspeccion industrial automatizada: el modelo extrae caracteristicas densas por parche que alimentan un detector de anomalias para identificar defectos en lineas de fabricacion (arañazos, grietas, manchas) sobre imagenes de 512x512, con la ventaja de sus 9,68M de parametros para despliegue en edge.
- Control de calidad en sectores como textil, electronica o automocion: usando las caracteristicas de capas intermedias (2, 5, 8, 11) se construyen mapas de anomalia multi-escala que localizan defectos a distintas resoluciones.
- Deteccion multi-clase con recuperacion: el modelo reporta I-AUC de 99,3 en MVTec-AD con deteccion multi-clase basada en recuperacion, lo que permite cubrir varias categorias de producto con un unico backbone.
- Preentrenamiento para fine-tuning en dominios especificos: partiendo de `model_with_heads.safetensors` y del script de restauracion, se puede adaptar el modelo a un dataset propio de anomalias con pocas imagenes por clase.
- Investigacion en deteccion de anomalias: su tamano reducido y su arquitectura destilada lo hacen util como baseline reproducible en experimentos academicos, con pesos publicos y codigo en GitHub.
- Despliegue en entornos con recursos limitados: al ocupar 0,1 GB y requerir poca VRAM, puede ejecutarse en GPUs de consumo o incluso en CPU para inferencia por lotes pequenos.
- Extraccion de features para tareas de vision general: el pipeline `image-feature-extraction` permite usar el modelo como extractor de representaciones para clasificacion, segmentacion o clustering de imagenes.

## Benchmarks y rendimiento

Resultados reportados en la model card para MVTec-AD con deteccion multi-clase basada en recuperacion:

| Metrica | Valor |
|---|---|
| I-AUC | 99,3 |
| P-AP | 75,8 |
| PRO | 96,6 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un modelo de vision).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 9,68M de parametros en precision FP32 los pesos ocupan aproximadamente 39 MB, y el repo completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 estan sobredimensionadas para este modelo. Una GPU de consumo basica o incluso CPU es viable.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (el modelo se carga con `get_model("adit/adit_large")` del repo cnulab/ADiT y `safetensors`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADiT-Large | 9,68M | 512x512, patch 16 | Deteccion de anomalias visuales | Apache-2.0 | Hugging Face |
| ADiT-Base | no disponible | 512x512, patch 16 | Deteccion de anomalias visuales | Apache-2.0 | Hugging Face |
| ADiT-Small | no disponible | 512x512, patch 16 | Deteccion de anomalias visuales | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de ADiT-Base ni ADiT-Small para comparar dentro de la familia, ni de modelos alternativos de deteccion de anomalias (como PatchCore, EfficientAD o Dinomaly) con los que contrastar metricas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en vision; no procesa texto ni soporta generacion, tool calling ni agentes.
- Los resultados de benchmarks (I-AUC 99,3, P-AP 75,8, PRO 96,6) corresponden a MVTec-AD con deteccion multi-clase basada en recuperacion; no se garantiza el mismo rendimiento en otros datasets o dominios.
- No se documentan sesgos conocidos ni riesgos de alucinacion en la informacion disponible; al ser un extractor de caracteristicas, el riesgo de alucinacion no aplica del mismo modo que en modelos generativos.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que es el README del proyecto fuente el que declara dicha licencia; conviene verificar los terminos del repositorio cnulab/ADiT antes de un despliegue comercial.
- El checkpoint `model_with_heads.safetensors` no incluye estado de optimizador ni scheduler, por lo que el fine-tuning debe configurarse desde cero en ese aspecto.
- El idioma declarado es en, aunque al ser un modelo de vision esta etiqueta es meramente informativa.
- El modelo tiene muy pocas descargas (48) y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre latencia/throughput medidos.

## Enlaces

- Hugging Face: https://huggingface.co/XimiaoZhang/ADiT-Large
- Modelo ADiT-Small: https://huggingface.co/XimiaoZhang/ADiT-Small
- Modelo ADiT-Base: https://huggingface.co/XimiaoZhang/ADiT-Base
- Paper (arXiv): https://arxiv.org/abs/2612.12232
- Paper adicional referenciado en tags (arXiv): https://arxiv.org/abs/2508.12931
- Codigo fuente: https://github.com/cnulab/ADiT
