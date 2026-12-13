# RhizomeResearch/dinov2-vitg14-reg

## Resumen

DINOv2 con registros (variante gigante, patch 14) es un Vision Transformer entrenado con auto-supervision por destilacion (self-distillation) sobre 142 millones de imagenes curadas. Lo desarrolla Meta AI (Facebook Research) y se publico originalmente en 2023. El modelo no genera texto ni responde a instrucciones: produce representaciones visuales densas de proposito general que funcionan congeladas para clasificacion, recuperacion (retrieval), segmentacion y estimacion de profundidad. Esta ficha describe la conversion `RhizomeResearch/dinov2-vitg14-reg`, una redistribucion de los pesos oficiales en el formato JAX/Equinox de la libreria Meristax.

El checkpoint corresponde a `facebook/dinov2-with-registers-giant`: 1.136.486.912 parametros, parche de 14x14 y los tokens de registro introducidos en *Vision Transformers Need Registers*, que eliminan los artefactos de alta norma en los mapas de caracteristicas y mejoran la calidad de las representaciones densas. Es relevante para quien necesite un extractor de caracteristicas visuales robusto, sin fine-tuning, dentro de un stack JAX, y quiera evitar la conversion manual desde PyTorch.

La relevancia practica de esta publicacion es la interoperabilidad: Meristax ofrece los pesos en safetensors con verificacion SHA-256, carga directa en precision o dispositivo alternativos y una API de un solo ejemplo (sin lote) que se vectoriza con `jax.vmap`. La licencia se mantiene en Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con tokens de registro, patch 14x14 |
| Parametros totales | 1.136.486.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada configurable) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cargar en otra precision con `dtype=`) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada de DINOv2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

Se trata de un transformer de vision puro (sin decodificador ni cabezal generativo). El entrenamiento es auto-supervisado por destilacion: un teacher y un student procesan vistas aumentadas de la misma imagen y se alinean las distribuciones de caracteristicas, combinando objetivos de imagen y de parche. DINOv2 se entreno sobre 142 millones de imagenes curadas (LVD-142M, segun el paper original) y produce caracteristicas que generalizan sin ajuste fino. La variante `_reg` anade tokens de registro aprendidos que absorben la alta norma que de otro modo se concentra en ciertos parches, lo que limpia los mapas de atencion y de caracteristicas.

En esta publicacion concreta no hay reentrenamiento: los pesos se convirtieron al layout de parametros JAX/Equinox de Meristax y se almacenaron como safetensors. La conversion parte de un archivo Equimo 0.2.3 (`poiretclement/equimo`) con SHA-256 `b02f261d26ba9bcbb33df02413c29f8bee803e859427c21141bde45de9a9e321`. La carga construye el modelo sin asignar pesos aleatorios primero y verifica cada fichero descargado contra su digest SHA-256. El `config.json` registra los argumentos del constructor y la procedencia del checkpoint.

## Capacidades

- Extraccion de caracteristicas visuales de proposito general (embedding global por imagen y mapas de parche).
- Clasificacion con cabezal lineal entrenado encima de caracteristicas congeladas.
- Recuperacion de imagenes (image retrieval) por similitud de embeddings.
- Segmentacion densa a partir de los mapas de parche.
- Estimacion de profundidad (depth estimation) con cabezales ligeros.
- Robustez a distintos dominios visuales gracias al entrenamiento auto-supervisado a gran escala.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision sin interfaz de lenguaje.
- No tiene capacidades multilingues, de audio ni modo de pensamiento.

## Casos de uso

- Busqueda visual en catalogos: indexar embeddings globales de producto y recuperar por similitud vectorial; el modelo funciona congelado, sin entrenamiento adicional, y la variante con registros ofrece mapas mas limpios para coincidencias finas.
- Moderacion y deduplicacion de imagenes: calcular embeddings y detectar near-duplicates o contenido similar mediante distancia coseno, aprovechando la robustez de las caracteristicas auto-supervisadas.
- Segmentacion semantica en pipelines de vision industrial: usar los mapas de parche como entrada a un cabezal ligero para delimitar defectos u objetos, con la ventaja de que los registros reducen artefactos de alta norma en las activaciones.
- Estimacion de profundidad monocular: conectar un decodificador ligero sobre las caracteristicas densas para tareas de robotica o conduccion asistida en prototipos.
- Preetiquetado y active learning: generar embeddings para agrupar imagenes no etiquetadas y seleccionar muestras informativas antes del etiquetado humano.
- Clasificacion de imagenes medicas o cientificas con pocos datos: entrenar solo un cabezal lineal sobre caracteristicas congeladas reduce el coste de anotacion frente al ajuste completo.
- Sistemas multimodales: servir como torre visual en arquitecturas vision-lenguaje que requieran un extractor JAX nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de accuracy, mIoU ni metricas de retrieval para esta conversion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 4,55 GB (segun la model card); con activaciones y un lote moderado, se recomienda al menos 8-12 GB de VRAM en fp32 y menos en bf16/fp16.
- GPU recomendadas: A100, H100 o L40S para throughput alto; tambien funciona en GPUs de consumo con suficiente memoria.
- GPUs de consumo: cabe en RTX 3090, RTX 4090 y, con precision reducida, en tarjetas de 8-12 GB para lotes pequenos.
- Opciones de despliegue: la libreria nativa es Meristax (JAX/Equinox); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2-vitg14-reg (esta ficha) | 1.136.486.912 | ViT con registros | vision, patch 14 | Apache 2.0 | Hugging Face (Meristax) |
| facebook/dinov2-with-registers-giant | no disponible en la informacion | ViT con registros | vision, patch 14 | Apache 2.0 | Hugging Face (PyTorch) |
| DINOv2 sin registros (variante giant) | no disponible en la informacion | ViT | vision, patch 14 | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | no disponible en la informacion | ViT + texto | vision-lenguaje | no disponible en la informacion | Hugging Face |

La comparacion con alternativas de la misma categoria queda limitada a los datos disponibles; no se aportan metricas comparativas porque la model card no las incluye.

## Limitaciones y advertencias

- Modelo exclusivamente visual: no procesa texto, audio ni instrucciones; no debe presentarse como asistente conversacional.
- Riesgo de sesgo heredado del dataset de entrenamiento (LVD-142M); no se documenta una auditoria de sesgos en esta publicacion.
- No hay metricas de rendimiento ni validacion independiente publicadas para esta conversion.
- La licencia Apache 2.0 proviene del proyecto DINOv2 y puede cambiar en origen; conviene revisar la version vigente antes de uso comercial.
- Esta es una conversion independiente, no una release oficial de Meta AI; no implica respaldo de los autores originales.
- El modelo toma un ejemplo no batcheado; es necesario vectorizar con `jax.vmap` para procesar lotes, lo que afecta al diseno del pipeline.
- No se documentan cuantizaciones soportadas; el despliegue en precision reducida depende de `dtype=` en la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitg14-reg
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-giant
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
