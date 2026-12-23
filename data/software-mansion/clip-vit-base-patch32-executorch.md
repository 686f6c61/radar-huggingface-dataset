# software-mansion/clip-vit-base-patch32-ExecuTorch

## Resumen

Repositorio de exportaciones del modelo CLIP ViT-B/32 de OpenAI en formato ExecuTorch (`.pte`), publicadas por Software Mansion para su uso con la librería React Native ExecuTorch. El modelo original es un transformer de vision y lenguaje con arquitectura dual (torre de imagen ViT-B/32 y torre de texto), disenado para extraccion de caracteristicas de imagen y recuperacion multimodal mediante espacios de embedding compartidos.

El repositorio no contiene pesos en safetensors ni GGUF, sino programas ExecuTorch compilados para distintos backends de ejecucion en dispositivo (CoreML, MLX, Vulkan y XNNPACK), con variantes en fp32, fp16 e int8. El objetivo es habilitar inferencia local de CLIP en aplicaciones moviles y de escritorio sin depender de servidores, algo relevante para pipelines de busqueda visual, clasificacion zero-shot y moderacion de contenido en el borde.

La version exportada corresponde al modelo upstream `openai/clip-vit-base-patch32`, con licencia MIT, y esta fijada a ExecuTorch v1.4.1 sin garantia de compatibilidad hacia adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (torre de imagen Vision Transformer patch 32 y torre de texto transformer) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo upstream ViT-B/32 ronda los 151 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int8 (8da8w: activaciones int8 dinamicas, pesos int8 por canal en capas Linear; embedding de tokens int8 en la torre de texto) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ExecuTorch `.pte` (variantes por backend: coreml, mlx, vulkan, xnnpack) |

## Arquitectura y entrenamiento

El modelo subyacente es CLIP ViT-B/32 de OpenAI, un modelo de dos torres: una torre de imagen basada en Vision Transformer con parches de 32x32 y una torre de texto transformer. Ambas proyectan a un espacio de embedding compartido, lo que permite calcular similitud coseno entre imagenes y descripciones textuales. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se documentan en la model card de este repositorio; corresponden al modelo upstream de OpenAI.

La innovacion de este repositorio es la exportacion a ExecuTorch con multiples backends y precisiones. Las variantes XNNPACK int8 aplican cuantizacion 8da8w en las capas Linear y, en la torre de texto, tambien en la tabla de embeddings de tokens. Segun la model card, la cuantizacion int8 apenas degrada el rendimiento zero-shot: ImageNetV2 top-1 pasa de 51.4 (fp32/fp32) a 51.3 (int8/int8), con 51.5 en int8/fp32 y 51.2 en fp32/int8 sobre 1000 imagenes, una por clase, con el prompt "a photo of a {class}.".

## Capacidades

- Extraccion de caracteristicas de imagen (embedding de 512 dimensiones en el modelo upstream, no confirmado en la ficha).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Recuperacion imagen-texto y texto-imagen por similitud en el espacio de embedding.
- Procesamiento de texto para generar embeddings de consultas.
- Inferencia en dispositivo en movil y escritorio a traves de React Native ExecuTorch.
- Ejecucion con backends CoreML (Apple), MLX (Apple Silicon), Vulkan (GPU multiplataforma) y XNNPACK (CPU).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de extraccion de caracteristicas, no un modelo generativo.

## Casos de uso

- Busqueda visual en aplicaciones moviles: indexar embeddings de imagenes del dispositivo y consultar con texto en local, sin enviar datos a un servidor, usando las variantes int8 de XNNPACK o CoreML.
- Clasificacion zero-shot en el borde: etiquetar imagenes de camara con categorias definidas por prompts textuales, util en apps de inventario o accesibilidad.
- Moderacion de contenido en cliente: comparar imagenes contra prompts de categorias sensibles antes de subirlas, reduciendo coste de servidor.
- Organizacion automatica de galerias: agrupar fotos por similitud semantica calculando distancias coseno entre embeddings generados en el dispositivo.
- Filtrado de imagenes en pipelines de datos: descartar o etiquetar imagenes de un dataset local comparandolas con descripciones textuales.
- Recomendacion visual en apps de comercio: emparejar fotos de producto con descripciones de catalogo mediante recuperacion texto-imagen.
- Prototipado de funciones multimodales en React Native: integrar el pipeline de image-feature-extraction de la libreria con los modelos del registro oficial.

## Benchmarks y rendimiento

Unico dato publicado en la model card: ImageNetV2 zero-shot top-1 (1000 imagenes, una por clase, prompt "a photo of a {class}.").

| Torre imagen | Torre texto | Top-1 |
|---|---|---|
| fp32 | fp32 | 51.4 |
| int8 | fp32 | 51.5 |
| fp32 | int8 | 51.2 |
| int8 | int8 | 51.3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los `.pte` ocupan entre 61 MB (torre de texto int8) y 335 MB (torre de imagen fp32); en ejecucion hay que sumar el pico de memoria de activaciones, no cuantificado en la ficha.
- Backends y plataformas: CoreML para Apple (fp16/int8), MLX para Apple Silicon (int8), Vulkan para GPU multiplataforma (fp16), XNNPACK para CPU (fp32/int8).
- Cabe en GPU de consumo y en moviles: las variantes int8 (91.5 MB imagen, 61.4 MB texto en XNNPACK) estan pensadas para dispositivos con memoria limitada; las fp32 (335 MB + 242 MB) requieren mas RAM.
- Despliegue: React Native ExecuTorch (libreria principal), o runtime ExecuTorch v1.4.1 propio. No hay variantes GGUF, por lo que no aplica llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clip-vit-base-patch32-ExecuTorch (este repo) | no disponible (upstream ViT-B/32) | no disponible | ImageNetV2 zero-shot top-1 51.3-51.5 | MIT | Hugging Face, `.pte` para ExecuTorch |
| openai/clip-vit-base-patch32 | no disponible en la ficha | no disponible | referencia upstream | MIT | Hugging Face, pesos PyTorch/safetensors |
| Otros modelos CLIP ViT-B/32 exportados a ExecuTorch | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como SigLIP o OpenCLIP; los datos de parametros y contexto del modelo upstream no estan confirmados en esta ficha.

## Limitaciones y advertencias

- Modelo de extraccion de caracteristicas, no generativo: no produce texto ni responde preguntas.
- Rendimiento zero-shot moderado (51.3-51.5 top-1 en ImageNetV2), inferior a modelos CLIP mas grandes o a SigLIP.
- Sesgos del modelo upstream de OpenAI no documentados en esta ficha; CLIP es conocido por sesgos de genero, raza y cultura en clasificacion zero-shot.
- Compatibilidad fijada a ExecuTorch v1.4.1: versiones anteriores del runtime pueden fallar al cargar los `.pte`; no hay garantia de compatibilidad hacia adelante.
- Idiomas soportados no documentados; el comportamiento multilingue de la torre de texto no esta verificado.
- Licencia MIT permisiva para uso comercial, pero el modelo upstream y los datos de entrenamiento pueden tener consideraciones adicionales no detalladas aqui.
- El repositorio ocupa 4.7 GB por incluir todas las variantes; en produccion conviene descargar solo el `.pte` del backend y precision necesarios.
- No se documentan latencias ni throughput, por lo que el rendimiento en dispositivo debe medirse antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/clip-vit-base-patch32-ExecuTorch
- Modelo upstream: https://huggingface.co/openai/clip-vit-base-patch32
- Libreria React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentacion de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
