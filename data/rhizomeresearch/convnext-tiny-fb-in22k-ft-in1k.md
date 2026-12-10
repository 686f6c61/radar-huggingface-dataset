# RhizomeResearch/convnext-tiny-fb-in22k-ft-in1k

## Resumen

convnext-tiny-fb-in22k-ft-in1k es una conversión al ecosistema Meristax (JAX/Equinox) de los pesos ConvNeXt-Tiny publicados originalmente por Meta y distribuidos a través de timm (PyTorch Image Models). El modelo original, descrito en el artículo "A ConvNet for the 2020s" (Liu et al., CVPR 2022), es una red puramente convolucional que moderniza la arquitectura ResNet incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y activaciones GELU.

Esta variante concreta parte del checkpoint preentrenado en ImageNet-22k y afinado posteriormente en ImageNet-1k, lo que le permite clasificar imágenes en las 1000 clases estándar de ImageNet-1k con un backbone entrenado sobre un corpus mucho mayor. Cuenta con 28.589.128 parámetros y un peso de repositorio de aproximadamente 0,1 GB, lo que lo sitúa en la gama "tiny" de la familia ConvNeXt, adecuada para inferencia en hardware modesto.

La relevancia de esta ficha reside en que ofrece los pesos ConvNeXt en formato safetensors con layout de parámetros JAX/Equinox, algo poco habitual en el ecosistema, y valida la conversión frente a la implementación upstream con un error absoluto máximo de 6,32e-06. Está pensado para investigadores y desarrolladores que trabajan con JAX y necesitan un clasificador de imágenes convolucional fiable sin salir de ese stack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño modernizado tipo ViT) |
| Parametros totales | 28.589.128 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-Tiny es una red neuronal convolucional pura organizada en cuatro etapas con proporciones de canales 96/192/384/768, bloques residuales con cuello de botella invertido y convoluciones depthwise de 7x7. Sustituye las normalizaciones BatchNorm por LayerNorm, usa GELU en lugar de ReLU y emplea una etapa de downsample con convolución 2x2 y stride 2, además de una capa de clasificación con normalización previa. El diseño traslada a las CNN las decisiones que popularizaron los Vision Transformers, manteniendo la eficiencia de las convoluciones.

El entrenamiento procede de la cadena original de Meta y timm: preentrenamiento en ImageNet-22k y afinamiento posterior en ImageNet-1k, tal como indica el sufijo `fb_in22k_ft_in1k`. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de refuerzo por feedback humano (RLHF/DPO), algo por otra parte ajeno a un clasificador de imágenes supervisado. La conversión a JAX/Equinox se realizó desde un archivo Equimo 2.1.0 y se validó comparando las salidas con la implementación upstream, con un error absoluto máximo de 6,32e-06 y un error absoluto medio de 9,19e-07.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales a partir del backbone convolucional, reutilizable para tareas de visión por computador posteriores.
- Inferencia en JAX/Equinox, con soporte para `dtype=` y `device=` al cargar los pesos.
- Procesamiento de un ejemplo no batcheado por llamada; el batching se realiza con `jax.vmap`.
- Verificación de integridad de los pesos mediante digest SHA-256 durante la carga.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modalidades de audio o vídeo.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo puede desplegarse como clasificador de 1000 clases dentro de pipelines ya escritos en JAX/Equinox, aprovechando la carga directa en aceleradores mediante `device=`.
- Etiquetado automático de datasets visuales: sirve para preanotar grandes colecciones de imágenes con las clases de ImageNet-1k antes de una revisión humana, gracias a su reducido tamaño (28,6 M de parámetros) y su bajo coste de inferencia.
- Extracción de embeddings para búsqueda visual: el backbone puede usarse como extractor de características para construir índices de similitud entre imágenes.
- Filtrado de contenido en plataformas: clasificación rápida de imágenes entrantes en categorías predefinidas para moderación o enrutamiento.
- Baseline de investigación en visión: punto de partida reproducible para comparar arquitecturas convolucionales frente a transformers en tareas de clasificación, con pesos validados numéricamente contra la implementación de referencia.
- Prototipado en entornos con recursos limitados: su tamaño permite ejecutar inferencia en CPU o GPU de gama baja, útil para demos y pruebas de concepto.
- Transferencia a dominios específicos: afinamiento del backbone para clasificación médica, industrial o agrícola, partiendo de un modelo preentrenado en ImageNet-22k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 28,6 M de parámetros; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput se recomiendan A100, H100 o RTX 4090, aunque el modelo no las aprovecha intensivamente por su tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el modelo está empaquetado para Meristax (JAX/Equinox); no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| convnext-tiny-fb-in22k-ft-in1k (este) | 28,6 M | no aplica | Apache 2.0 | Hugging Face, formato JAX/Equinox | Conversión validada con error máximo 6,32e-06 |
| timm/convnext_tiny.fb_in22k_ft_in1k | 28,6 M | no aplica | Apache 2.0 | Hugging Face, PyTorch | Modelo upstream original |
| ConvNeXt-Tiny (Meta, original) | 28,6 M | no aplica | Apache 2.0 | Repositorio oficial de Meta | Pesos de referencia del artículo |
| Otras variantes ConvNeXt (atto a nano) | Menores | no aplica | Apache 2.0 | Hugging Face vía timm | Gama inferior de la familia, algunas con cabezas ImageNet-12k |

No se dispone de datos de rendimiento comparativo (exactitud top-1/top-5) en la información proporcionada para esta conversión concreta.

## Limitaciones y advertencias

- Es un clasificador de imágenes restringido a las 1000 clases de ImageNet-1k; no genera texto ni razona sobre el contenido visual más allá de la etiqueta predicha.
- Puede heredar los sesgos del dataset ImageNet-22k/1k, incluyendo desequilibrios demográficos y culturales en las categorías.
- Riesgo de clasificaciones erróneas o poco calibradas en imágenes fuera de la distribución de entrenamiento.
- No se documentan métricas de rendimiento ni evaluaciones de robustez para esta conversión específica.
- La licencia Apache 2.0 se mantiene del upstream; conviene revisar la versión vigente en el repositorio original antes de uso comercial, ya que los términos pueden cambiar.
- Es una conversión independiente, no una release oficial de los autores originales; no implica respaldo por su parte.
- El modelo toma un único ejemplo no batcheado por llamada; el batching requiere `jax.vmap`, lo que puede afectar a la ergonomía en producción.
- No hay soporte documentado para cuantización ni exportación a formatos de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-tiny-fb-in22k-ft-in1k
- Modelo upstream en timm: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt de Meta: https://github.com/facebookresearch/ConvNeXt
- Artículo "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
