# RhizomeResearch/dinov3-vith16plus-pretrain-lvd1689m

## Resumen

DINOv3 ViT-H/16+ (LVD-1689M) es un codificador visual auto-supervisado desarrollado originalmente por Meta AI (Facebook Research) y convertido a JAX/Equinox por RhizomeResearch para su uso con la libreria Meristax. El modelo aplica el paradigma DINO (autodestilacion sin etiquetas) escalado a un Vision Transformer de aproximadamente 840 millones de parametros, entrenado sobre el dataset curado LVD-1689M de imagenes web. No es un modelo generativo: su proposito es producir representaciones densas de imagenes de alta calidad, utiles como backbone para tareas de vision por computador aguas abajo.

La relevancia de DINOv3 radica en su innovacion de "Gram anchoring", una tecnica que mantiene la nitidez de las caracteristicas densas a resoluciones altas, superando una de las limitaciones clasicas de los ViT auto-supervisados. El checkpoint aqui publicado es una conversion independiente, no oficial, de los pesos originales de Meta, empaquetada en safetensors con layout de parametros JAX/Equinox. El repositorio tiene 3,4 GB y esta pensado para investigadores que trabajan en el ecosistema JAX y necesitan extraer caracteristicas visuales sin salir de ese stack.

Este modelo concreto corresponde a la variante "plus" del ViT-H/16, con patch size de 16 y una dimension de embedding ampliada respecto al ViT-H estandar. Al ser una conversion de pesos, sus capacidades y limitaciones son las del modelo upstream de Meta; el valor anadido de esta publicacion es la disponibilidad en formato JAX/Equinox con verificacion SHA-256 de cada fichero descargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-H/16+) auto-supervisado, paradigma DINO |
| Parametros totales | 840.633.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (no comercial sin acuerdo; ver limitaciones) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con patch size de 16 y configuracion "plus" (dimension de embedding superior a la del ViT-H convencional), entrenado con el objetivo auto-supervisado DINO, que combina autodestilacion entre una red estudiante y una profesora con un termino de perdida de coherencia entre vistas aumentadas de la misma imagen. DINOv3 escala este paradigma a un modelo profesor de 7.000 millones de parametros y destila su conocimiento en una familia de backbones ViT y ConvNeXt mas pequenos, entre los que se encuentra este ViT-H/16+. El checkpoint LVD-1689M se entreno sobre un dataset curado de imagenes web (LVD-1689M); existe una variante hermana, SAT-493M, entrenada sobre imagenes de satelite.

La innovacion tecnica central de DINOv3 es el "Gram anchoring", un mecanismo de regularizacion que preserva la estructura de las caracteristicas densas a lo largo del entrenamiento y a resoluciones crecientes, evitando la degradacion que sufre la atencion en ViT de gran tamano. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF/DPO (no aplicable en un modelo auto-supervisado de vision). La conversion a Meristax se realizo desde un archivo Equimo 2.0.0-a1 del repositorio `poiretclement/equimo`, con verificacion SHA-256 del fichero origen.

## Capacidades

- Extraccion de caracteristicas visuales densas y globales de imagenes, apta para clasificacion, segmentacion y deteccion aguas abajo.
- Representaciones auto-supervisadas que generalizan bien con pocas etiquetas (few-shot y linear probing).
- Caracteristicas densas de alta resolucion gracias al Gram anchoring, utiles para tareas que requieren mapas de caracteristicas por pixel.
- No soporta tool calling, function calling ni agentes: es un backbone visual, no un modelo de lenguaje.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo "thinking", vision-audio ni otras capacidades multimodales mas alla de la vision.
- Integracion con el ecosistema JAX/Equinox mediante `meristax.from_pretrained` y `jax.vmap` para procesamiento por lotes.

## Casos de uso

- Segmentacion semantica de imagenes medicas: las caracteristicas densas del ViT-H/16+ sirven como backbone congelado o afinado para delimitar tejidos y organos, aprovechando la nitidez de los mapas de caracteristicas a alta resolucion.
- Clasificacion de imagenes con pocas etiquetas: el entrenamiento auto-supervisado permite linear probing o few-shot con conjuntos de datos reducidos, adecuado para dominios especializados donde etiquetar es caro.
- Recuperacion de imagenes por similitud (image retrieval): los embeddings globales permiten indexar y buscar imagenes visualmente similares en catalogos o bases de datos.
- Deteccion de cambios en imagenes de satelite: aunque este checkpoint es LVD-1689M (imagenes web), su arquitectura es la misma que la variante SAT-493M, por lo que sirve de base para experimentos de teledeteccion.
- Preprocesamiento para pipelines de vision en JAX: al estar en formato Equinox, se integra en flujos de entrenamiento diferenciables en JAX sin conversion intermedia.
- Analisis de contenido visual a escala: extraccion de caracteristicas por lotes con `jax.vmap` para moderacion, deduplicacion o clustering de imagenes.
- Investigacion en representaciones auto-supervisadas: punto de partida para estudiar propiedades de caracteristicas densas y comparar con otros backbones DINOv3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion concreta. El paper de DINOv3 (arXiv:2508.10104) reporta resultados del modelo upstream, pero no se incluyen cifras en la informacion proporcionada, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,4 GB solo para pesos, mas activaciones; en fp16/bf16 se reduce a unos 1,7 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes a alta resolucion; RTX 4090 valida para inferencia en precision reducida.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16/fp16 para lotes pequenos; en fp32 se recomienda 12 GB o mas.
- Opciones de despliegue: libreria Meristax (JAX/Equinox) mediante `from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un backbone visual).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-H/16+ (este) | 840,6 M | ViT auto-supervisado (DINO) | no disponible | DINOv3 License | HF (conversion JAX/Equinox) |
| DINOv3 ViT-H/16 upstream | no disponible | ViT auto-supervisado (DINO) | no disponible | DINOv3 License | HF (oficial Meta) |
| DINOv2 ViT-g/14 | no disponible | ViT auto-supervisado (DINO) | no disponible | Apache-2.0 (DINOv2) | HF (oficial Meta) |
| CLIP ViT-L/14 | no disponible | ViT contrastivo imagen-texto | no disponible | MIT (OpenAI) | HF (oficial OpenAI) |

Nota: los datos de los modelos comparativos no se incluyen en la informacion proporcionada; las filas se completan solo con lo que se conoce de forma general y se marcan como no disponibles los campos no verificados.

## Limitaciones y advertencias

- Licencia DINOv3: los terminos pueden restringir el uso comercial; es necesario revisar la version vigente en el enlace del repositorio antes de usarlo en produccion.
- Es una conversion independiente, no una release oficial de Meta; no hay aval implicito de los autores originales.
- Modelo exclusivamente visual: no procesa texto ni audio, y no tiene capacidades de generacion.
- No se documentan sesgos especificos, pero al entrenarse sobre imagenes web (LVD-1689M) hereda los sesgos de representacion de ese corpus.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero las caracteristicas pueden ser poco fiables en dominios muy alejados de la distribucion de entrenamiento (p. ej. imagenes medicas o satelitales sin ajuste).
- La API de Meristax procesa un ejemplo no batcheado; es necesario usar `jax.vmap` para lotes, lo que anade complejidad frente a frameworks con batching nativo.
- No se dispone de informacion sobre cuantizaciones soportadas ni sobre latencia en produccion.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/RhizomeResearch/dinov3-vith16plus-pretrain-lvd1689m
- Modelo upstream de Meta: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversion): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
