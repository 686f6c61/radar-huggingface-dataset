# RhizomeResearch/dinov3-vitl16-pretrain-sat493m

## Resumen

`RhizomeResearch/dinov3-vitl16-pretrain-sat493m` es una conversion no oficial a JAX/Equinox de los pesos del modelo `facebook/dinov3-vitl16-pretrain-sat493m`, un Vision Transformer de DINOv3 preentrenado de forma auto-supervisada sobre imagenes de satelite. DINOv3, desarrollado por Meta (FAIR), escala el entrenamiento DINO a un ViT de 7B parametros y lo destila en una familia de backbones ViT y ConvNeXt mas pequenos, empleando Gram anchoring para mantener la calidad de las caracteristicas densas a alta resolucion. Esta variante concreta corresponde al backbone ViT-L/16 (patch de 16x16) entrenado sobre el corpus SAT-493M de imagenes satelitales.

El modelo no genera texto ni responde instrucciones: es un extractor de caracteristicas visuales (pipeline `image-feature-extraction`) pensado para producir embeddings de imagen y caracteristicas densas por parche utilizables como base de tareas de vision por computador. Su relevancia esta en ofrecer representaciones de dominio satelital sin necesidad de etiquetas, reutilizables mediante fine-tuning o cabezas ligeras para segmentacion, clasificacion o recuperacion.

El repositorio lo publica RhizomeResearch como parte de la libreria Meristax, una coleccion de modelos multimodales en JAX/Equinox. Los pesos se almacenan como safetensors en el layout de parametros de Meristax y se derivan de un archivo de Equimo, no de la publicacion oficial de Meta; la licencia aplicable es la DINOv3 License del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), auto-supervisado tipo DINOv3 |
| Parametros totales | 303.156.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

Se trata de un Vision Transformer de tipo L/16: parches de 16x16 pixeles y la profundidad y anchura propias de la escala "large" de la familia ViT, con un total de 303.156.224 parametros. El preentrenamiento es auto-supervisado con el metodo DINOv3, que combina objetivos de destilacion auto-supervisada y Gram anchoring para preservar la coherencia de las caracteristicas densas a resoluciones altas. Segun la model card, DINOv3 entrena primero un ViT de 7B parametros y destila el conocimiento en backbones mas pequenos; este checkpoint es uno de esos backbones destilados.

Los datos de entrenamiento corresponden al corpus SAT-493M, formado por imagenes de satelite, a diferencia de los modelos LVD-1689M entrenados sobre imagenes web curadas. No se detalla en la informacion disponible el numero exacto de tokens o imagenes vistas, la composicion del dataset ni si hubo etapas de ajuste posteriores. La conversion a Meristax se realizo a partir de un archivo de Equimo 2.0.0-a1 (con SHA-256 documentado) y los pesos se validan contra su digest SHA-256 al cargarse.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings globales de imagen y caracteristicas densas por parche.
- Vision por computador auto-supervisada: base para fine-tuning en clasificacion, segmentacion semantica, deteccion y tareas densas.
- Dominio satelital: preentrenado sobre imagenes de satelite, adecuado para teledeteccion.
- Recuperacion de imagenes: los embeddings permiten busqueda por similitud.
- Procesamiento por lotes mediante `jax.vmap` (los modelos Meristax toman un ejemplo no batcheado).
- Carga con control de precision y dispositivo mediante los argumentos `dtype=` y `device=`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Segmentacion de cobertura del suelo: usar las caracteristicas densas por parche como entrada a una cabeza de segmentacion ligera para clasificar cultivos, agua, vegetacion o suelo urbano en imagenes satelitales.
- Deteccion de cambios: comparar embeddings de dos imagenes de la misma zona en fechas distintas para identificar alteraciones (deforestacion, construccion, inundaciones).
- Recuperacion de imagenes satelitales: indexar embeddings y realizar busqueda por similitud para localizar escenas con caracteristicas parecidas.
- Clasificacion de escenas con pocas etiquetas: aprovechar las representaciones auto-supervisadas y entrenar un clasificador lineal o con pocos ejemplos etiquetados.
- Monitorizacion agricola: extraer caracteristicas para estimar estado de cultivos o tipos de cubierta a partir de imagenes de satelite.
- Preprocesamiento para pipelines geoespaciales: generar embeddings como entrada a modelos posteriores de analisis o visualizacion en sistemas de informacion geografica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 303 millones de parametros, en precision fp32 los pesos ocupan aproximadamente 1,2 GB y en bf16/fp16 alrededor de 0,6 GB, a lo que se suma memoria para activaciones segun la resolucion de entrada.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cualquier GPU con suficiente memoria para el modelo y las activaciones deberia poder ejecutarlo.
- GPU de consumo: por el tamano del checkpoint (1,2 GB en safetensors) es plausible en GPUs de consumo con memoria suficiente, aunque no se documenta oficialmente.
- Opciones de despliegue: la libreria Meristax (JAX/Equinox); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio de preentrenamiento | Formato / libreria | Licencia |
|---|---|---|---|---|
| RhizomeResearch/dinov3-vitl16-pretrain-sat493m | 303.156.224 | Imagenes de satelite (SAT-493M) | safetensors, JAX/Equinox (Meristax) | DINOv3 License |
| facebook/dinov3-vitl16-pretrain-sat493m | no disponible en la informacion | Imagenes de satelite (SAT-493M) | pesos originales de Meta | DINOv3 License |
| facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible en la informacion | Imagenes web curadas (LVD-1689M) | pesos originales de Meta | DINOv3 License |

La comparativa se limita a variantes de la misma familia DINOv3; no se dispone de datos de rendimiento para comparar con otros extractores de caracteristicas.

## Limitaciones y advertencias

- Es una conversion independiente, no una publicacion oficial de los autores originales; no implica respaldo por su parte.
- La licencia DINOv3 License puede cambiar en el repositorio upstream; conviene revisar la version vigente antes de un uso comercial.
- Modelo exclusivamente de vision: no genera texto, no responde instrucciones y no soporta tool calling ni agentes.
- Al estar preentrenado sobre imagenes de satelite, su rendimiento en imagenes naturales o de otro dominio puede degradarse sin fine-tuning.
- No se documentan sesgos especificos ni tasas de error; el riesgo de sesgo depende del corpus SAT-493M, cuya composicion no se detalla.
- No se han publicado benchmarks en la informacion disponible, por lo que no se puede cuantificar su calidad frente a alternativas.
- Requiere la libreria Meristax y un entorno JAX; los modelos toman un ejemplo no batcheado y exigen usar `jax.vmap` para lotes.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/dinov3-vitl16-pretrain-sat493m
- Modelo upstream: https://huggingface.co/facebook/dinov3-vitl16-pretrain-sat493m
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Archivo de origen Equimo: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
