# XimiaoZhang/ADiT-Base

## Resumen

ADiT-Base es un backbone Transformer ligero disenado especificamente para deteccion visual de anomalias (visual anomaly detection, VAD). Lo desarrolla XimiaoZhang y forma parte de la familia ADiT (Anomaly-Distilled Lightweight Transformers), que incluye las variantes Small, Base y Large. El modelo resuelve el problema de extraer caracteristicas visuales utiles para tareas de inspeccion industrial y control de calidad, proporcionando tanto un vector global de imagen (CLS token) como mapas densos de caracteristicas por parche.

Con solo 5,49 millones de parametros, ADiT-Base se posiciona como una alternativa extremadamente compacta frente a backbones de vision de proposito general como ViT o DINOv2, que manejan ordenes de magnitud mas de parametros. La clave esta en la destilacion orientada a anomalias: el modelo se entrena para que sus representaciones sean especialmente sensibles a desviaciones respecto a la distribucion normal de imagenes industriales. Emplea parches de 16x16 pixeles y produce caracteristicas de 192 canales.

La relevancia actual del modelo radica en su eficiencia: al ser tan pequeno, puede desplegarse en entornos con recursos limitados (GPU de gama media, incluso CPU para inferencia por lotes) manteniendo resultados competitivos en MVTec-AD, el benchmark de referencia en deteccion de anomalias. Esta publicado bajo licencia Apache-2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) ligero con destilacion para anomalias |
| Parametros totales | 5.499.088 (5,49 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada 512x512 px, 1024 parches) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo procesa imagenes, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, model_with_heads.safetensors) |

## Arquitectura y entrenamiento

ADiT-Base es un Vision Transformer de arquitectura compacta con 192 canales de caracteristicas y tamano de parche de 16x16 pixeles. Dada una imagen de 512x512, genera 1024 tokens de parche mas un token CLS global. El modelo expone dos salidas principales: `x_norm_clstoken` (vector global de 192 dimensiones) y `x_norm_patchtokens` (mapa denso de 1024x192), ademas de acceso a capas intermedias (por ejemplo, capas 2, 5, 8 y 11) mediante `get_intermediate_layers`, lo que permite construir piramides de caracteristicas multi-escala para deteccion fina de anomalias.

El entrenamiento se basa en destilacion de conocimiento orientada a anomalias (anomaly-distilled), segun el paper "Anomaly-Distilled Lightweight Transformers for Visual Anomaly Detection". El objetivo es que un modelo pequeno aprenda representaciones de un modelo profesor de mayor capacidad, pero sesgadas hacia la discriminacion de patrones normales frente a anomalos. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo de vision de este tipo). El repositorio incluye `model_with_heads.safetensors` con cabezas de proyeccion para fine-tuning continuado, y un script `restore_training_checkpoint.py` para restaurar el formato anidado que espera el codigo de entrenamiento original.

## Capacidades

- Extraccion de caracteristicas visuales globales: token CLS de 192 dimensiones por imagen.
- Extraccion de caracteristicas densas por parche: 1024 tokens de 192 dimensiones para imagenes de 512x512.
- Acceso a caracteristicas de capas intermedias para deteccion multi-escala.
- Deteccion visual de anomalias mediante retrieval multi-clase (metodo reportado en la model card).
- Fine-tuning con cabezas de proyeccion incluidas en `model_with_heads.safetensors`.
- Procesamiento de imagenes RGB con normalizacion ImageNet estandar.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un extractor de caracteristicas visuales.
- Capacidades multilingues: no aplica (modelo de vision).

## Casos de uso

