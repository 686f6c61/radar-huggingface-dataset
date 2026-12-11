# XimiaoZhang/ADiT-Small

## Resumen

ADiT-Small es un backbone Transformer ligero disenado especificamente para deteccion de anomalias visuales (visual anomaly detection, VAD). Lo desarrolla XimiaoZhang y forma parte de la familia ADiT (Anomaly-Distilled Lightweight Transformers), que incluye las variantes Small, Base y Large. El modelo no es un modelo generativo ni un LLM: es un extractor de caracteristicas visuales que produce un vector global (CLS token) y un mapa denso de parches (patch tokens) que sirven como entrada a cabezas de deteccion de anomalias aguas abajo.

Con solo 3,12 millones de parametros y 144 canales de caracteristica, ADiT-Small esta pensado para escenarios de inspeccion industrial donde el coste computacional y el despliegue en hardware modesto son criticos. La innovacion central es la "destilacion de anomalias": el backbone se entrena para que sus representaciones sean especialmente sensibles a patrones anomalos, en lugar de limitarse a una tarea generica de clasificacion.

La relevancia actual radica en que la deteccion de anomalias visuales es un problema central en control de calidad industrial, y la mayoria de enfoques dependen de backbones pesados (ViT-B, ResNet-50) o de modelos fundacionales de vision. ADiT-Small demuestra que un transformer de 3M de parametros puede alcanzar resultados competitivos en MVTec-AD cuando se disena y entrena especificamente para la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) ligero con destilacion de anomalias |
| Parametros totales | 3.128.988 (3,12M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija a 512x512 en el ejemplo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (etiqueta de idioma; el modelo procesa imagenes, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, model_with_heads.safetensors) |
| Canales de caracteristica | 144 |
| Tamano de parche | 16 |
| Entrada de ejemplo | 512x512 RGB, normalizacion ImageNet |
| Salida | CLS token [1, 144] y patch tokens [1, 1024, 144] |

## Arquitectura y entrenamiento

ADiT-Small es un Vision Transformer ligero con patch size de 16 y 144 canales de caracteristica. Procesa imagenes de 512x512, lo que produce 1024 parches (32x32) y, por tanto, un tensor de patch tokens de forma [1, 1024, 144]. El modelo expone `forward_features` para obtener el token CLS global y los tokens de parche, asi como `get_intermediate_layers` para extraer caracteristicas de capas intermedias (el ejemplo usa las capas 2, 5, 8 y 11), lo que permite construir mapas de caracteristicas multinivel utiles para localizacion de anomalias.

El entrenamiento se basa en el concepto de "destilacion de anomalias" descrito en el paper "Anomaly-Distilled Lightweight Transformers for Visual Anomaly Detection". La idea es que un backbone ligero aprenda representaciones alineadas con la nocion de normalidad/anomalia, probablemente mediante un profesor de mayor capacidad, de modo que las caracteristicas extraidas sean discriminativas para la tarea VAD sin necesidad de un modelo grande en inferencia. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO (no aplicable a un modelo de vision de este tipo). El repositorio incluye `model_with_heads.safetensors` con las cabezas de proyeccion para continuar el entrenamiento, y un script `restore_training_checkpoint.py` para restaurar el formato anidado que espera el codigo de entrenamiento original.

## Capacidades

- Extraccion de caracteristicas visuales globales: produce un vector CLS de 144 dimensiones por imagen.
- Extraccion de caracteristicas densas por parche: genera un mapa de 1024 tokens de 144 dimensiones, adecuado para localizacion pixel-level de anomalias.
- Extraccion de caracteristicas de capas intermedias: `get_intermediate_layers` permite obtener mapas multinivel (capas 2, 5, 8, 11 en el ejemplo) con token CLS opcional.
- Deteccion de anomalias visuales: disenado para tareas de inspeccion (defectos, imperfecciones) mediante cabezas de deteccion aguas abajo.
- Fine-tuning personalizado: soporta continuar el entrenamiento partiendo de `model_with_heads.safetensors`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente visual de extraccion de caracteristicas.
- Capacidades multilingues: no aplica (no procesa texto).

## Casos de uso

- Inspeccion de calidad industrial en lineas de produccion: el modelo extrae mapas de parches de 1024 tokens que, combinados con una cabeza de deteccion, permiten localizar defectos superficiales en piezas fabricadas. Su tamano de 3,12M permite ejecutarlo en GPUs industriales de gama baja o incluso en CPU con latencia aceptable.
- Deteccion de anomalias en imagenes medicas: las caracteristicas densas por parche permiten identificar regiones anomalas en radiografias o imagenes de tejido, usando el backbone como extractor y entrenando una cabeza especifica sobre el dataset medico.
- Control de calidad en industria textil: deteccion de manchas, roturas o defectos de tejido mediante comparacion de caracteristicas de parche contra una distribucion de normalidad aprendida.
- Monitorizacion visual de infraestructuras: deteccion de corrosion, grietas o desgaste en imagenes de inspeccion, aprovechando la extraccion multinivel de capas intermedias para capturar anomalias a distintas escalas.
- Preprocesado en pipelines de vision: uso como extractor de caracteristicas ligero en sistemas de retrieval o clasificacion donde se necesita un backbone rapido y de bajo coste, sustituyendo a ViT-B o ResNet-50.
- Investigacion en VAD: el modelo sirve como baseline ligero y reproducible (pesos en safetensors, codigo en GitHub, licencia Apache-2.0) para comparar metodos de deteccion de anomalias con un coste computacional minimo.
- Despliegue en dispositivos edge: con 3,12M de parametros, es viable en hardware embebido con aceleracion (Jetson, NPUs) para inspeccion en el borde sin enviar imagenes a la nube.

## Benchmarks y rendimiento

Resultados reportados en la model card para MVTec-AD usando deteccion multi-clase basada en retrieval:

| Metrica | Valor |
|---|---|
| I-AUC | 98,9 |
| P-AP | 74,1 |
| PRO | 96,2 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, etc. no aplican; no hay tabla comparativa de VAD con otros backbones).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 3,12M de parametros en fp32, los pesos ocupan aproximadamente 12,5 MB; en fp16, unos 6,3 MB. La memoria dominante es la de las activaciones para una imagen de 512x512 (1024 parches x 144 canales), del orden de decenas de MB.
- GPU recomendadas: cualquier GPU moderna es suficiente. Se puede ejecutar en RTX 3060, RTX 4090, A100, H100 sin problema; el modelo no aprovecha la capacidad de GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo (requiere el codigo del repositorio cnulab/ADiT para `get_model`), exportacion a TorchScript/ONNX no documentada en la informacion disponible. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables (otros backbones ligeros para VAD como EfficientAD, PatchCore con backbones reducidos, o variantes de ViT-S pequenas). La model card solo reporta los resultados propios en MVTec-AD sin tabla comparativa. Por tanto, la comparativa cuantitativa se indica como no disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ADiT-Small | 3,12M | imagen 512x512 | Apache-2.0 | Hugging Face + GitHub |
| ADiT-Base | no disponible | no disponible | Apache-2.0 | Hugging Face |
| ADiT-Large | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo ni un LLM: no genera texto, no soporta tool calling, agentes ni razonamiento. Cualquier uso en esos escenarios es inadecuado.
- Entrada de imagen fija en el ejemplo a 512x512; no se documenta soporte para resoluciones arbitrarias ni para video.
- Los resultados de MVTec-AD (I-AUC 98,9) corresponden a deteccion multi-clase basada en retrieval y dependen del pipeline de deteccion aguas abajo; no son directamente comparables con resultados single-class de otros metodos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir falsos positivos/negativos en deteccion de anomalias segun la cabeza y el umbral elegidos; requiere calibracion por dominio.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse para VAD industrial, puede generalizar mal a dominios visuales muy distintos (imagenes naturales, medicas) sin fine-tuning.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card indica que la licencia la declara el README del proyecto fuente; conviene verificar el repositorio GitHub para evitar ambiguedades.
- El repositorio tiene 0.0 GB de tamano reportado y solo 52 descargas, lo que sugiere un modelo reciente y poco validado por la comunidad; no hay evidencia de uso en produccion.
- Requiere clonar el repositorio cnulab/ADiT y usar su funcion `get_model("adit/adit_small")`; no es un modelo autonomo cargable solo con transformers.
- Los archivos `model_with_heads.safetensors` contienen solo pesos, no estado de optimizador ni scheduler; para reanudar entrenamiento hay que restaurar el checkpoint con el script provisto.

## Enlaces

- Hugging Face: https://huggingface.co/XimiaoZhang/ADiT-Small
- Variante Base: https://huggingface.co/XimiaoZhang/ADiT-Base
- Variante Large: https://huggingface.co/XimiaoZhang/ADiT-Large
- Paper (arXiv): https://arxiv.org/abs/2612.12232
- Paper adicional referenciado en tags (arXiv): https://arxiv.org/abs/2508.12931
- Codigo: https://github.com/cnulab/ADiT
