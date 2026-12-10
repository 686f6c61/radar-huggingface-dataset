# RhizomeResearch/dinov3-vitl16-pretrain-lvd1689m

## Resumen

DINOv3 ViT-L/16 (LVD-1689M) es un modelo de visión por computador auto-supervisado desarrollado originalmente por Meta AI (Facebook Research) y convertido a JAX/Equinox por RhizomeResearch para su uso con la librería Meristax. Se trata de un Vision Transformer de 303 millones de parámetros con parches de 16x16, entrenado con el método DINOv3 sobre el conjunto LVD-1689M de imágenes web curadas. El modelo no genera texto ni tiene capacidades multimodales generativas: su propósito es extraer representaciones densas de imágenes de alta calidad, tanto a nivel global (clasificación, retrieval) como a nivel de píxel (segmentación, detección densa).

La relevancia de DINOv3 radica en que escala el entrenamiento auto-supervisado DINO hasta un backbone de 7B parámetros y lo destila en una familia de ViT y ConvNeXt más pequeños, incorporando la técnica de "Gram anchoring" para mantener la nitidez de las características densas a alta resolución. Este repositorio concreto es una conversión independiente de los pesos oficiales a safetensors con layout de parámetros JAX/Equinox, pensada para pipelines de investigación en JAX.

El modelo se distribuye bajo la licencia DINOv3 (no MIT ni Apache-2.0, que son las licencias propias de Meristax), lo que condiciona su uso comercial. Es un checkpoint de extracción de características de imagen, adecuado para tareas downstream mediante fine-tuning o como extractor congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), auto-supervisado DINOv3 |
| Parametros totales | 303.154.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license: other, license_name: dinov3-license) |
| Formato de pesos | safetensors (layout JAX/Equinox); 1.21 GB |
| Tamano del repo | 1.2 GB |
| Libreria | meristax |
| Pipeline | image-feature-extraction |
| Modalidad | visión |
| Modelo base | facebook/dinov3-vitl16-pretrain-lvd1689m |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tipo "large" con parches de 16x16 (ViT-L/16), con 303 millones de parámetros. El entrenamiento original de DINOv3 es auto-supervisado: no requiere etiquetas y aprende representaciones a partir de aumentaciones y consistencia entre vistas (self-distillation). Según la model card, DINOv3 escala el entrenamiento DINO a un ViT de 7B parámetros y lo destila en backbones más pequeños (ViT y ConvNeXt), empleando "Gram anchoring" para preservar la calidad de las características densas a alta resolución. Los modelos LVD-1689M se entrenan sobre imágenes web curadas; existe una variante hermana SAT-493M entrenada sobre imágenes satelitales.

Este repositorio concreto no entrena el modelo: convierte los pesos oficiales de `facebook/dinov3-vitl16-pretrain-lvd1689m` al layout de parámetros JAX/Equinox de Meristax y los almacena en safetensors. La conversión parte de un archivo Equimo 2.0.0-a1 del repositorio `poiretclement/equimo` con SHA-256 `98a2b3330fb62f7ef96095452f260a1e80d5d4d250aa392ce22ab3ac31f70151`. La carga verifica cada archivo descargado contra su digest SHA-256 y construye el modelo sin asignar primero pesos aleatorios. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni etapas de RLHF/DPO (no aplicables a un modelo auto-supervisado de visión).

## Capacidades

- Extracción de características de imagen: representaciones globales (CLS) y densas (por parche) para tareas de visión.
- Clasificación de imágenes mediante fine-tuning o congelando el backbone.
- Segmentación semántica y de instancias a partir de características densas.
- Detección de objetos y tareas de localización densa.
- Retrieval y búsqueda por similitud de imágenes.
- Estimación de profundidad y correspondencia densa (tareas típicas de DINOv3).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni generación de texto.
- Acepta una única muestra no batcheada; el batching se realiza con `jax.vmap`.
- Permite cargar pesos directamente en otra precisión o en acelerador mediante `dtype=` y `device=`.

## Casos de uso

