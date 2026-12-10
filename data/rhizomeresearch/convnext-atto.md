# RhizomeResearch/convnext-atto

## Resumen

convnext-atto es una conversión a JAX/Equinox de los pesos del clasificador de imágenes ConvNeXt en su variante más pequeña (atto), originalmente publicados por Ross Wightman en el repositorio timm (PyTorch Image Models) bajo el identificador timm/convnext_atto.d2_in1k. La conversión la mantiene RhizomeResearch como parte de Meristax, una biblioteca de modelos multimodales escrita en JAX con Equinox. No se trata de un modelo nuevo ni de un entrenamiento propio: es una redistribución de pesos existentes en un formato de parámetros distinto (safetensors con layout de Equinox) para su uso dentro del ecosistema JAX.

ConvNeXt es una red puramente convolucional que moderniza la CNN clásica incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm en lugar de BatchNorm y activaciones GELU. La variante atto es el escalón mínimo de la familia y está pensada para tareas de clasificación de imágenes con un coste computacional muy bajo.

El interés práctico de esta ficha es limitado pero específico: permite ejecutar un clasificador ConvNeXt preentrenado en ImageNet-1k sobre JAX sin pasar por PyTorch, con verificación de integridad por SHA-256 y una discrepancia numérica declarada frente a la implementación original de 8,33e-06 de error absoluto máximo. Es relevante para equipos que ya trabajan en JAX y necesitan un backbone convolucional ligero para clasificación o extracción de características.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño modernizado tipo ViT) |
| Parámetros totales | 3.695.520 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin etiquetas de idioma) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors con layout de parámetros JAX/Equinox |
| Resolución de entrada | no disponible en la información proporcionada |
| Número de clases | 1000 (ImageNet-1k, según el sufijo in1k del modelo base) |
| Tamaño del checkpoint | 14,8 MB |
| Librería | meristax (JAX + Equinox) |
| Modelo base | timm/convnext_atto.d2_in1k (revisión 435c0a8d02d5b872e90c8cde36887465982cb399) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt, descrita en el artículo "A ConvNet for the 2020s" (Liu et al., CVPR 2022). Se trata de una red convolucional que adopta elementos del diseño de Vision Transformer: bloques con convolución depthwise de 7x7, estructura de cuello de botella invertido con ratio de expansión, normalización LayerNorm, activación GELU y una etapa de downsampling entre bloques. La variante atto es la de menor profundidad y anchura de la familia, con 3.695.520 parámetros totales.

No se ha realizado ningún entrenamiento adicional en esta conversión. Los pesos provienen del checkpoint timm/convnext_atto.d2_in1k, que a su vez procede de un preentrenamiento en ImageNet-1k (la nomenclatura d2_in1k indica el esquema de aumentación de datos y el dataset de ajuste). La conversión se hizo desde un archivo de Equimo 2.1.0 del repositorio poiretclement/equimo, con SHA-256 cfdcc112c4903b5088696e9c73ac2d87b959c03c6bbc61084b90e7545b3a5e91, y los pesos resultantes se validaron comparando salidas con la implementación upstream: error absoluto máximo de 8,33e-06 y error absoluto medio de 2,01e-06. La carga en Meristax construye el modelo sin asignar pesos aleatorios y verifica cada archivo descargado contra su digest SHA-256.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales a partir de las activaciones intermedias de la red convolucional.
- Ejecución sobre JAX con Equinox, con posibilidad de cargar los pesos directamente en otra precisión o en acelerador mediante los argumentos dtype y device.
- Procesamiento de una única muestra sin batch por llamada; el batching se realiza con jax.vmap.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en pipelines JAX: el modelo se integra de forma nativa en flujos de entrenamiento o inferencia escritos en JAX, sin necesidad de interoperar con PyTorch, y devuelve logits sobre las 1000 clases de ImageNet-1k.
- Extracción de embeddings visuales para búsqueda o clustering: las activaciones de las capas finales sirven como representación compacta de imágenes para indexación aproximada o agrupamiento, con un coste de 3,7 millones de parámetros.
- Backbone ligero para fine-tuning en dominios específicos: al ser un checkpoint preentrenado en ImageNet-1k con licencia Apache 2.0, se puede reajustar en JAX para clasificación binaria o multiclase en datasets propios.
- Preprocesado en pipelines multimodales: Meristax es una biblioteca de modelos multimodales, por lo que este clasificador puede actuar como codificador de imagen en etapas previas a un modelo mayor.
- Prototipado rápido en investigación: el tamaño reducido del checkpoint (14,8 MB) y la carga verificada por SHA-256 facilitan experimentos reproducibles en entornos con recursos limitados.
- Validación de conversiones y portabilidad entre frameworks: sirve como referencia para comprobar la equivalencia numérica entre la implementación PyTorch de timm y la implementación JAX de Meristax, dado el error máximo declarado de 8,33e-06.
- Filtrado y etiquetado automático de imágenes a gran escala: al ser un modelo atto, el throughput por muestra es bajo en coste y permite procesar lotes grandes en CPU o GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de equivalencia numérica frente a la implementación upstream (error absoluto máximo 8,33e-06, error absoluto medio 2,01e-06), no métricas de precisión sobre ImageNet ni sobre otros datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.695.520 parámetros en precisión de 32 bits los pesos ocupan aproximadamente 14,8 MB, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre, incluyendo las integradas.
- GPU recomendadas: cualquier GPU compatible con JAX, desde una GTX 1650 o una RTX 3060 hasta A100 o H100; el modelo no necesita memoria ni cómputo significativos.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: la librería nativa es meristax (JAX + Equinox); no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Framework | Disponibilidad |
|---|---|---|---|---|---|
| convnext-atto (esta ficha) | 3.695.520 | imagen (resolución no disponible) | Apache 2.0 | JAX/Equinox (meristax) | Hugging Face, 0 descargas |
| timm/convnext_atto.d2_in1k | no disponible en la información | imagen | Apache 2.0 | PyTorch (timm) | Hugging Face (upstream) |
| Otras variantes ConvNeXt de timm (femto, pico, nano) | no disponible en la información | imagen | Apache 2.0 | PyTorch (timm) | Hugging Face |

La comparación relevante es frente al checkpoint upstream de timm, del que este modelo es una conversión directa: mismos pesos, misma licencia y misma arquitectura, con la diferencia del framework de ejecución (JAX/Equinox frente a PyTorch). No se dispone de datos de benchmarks para comparar la precisión de clasificación con alternativas.

## Limitaciones y advertencias

- No es un modelo original: es una conversión de pesos de terceros, sin entrenamiento propio ni endorsement de los autores upstream.
- Solo clasifica imágenes en las 1000 clases de ImageNet-1k; no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- No se documentan sesgos específicos, pero al estar entrenado en ImageNet-1k hereda los sesgos de ese dataset en cuanto a representación de clases, culturas y contextos visuales.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de la distribución de ImageNet.
- La licencia Apache 2.0 se hereda del modelo upstream y puede cambiar allí; la model card advierte de que conviene consultar la versión vigente antes de su uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación independiente más allá de la comparación numérica declarada por el autor.
- La resolución de entrada, el preprocesado exacto y las métricas de precisión no están documentados en la información disponible, lo que dificulta reproducir resultados sin consultar el código de Meristax.
- El modelo toma una muestra sin batch por llamada; usar jax.vmap es obligatorio para procesar lotes, lo que añade complejidad frente a frameworks con batching nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-atto
- Modelo base upstream: https://huggingface.co/timm/convnext_atto.d2_in1k
- Repositorio de Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio de ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Artículo ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Archivo de Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