- Inspeccion industrial automatizada: el modelo extrae caracteristicas densas por parche que permiten localizar defectos (rayones, grietas, manchas) en lineas de fabricacion, comparando cada parche contra la distribucion de parches normales aprendida. Su tamano reducido permite desplegarlo en la propia planta con hardware modesto.
- Control de calidad en fabricacion electronica: deteccion de soldaduras frias, componentes desplazados o pines doblados en placas PCB, usando el mapa de caracteristicas de 1024 parches para senalar la region exacta del defecto.
- Deteccion de anomalias en textiles: identificacion de irregularidades en tejidos (hilos rotos, manchas de tinte) mediante retrieval multi-clase, con la ventaja de que el modelo no requiere reentrenamiento por cada nuevo tipo de tela si se dispone de ejemplos normales.
- Monitorizacion visual en agricultura: deteccion de frutas danadas o enfermedades foliares comparando las caracteristicas de cada parche con las de cultivos sanos, aprovechando la capacidad de capas intermedias para capturar texturas finas.
- Preprocesado para pipelines de segmentacion: usar `x_norm_patchtokens` como entrada a cabezas de segmentacion ligeras (U-Net, decoders lineales) para generar mascaras de defectos, gracias a la API `get_intermediate_layers` que facilita la construccion de piramides multi-escala.
- Investigacion en deteccion de anomalias: servir como backbone de referencia rapido de entrenar y evaluar en MVTec-AD y otros benchmarks (VisA, BTAD), con solo 5,49 M de parametros que permiten iterar experimentos en una sola GPU consumer.
- Despliegue en dispositivos edge: al pesar aproximadamente 22 MB en FP32, el modelo cabe en memoria de sistemas embebidos con GPU integrada o incluso CPU, habilitando inspeccion en camaras inteligentes o drones.

## Benchmarks y rendimiento

Resultados reportados en la model card para MVTec-AD con deteccion multi-clase basada en retrieval:

| Metrica | ADiT-Base |
|---|---|
| I-AUC | 99,2 |
| P-AP | 74,6 |
| PRO | 96,2 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (ViT, DINOv2, PatchCore, EfficientAD) ni metricas en otros benchmarks como VisA o BTAD.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (5,49 M de parametros equivalen a unos 22 MB de pesos; el consumo dominante es el de las activaciones para imagenes de 512x512, aproximadamente 1024 tokens de 192 dimensiones por capa).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para GPUs de datacenter.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3050 y similares; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch nativo (script `extract_features.py` incluido), exportacion a TorchScript u ONNX no documentada pero factible; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos en el mismo benchmark, por lo que la comparacion cuantitativa no esta disponible. Cualitativamente:

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| ADiT-Base | 5,49 M | ViT ligero destilado para VAD | Apache-2.0 | Hugging Face |
| ADiT-Small | no disponible | ViT ligero para VAD | Apache-2.0 | Hugging Face (XimiaoZhang/ADiT-Small) |
| ADiT-Large | no disponible | ViT ligero para VAD | Apache-2.0 | Hugging Face (XimiaoZhang/ADiT-Large) |
| DINOv2 (ViT-S) | aprox. 22 M | ViT auto-supervisado general | Apache-2.0 (variantes) | Hugging Face |
| PatchCore (ResNet-50) | aprox. 25 M | CNN + memoria de parches | Apache-2.0 (backbone) | Repositorio oficial |

Los datos de rendimiento de DINOv2 y PatchCore en MVTec-AD no estan incluidos en la informacion disponible; se recomienda consultar sus respectivas publicaciones para una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto, no soporta instrucciones en lenguaje natural ni razonamiento; cualquier uso como modelo conversacional es invalido.
- Entrenado y evaluado principalmente en dominios industriales (MVTec-AD); su rendimiento en imagenes naturales, medicas o de otro tipo no esta documentado y podria degradarse.
- La deteccion reportada (I-AUC 99,2) corresponde a un protocolo especifico de retrieval multi-clase; los resultados pueden variar con otros pipelines de evaluacion.
- Riesgo de falsos positivos/negativos en produccion si la distribucion de imagenes normales en el entorno real difiere de la de entrenamiento; se recomienda validacion con datos propios.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de vision industrial, podria estar sesgado hacia texturas y condiciones de iluminacion tipicas de los datasets de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero la model card indica que la licencia se declara en el README del proyecto fuente; conviene verificar la cadena de licencias del repositorio cnulab/ADiT.
- No hay variantes cuantizadas publicadas (GGUF, ONNX, TensorRT); el despliegue requiere convertir los pesos manualmente si se necesita optimizacion.
- El repo tiene muy pocas descargas (59) y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- Los archivos de `model_with_heads.safetensors` contienen solo pesos, no estado de optimizador ni scheduler; el fine-tuning debe configurarse desde cero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XimiaoZhang/ADiT-Base
- Variante Small: https://huggingface.co/XimiaoZhang/ADiT-Small
- Variante Large: https://huggingface.co/XimiaoZhang/ADiT-Large
- Paper (arXiv 2612.12232): https://arxiv.org/abs/2612.12232
- Paper adicional referenciado (arXiv 2508.12931): https://arxiv.org/abs/2508.12931
- Codigo fuente: https://github.com/cnulab/ADiT
