# RhizomeResearch/dinov3-convnext-tiny-pretrain-lvd1689m

## Resumen

DINOv3 ConvNeXt Tiny (LVD-1689M) es un modelo de visión auto-supervisado desarrollado originalmente por Meta AI (Facebook Research) y convertido a JAX/Equinox por RhizomeResearch para su librería Meristax. Se trata de un backbone convolucional ConvNeXt de tipo "tiny" con 27,8 millones de parámetros, destilado a partir del modelo DINOv3 ViT de 7B parámetros mediante la técnica de destilación de DINOv3. Su propósito es la extracción de características visuales densas de alta calidad sin necesidad de etiquetas, sirviendo como encoder genérico para tareas de visión por computador.

La relevancia de este checkpoint radica en que ofrece las ventajas de DINOv3 (características densas nítidas gracias al anclaje de Gram, buen rendimiento en segmentación y correspondencia densa) en un tamaño muy reducido (111,3 MB de pesos), lo que permite desplegarlo en hardware modesto. La variante LVD-1689M está entrenada sobre imágenes web curadas (LVD-1689M), a diferencia de las variantes SAT-493M entrenadas sobre imágenes satelitales.

Esta ficha describe la conversión de RhizomeResearch, no un lanzamiento oficial de Meta. Los pesos se distribuyen en formato safetensors con el layout de parámetros de Meristax (JAX/Equinox), y conservan la licencia DINOv3 original. Es un modelo exclusivamente de visión: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN) destilada de DINOv3 ViT; implementación en JAX/Equinox |
| Parametros totales | 27.820.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada definida por la arquitectura, no documentada en la información) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (license: other; license_name: dinov3-license) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Pipeline | image-feature-extraction |
| Librería | meristax |
| Modelo base | facebook/dinov3-convnext-tiny-pretrain-lvd1689m |
| Tamaño del repo | 0,1 GB |
| Pesos | 111,3 MB |
| Modalidad | visión |

## Arquitectura y entrenamiento

El modelo es un ConvNeXt "tiny" que forma parte de la familia de backbones destilados de DINOv3. DINOv3 escala el entrenamiento auto-supervisado DINO hasta un Vision Transformer de 7B parámetros y posteriormente destila ese modelo grande en una familia de backbones ViT y ConvNeXt más pequeños. La innovación clave es el "Gram anchoring", una técnica que mantiene las características densas nítidas a alta resolución, evitando la degradación típica de los mapas de características en modelos auto-supervisados cuando se aumenta la resolución de entrada.

El entrenamiento es auto-supervisado (sin etiquetas) sobre el dataset LVD-1689M, compuesto por imágenes web curadas. No se documentan en la información proporcionada el número exacto de tokens/imágenes, la composición detallada del dataset ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de visión). La conversión de RhizomeResearch traslada los pesos al layout de parámetros de Meristax y los valida comparando salidas con la implementación upstream: error absoluto máximo de 2,29e-05 y error absoluto medio de 3,04e-06, lo que confirma una conversión numéricamente fiel.

## Capacidades

- Extracción de características visuales densas (image feature extraction) para una imagen de entrada.
- Generación de embeddings de imagen de propósito general, útiles como encoder congelado para clasificación, detección y segmentación.
- Características densas de alta calidad a resolución elevada gracias al Gram anchoring de DINOv3.
- Base para tareas de correspondencia densa y segmentación semántica (por las propiedades de DINOv3).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- Sin capacidades multilingües (modelo exclusivamente visual).
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes con encoder congelado: se extraen embeddings del ConvNeXt Tiny y se entrena una cabeza lineal ligera encima, aprovechando que las características auto-supervisadas de DINOv3 son linealmente separables y el modelo cabe en cualquier GPU.
- Segmentación semántica y detección de objetos: las características densas nítidas a alta resolución permiten alimentar cabezas de segmentación (tipo Mask2Former o similar) con un backbone de solo 27,8 M de parámetros.
- Búsqueda y recuperación de imágenes (image retrieval): se indexan embeddings de un corpus de imágenes y se consulta por similitud vectorial, adecuado por el bajo coste de inferencia del modelo tiny.
- Correspondencia densa y estimación de flujo: las propiedades de DINOv3 para matching denso permiten emparejar píxeles entre pares de imágenes en pipelines de reconstrucción o seguimiento.
- Preprocesado en pipelines multimodales: usar el modelo como encoder visual de bajo coste dentro de un sistema mayor (por ejemplo, un VLM) cuando el presupuesto de cómputo es limitado.
- Prototipado e investigación en JAX: al estar implementado en JAX/Equinox, encaja en flujos de trabajo con jit, vmap y aceleradores TPU/GPU, útil para experimentos de investigación que requieren diferenciación y batching eficiente.
- Control de calidad visual en producción: detección de similitud entre imágenes o agrupamiento (clustering) de un catálogo de productos usando embeddings, con despliegue en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de validación de la conversión (error absoluto máximo 2,29e-05 y error absoluto medio 3,04e-06 frente a la implementación upstream), no resultados de tareas downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,8 M de parámetros y pesos de 111,3 MB, la inferencia cabe holgadamente en cualquier GPU consumer (incluso < 1 GB de VRAM en fp32 para una imagen, dependiendo de la resolución de entrada y del batch).
- GPU recomendadas: cualquier GPU moderna; RTX 3060/4060 o superiores son más que suficientes. Para batching grande o alta resolución, A100/H100 aportan throughput adicional pero no son necesarios.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; el checkpoint upstream de Meta puede usarse con PyTorch/timm. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RhizomeResearch/dinov3-convnext-tiny-pretrain-lvd1689m (este) | 27,8 M | no disponible | DINOv3 License | Hugging Face (Meristax/JAX) | Conversión JAX/Equinox de DINOv3 ConvNeXt Tiny |
| facebook/dinov3-convnext-tiny-pretrain-lvd1689m | 27,8 M (mismo) | no disponible | DINOv3 License | Hugging Face (upstream, PyTorch) | Modelo original de Meta del que deriva esta conversión |
| DINOv3 ViT-7B (familia DINOv3) | ~7 000 M | no disponible | DINOv3 License | Hugging Face (Meta) | Modelo profesor del que se destila; mucho mayor coste |
| Otros backbones ConvNeXt Tiny auto-supervisados | ~28 M | no disponible | variable | variable | Alternativas de tamaño comparable; no se dispone de datos de rendimiento comparativo en la información |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no genera texto, no razona y no soporta instrucciones; no debe evaluarse como un LLM.
- No se documentan sesgos específicos, pero al entrenarse sobre imágenes web curadas (LVD-1689M) puede heredar sesgos de representación del dataset.
- Riesgo de alucinación no aplica en el sentido lingüístico; sin embargo, las características pueden ser poco fiables en dominios muy alejados del entrenamiento (por ejemplo, imágenes médicas o satelitales, para las que existen variantes SAT-493M específicas).
- La licencia DINOv3 no es una licencia permisiva estándar (MIT/Apache); es necesario revisar los términos actuales antes de uso comercial, y pueden cambiar upstream.
- Esta conversión es un trabajo independiente de RhizomeResearch, no un lanzamiento oficial de Meta; no implica respaldo de los autores originales.
- El layout de pesos es específico de Meristax (JAX/Equinox); no es directamente cargable con PyTorch/timm sin conversión.
- No se documentan en la información la resolución de entrada esperada, el preprocesado exacto ni el rendimiento en tareas downstream, lo que limita la evaluación previa a producción.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/RhizomeResearch/dinov3-convnext-tiny-pretrain-lvd1689m
- Modelo upstream: https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