- Segmentación semántica en producción: usar las características densas por parche del ViT-L/16 como entrada a una cabeza de segmentación ligera; el "Gram anchoring" del entrenamiento DINOv3 preserva la nitidez de los mapas densos a alta resolución, lo que reduce el post-procesado.
- Retrieval visual en catálogos: extraer el embedding CLS de cada imagen y construir un índice vectorial para búsqueda por similitud; el modelo está entrenado de forma auto-supervisada sobre imágenes web curadas, lo que favorece la generalización a dominios variados.
- Backbone congelado para clasificación: entrenar solo una cabeza lineal o MLP sobre las características extraídas, reduciendo coste de cómputo y datos etiquetados frente a un entrenamiento desde cero.
- Pre-etiquetado y anotación asistida: generar máscaras o regiones candidatas a partir de las características densas para que anotadores humanos las revisen, acelerando la creación de datasets.
- Detección de cambios en imágenes satelitales: aunque este checkpoint es LVD-1689M (imágenes web), su uso como extractor en pipelines de teledetección es posible; para dominio satelital existe la variante SAT-493M del mismo autor original.
- Investigación en representaciones visuales: servir de referencia para comparar métodos auto-supervisados en JAX/Equinox, aprovechando la verificación SHA-256 de la carga y la integración nativa con `jax.vmap`.
- Control de calidad visual industrial: comparar embeddings de imágenes de producto contra una referencia para detectar desviaciones, usando distancia coseno sobre el vector CLS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo de pesos (303 M parámetros x 4 bytes), más activaciones y memoria de trabajo; en la práctica se recomienda al menos 4-6 GB para imágenes de resolución moderada.
- En bf16/fp16: aproximadamente 0,6 GB de pesos; cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia; A100/H100 para lotes grandes o fine-tuning; RTX 4090, RTX 3090, RTX 4080 y similares son suficientes para inferencia y fine-tuning ligero.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 en adelante.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; el formato safetensors permite cargarlo con otras herramientas, pero la información disponible no documenta integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov3-vitl16-pretrain-lvd1689m (este) | 303 M | visión | no aplica | DINOv3 License | Hugging Face, JAX/Equinox |
| facebook/dinov3-vitl16-pretrain-lvd1689m | 303 M | visión | no aplica | DINOv3 License | Hugging Face, pesos originales |
| DINOv3 ViT-7B (familia) | ~7 B | visión | no aplica | DINOv3 License | Hugging Face (Meta) |
| DINOv3 ConvNeXt (familia destilada) | no disponible | visión | no aplica | DINOv3 License | Hugging Face (Meta) |

La comparación con modelos de otra familia (por ejemplo, CLIP o SigLIP) no está disponible en la información proporcionada; este checkpoint es una conversión del modelo oficial de Meta, por lo que su rendimiento es equivalente al del original, sin que se hayan publicado métricas en esta ficha.

## Limitaciones y advertencias

- Es un modelo de visión: no procesa texto, no genera lenguaje y no soporta tool calling ni agentes.
- No se documentan sesgos específicos en la información disponible; al entrenarse sobre imágenes web curadas, puede heredar sesgos de representación de ese corpus.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las características pueden producir predicciones erróneas en dominios alejados de la distribución de entrenamiento (por ejemplo, imágenes médicas o satelitales si se usa la variante LVD-1689M).
- Licencia DINOv3: no es MIT ni Apache-2.0; las condiciones pueden cambiar en origen, por lo que debe revisarse la versión vigente antes de uso comercial. El archivo LICENSE del repo es una instantánea y NOTICE contiene la atribución requerida.
- Es una conversión independiente, no una release oficial de Meta; no implica aval de los autores originales.
- La API de Meristax recibe una muestra no batcheada; el batching requiere `jax.vmap`, lo que condiciona el diseño de pipelines.
- No se documentan cuantizaciones oficiales ni latencias de referencia; para producción conviene medir throughput en el hardware objetivo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica baja adopción verificable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-vitl16-pretrain-lvd1689m
- Modelo original: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
