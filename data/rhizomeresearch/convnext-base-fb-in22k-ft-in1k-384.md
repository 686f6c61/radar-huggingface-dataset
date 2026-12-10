# RhizomeResearch/convnext-base-fb-in22k-ft-in1k-384

## Resumen

`convnext-base-fb-in22k-ft-in1k-384` es una conversión a JAX/Equinox de los pesos oficiales de ConvNeXt-Base publicados por Meta AI y distribuidos a través de `timm` (PyTorch Image Models). El modelo original, descrito en el artículo "A ConvNet for the 2020s" (Liu et al., CVPR 2022), es una red puramente convolucional que incorpora decisiones de diseño propias de los Vision Transformers, como convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm y activación GELU. Con 88,6 millones de parámetros, se posiciona como un clasificador de imágenes de referencia dentro de la familia ConvNeXt.

La relevancia de esta ficha concreta reside en el ecosistema de destino: el repositorio `RhizomeResearch/meristax` es una biblioteca de modelos multimodales escrita en JAX con Equinox, y esta publicación traslada los pesos desde el formato original de PyTorch (timm) al layout de parámetros de Meristax, almacenándolos en safetensors. El checkpoint ha sido validado numéricamente contra la implementación upstream con un error absoluto máximo de 2,44e-06 y un error absoluto medio de 4,85e-07, lo que indica una conversión prácticamente exacta.

El modelo fue preentrenado en ImageNet-22k y posteriormente afinado en ImageNet-1k a resolución 384x384, de ahí el sufijo del identificador. Está pensado exclusivamente para clasificación de imágenes y no soporta generación de texto ni otras modalidades. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño modernizado tipo ViT) |
| Parametros totales | 88.591.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-Base es una red neuronal convolucional organizada en cuatro etapas con proporciones de canales 96/192/384/768 y profundidades 3/3/27/3 bloques. Cada bloque emplea una convolución depthwise de 7x7 seguida de una proyección punto a punto con cuello de botella invertido (ratio 4), LayerNorm en lugar de BatchNorm y GELU en lugar de ReLU. La resolución de entrada en esta variante afinada es 384x384. El modelo procede del preentrenamiento en ImageNet-22k seguido de fine-tuning en ImageNet-1k, una receta que mejora notablemente la precisión respecto al entrenamiento directo en ImageNet-1k.

La conversión a Meristax se realizó a partir de un archivo Equimo 2.1.0 (`poiretclement/equimo`, revisión `8add307d...`) y se validó comparando las salidas contra la implementación de referencia de timm. La model card no detalla el número exacto de tokens de imagen vistos durante el entrenamiento ni la composición completa del dataset más allá de ImageNet-22k e ImageNet-1k. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de visión supervisado.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales (embeddings) a partir de las activaciones intermedias.
- Procesamiento de imágenes a resolución 384x384, superior a la variante estándar de 224x224.
- Inferencia por lotes mediante `jax.vmap` sobre ejemplos no batcheados.
- Carga directa en precisión alternativa o en acelerador mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de los pesos mediante SHA-256 en la carga.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vídeo.

## Casos de uso

- Clasificación automática de imágenes en pipelines de moderación de contenido: el modelo etiqueta imágenes en una de las 1000 clases de ImageNet, útil como primer filtro para detectar categorías sensibles antes de un revisor humano.
- Etiquetado y organización de bibliotecas fotográficas: con 384x384 de resolución de entrada captura más detalle que variantes de 224x224, lo que mejora la clasificación de objetos pequeños o texturas finas en catálogos de producto.
- Extracción de embeddings para búsqueda visual por similitud: las activaciones de la penúltima capa sirven como descriptor para construir índices vectoriales y recuperar imágenes parecidas.
- Preentrenamiento base para tareas de visión descendentes: al estar afinado en ImageNet-1k, es un punto de partida razonable para fine-tuning en dominios específicos (medicina, industria, satélite) con pocos datos etiquetados.
- Control de calidad en líneas de fabricación: clasificación de piezas o defectos visuales tras un fine-tuning ligero sobre el backbone congelado o parcialmente descongelado.
- Investigación en JAX/Equinox: sirve como referencia reproducible para comparar implementaciones de ConvNeXt entre PyTorch y JAX, gracias a la validación numérica documentada.
- Clasificación en entornos donde se prefiere evitar PyTorch: equipos con stacks JAX pueden integrar el modelo sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la conversión (error absoluto máximo 2,44e-06 y medio 4,85e-07 frente a la implementación upstream), no métricas de precisión sobre ImageNet ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 354 MB de pesos más activaciones; en fp16/bf16, alrededor de 177 MB de pesos. Las activaciones a 384x384 con lotes grandes incrementan el consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en lote pequeño; A100, H100 o RTX 4090 para throughput alto o fine-tuning.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; al ser pesos convertidos desde timm, también puede usarse el modelo original en PyTorch vía timm, aunque esta publicación no incluye esos pesos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-base-fb-in22k-ft-in1k-384 (este) | 88,6 M | 384x384 | no aplica | Apache 2.0 | Hugging Face (Meristax) |
| ConvNeXt-Base (timm, in1k 224) | ~88,6 M | 224x224 | no aplica | Apache 2.0 | Hugging Face (timm) |
| ConvNeXt-Tiny (timm) | ~28,6 M | 224x224 | no aplica | Apache 2.0 | Hugging Face (timm) |
| ViT-Base/16 (timm) | ~86 M | 224x224 | no aplica | Apache 2.0 | Hugging Face (timm) |

La comparación de precisión entre estas variantes no está disponible en la información proporcionada. La diferencia principal de esta ficha frente a la variante estándar de 224x224 es la resolución de entrada y el formato de pesos JAX/Equinox.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, audio ni vídeo, y no soporta generación ni razonamiento.
- Restringido a las 1000 clases de ImageNet-1k; cualquier uso fuera de ese vocabulario requiere fine-tuning.
- Riesgo de sesgo heredado de ImageNet: las clases y la distribución del dataset introducen sesgos demográficos, culturales y geográficos conocidos.
- Riesgo de clasificación errónea en dominios alejados de la distribución de entrenamiento (imágenes médicas, satelitales, industriales).
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que los términos upstream pueden cambiar y recomienda consultar la versión vigente.
- Esta es una conversión independiente, no una publicación oficial de Meta AI ni de timm; no implica respaldo de los autores originales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria más allá de la comprobación numérica del autor.
- No se documentan variantes cuantizadas; el despliegue en hardware muy limitado requeriría cuantización manual.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-base-fb-in22k-ft-in1k-384
- Modelo upstream en timm: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k_384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio oficial de ConvNeXt: https://github.com/facebookresearch/ConvNeXt
- Paper "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
