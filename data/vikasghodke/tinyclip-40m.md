# vikasghodke/tinyclip-40m

## Resumen

TinyCLIP-ViT-40M-32-Text-19M-LAION400M es un modelo de vision-lenguaje de tipo CLIP desarrollado por Microsoft Research, distribuido en este repositorio como exportacion ONNX optimizada para transformers.js. Resuelve tareas de clasificacion de imagenes zero-shot y busqueda imagen-texto, combinando un codificador visual ViT con un codificador de texto en un espacio de embeddings compartido. Su interes radica en que comprime un CLIP estandar hasta unos 60 millones de parametros totales (40M en la torre visual, 19M en la de texto) mediante destilacion, manteniendo una calidad util para aplicaciones ligeras.

Este repositorio concreto, publicado por el usuario vikasghodke, es una cuantizacion mixta en formato ONNX pensada para ejecutarse en el navegador con transformers.js, y se usa en las herramientas fotograficas de quietchip.com. El autor reporta que la version int8 completa de la torre de texto degradaba la precision, por lo que solo cuantiza la tabla de palabras y mantiene las capas en fp32.

La relevancia practica esta en su tamano reducido: el repositorio ocupa 0,1 GB y el modelo puede ejecutarse en cliente sin GPU dedicada, lo que lo hace adecuado para busqueda semantica de imagenes y etiquetado en el navegador. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (ViT para vision + transformer para texto), destilado (TinyCLIP) |
| Parametros totales | ~60M (ViT-40M vision + Text-19M texto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite tipico de CLIP, 77 tokens de texto) |
| Tipos de cuantizacion | ONNX int8 dinamico (QUInt8) en vision; texto con tabla de palabras int8 y capas fp32 |
| Idiomas soportados | no disponible (CLIP original entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (vision_model_quantized.onnx, text_model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo base es un CLIP de dos torres: un Vision Transformer con parches de 32x32 y 40M de parametros, y un codificador de texto de 19M de parametros. TinyCLIP aplica destilacion de conocimiento desde un CLIP mas grande para reducir drasticamente el numero de parametros manteniendo la alineacion entre embeddings de imagen y de texto. El entrenamiento original se realizo sobre el dataset LAION400M, segun indica el nombre del modelo base.

La version de este repositorio no reentrena el modelo, sino que exporta a ONNX y cuantiza de forma asimetrica: la torre visual pasa a int8 dinamico completo, mientras que la torre de texto conserva las capas en fp32 y solo cuantiza la tabla de embeddings de palabras, una decision motivada por la perdida de precision observada al cuantizar el texto por completo. Se carga con las clases `CLIPVisionModelWithProjection` y `CLIPTextModelWithProjection` de transformers.js usando `dtype: 'q8'`.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna etiquetas arbitrarias en texto sin entrenamiento adicional.
- Busqueda imagen-texto y text-image sobre un corpus de imagenes mediante similitud de embeddings.
- Generacion de embeddings visuales y textuales alineados en un espacio comun.
- Extraccion de caracteristicas de imagen para tareas downstream (clustering, deduplicacion, filtrado).
- Ejecucion en navegador mediante transformers.js y ONNX Runtime Web.
- Capacidades multilingues: no disponibles; el modelo base esta orientado a texto en ingles.

## Casos de uso

- Busqueda semantica de fotos en el navegador: se indexan embeddings de imagen en cliente y se consultan con descripciones en lenguaje natural, sin enviar imagenes a un servidor, gracias al tamano de 0,1 GB del repositorio.
- Etiquetado automatico de bibliotecas fotograficas: clasificacion zero-shot por categorias definidas por el usuario (paisajes, retratos, animales) sin reentrenar.
- Moderacion ligera de contenido visual: filtrado de imagenes por categorias predefinidas en aplicaciones web con recursos limitados.
- Organizacion de galerias personales: agrupacion por similitud de embeddings visuales para deteccion de duplicados o series.
- Prototipado rapido de interfaces de vision: validacion de ideas de producto en el navegador antes de invertir en infraestructura de GPU.
- Herramientas de accesibilidad: descripcion y clasificacion de imagenes en tiempo real en dispositivos de bajos recursos.
- Filtrado previo en pipelines de datos: descarte de imagenes irrelevantes antes de pasarlas a modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas medidas con transformers.js, comparando con Xenova/clip-vit-base-patch32 en cuantizacion q8:

| Metrica | tinyclip-40m (q8) | clip-vit-base-patch32 (q8) |
|---|---|---|
| mAP de busqueda (100 fotos COCO val2017, 34 categorias) | 54,7 | 46,7 |
| Top-1 de raza (41 fotos Oxford-IIIT Pet) | 85,4% | 29,3% |

No se han publicado resultados de benchmarks estandar (ImageNet zero-shot, MMLU, etc.) en la informacion disponible. Las cifras anteriores son mediciones propias del autor sobre conjuntos reducidos y no deben extrapolarse a benchmarks oficiales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el formato ONNX cuantizado; el modelo completo en fp32 rondaria los 240 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integradas.
- Cabe en cualquier GPU de consumo e incluso en moviles y navegadores modernos con WebGPU o WebAssembly.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime (Web, CPU, CUDA), llama.cpp no aplica, vLLM y TGI no soportan este formato directamente.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera inferencia en decenas de milisegundos por imagen en CPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tinyclip-40m (este repo) | ~60M | 77 tokens (tipico CLIP) | ONNX int8 | MIT | Optimizado para navegador |
| Xenova/clip-vit-base-patch32 | ~150M | 77 tokens | ONNX | MIT | Mayor calidad, mas pesado |
| openai/clip-vit-base-patch32 | ~150M | 77 tokens | PyTorch/safetensors | MIT | Referencia original |
| wkcn/TinyCLIP-ViT-40M-32-Text-19M-LAION400M | ~60M | 77 tokens | PyTorch | MIT | Modelo base sin cuantizar |

## Limitaciones y advertencias

- El modelo base esta entrenado principalmente con texto en ingles; el rendimiento en castellano puede degradarse notablemente.
- CLIP no esta disenado para generacion de texto ni razonamiento; solo produce embeddings y puntuaciones de similitud.
- Riesgo de sesgos heredados de LAION400M: asociaciones estereotipadas por genero, raza o cultura en las clasificaciones.
- La cuantizacion int8 de la torre visual puede introducir perdida de precision adicional frente al modelo base en fp32.
- El limite de 77 tokens de texto restringe consultas largas o descripciones complejas.
- Los benchmarks reportados son mediciones del autor sobre conjuntos muy pequenos (100 y 41 imagenes); no son comparables con evaluaciones estandar.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del dataset LAION400M para usos sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vikasghodke/tinyclip-40m
- Modelo base: https://huggingface.co/wkcn/TinyCLIP-ViT-40M-32-Text-19M-LAION400M
- Herramienta que lo usa: https://quietchip.com
- transformers.js: https://github.com/huggingface/transformers.js
- Comparativa citada: https://huggingface.co/Xenova/clip-vit-base-patch32
