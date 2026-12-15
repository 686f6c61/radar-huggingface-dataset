# VertexAGI/sunstone-image-1-preview

## Resumen

Sunstone Image Preview es un modelo de generacion de imagenes texto-a-imagen de 49,1 millones de parametros desarrollado por VertexAGI, entrenado completamente desde cero (sin pesos preentrenados de VAE, CLIP, T5 ni Stable Diffusion) sobre una unica GPU de consumo, una GTX 1660 Ti de 6 GB, en aproximadamente 4,3 dias. Genera imagenes de 64x64 pixeles a partir de descripciones textuales cortas.

El modelo emplea una arquitectura compuesta por un transformer de texto de 4 capas (384 dimensiones, entrenado conjuntamente) y una U-Net en espacio de pixeles de 64x64 con atencion propia y cruzada en resoluciones de 16x16 y 8x8. El objetivo de entrenamiento es rectified flow con prediccion de velocidad, muestreo logit-normal del tiempo y un 10% de dropout de caption para classifier-free guidance.

Es relevante como experimento de investigacion a escala reducida: demuestra que es posible entrenar un modelo texto-a-imagen funcional desde cero con hardware de consumo, lo que lo convierte en una referencia util para aprender como se entrena un modelo de difusion desde cero. No obstante, el propio autor lo describe como una vista previa de aficionado, no como un generador de imagenes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (4 capas, 384-d) + U-Net en espacio de pixeles 64x64 (canales 64, multiplicadores 1/2/3/4, 2 bloques residuales por nivel, atencion propia y cruzada en 16x16 y 8x8) |
| Parametros totales | 49,1M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 24 tokens de prompt (los prompts se pasan a minusculas y se recortan a 24 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16) |
| Idiomas soportados | No disponible (los captions de entrenamiento estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), fichero `final_ema_fp16.pt` (98 MB) |

## Arquitectura y entrenamiento

El modelo combina un transformer de texto de 4 capas y dimension 384, entrenado desde cero de forma conjunta, con una U-Net que opera directamente en espacio de pixeles a resolucion 64x64. La U-Net tiene 64 canales base, multiplicadores de canal 1/2/3/4 por nivel y 2 bloques residuales por nivel, con mecanismos de atencion propia y cruzada en las resoluciones de 16x16 y 8x8. El objetivo de entrenamiento es rectified flow con prediccion de velocidad, muestreo del tiempo con distribucion logit-normal y un 10% de dropout de caption para permitir classifier-free guidance. El tokenizador es un BPE a nivel de byte de 32K propio del proyecto.

El entrenamiento se realizo durante 850.000 pasos con batch de 32 (aproximadamente 28 millones de imagenes vistas), optimizador AdamW, tasa de aprendizaje 2e-4 con warm-up y decaimiento coseno, y pesos EMA (que son los publicados). Se uso una unica GTX 1660 Ti en fp32 (fp16 resulto mas lento en esa tarjeta) durante unos 4,3 dias. Los datos de entrenamiento son 565.463 fotografias de CommonCatalog CC-BY (Flickr, licencia CC-BY 4.0), cada una con un caption generado automaticamente por BLIP-2; las fotos se recortaron a formato casi cuadrado y se redujeron a 64x64. La perdida de validacion final es 0,0790 (EMA 0,0789). No se reporta FID ni ninguna otra metrica de calidad de imagen.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 64x64 pixeles.
- Buen rendimiento en cielos, atardeceres, paisajes (bosques, montanas, lagos, campos), flores, coches rojos, edificios e iglesias con campanario.
- Control de color, iluminacion y ambiente general de la escena.
- Seguimiento aproximado de prompts: el autor indica que los prompts se siguen de forma laxa, no precisa.
- Muestreo configurable: numero de pasos Euler (por defecto 40), escala de guidance (por defecto 3,0), semilla y factor de ampliacion de salida (por defecto 4).
- Ejecucion automatica en CUDA, Apple MPS o CPU.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Aprendizaje e investigacion sobre entrenamiento de modelos de difusion: el modelo sirve como caso de estudio reproducible para entender como se entrena un generador texto-a-imagen desde cero, con codigo de arquitectura (`model.py`) y generacion (`generate.py`) incluidos en el repositorio.
- Generacion de miniaturas decorativas de baja resolucion: para iconos, placeholders o fondos de 64x64 en prototipos de interfaz donde no se requiere realismo ni detalle fino.
- Experimentos academicos de rectified flow: permite estudiar el comportamiento de objetivos rectified flow con prediccion de velocidad y classifier-free guidance en un modelo pequeno y entrenable en hardware de consumo.
- Pruebas de pipelines de generacion condicionada por texto: util para validar infraestructura de tokenizacion BPE, muestreo Euler y escalado de salida antes de pasar a modelos mayores.
- Docencia y divulgacion: ejemplo practico de arquitectura transformer + U-Net con atencion cruzada y de gestion de datos con captions automaticos (BLIP-2) sobre un dataset CC-BY.
- Generacion rapida en CPU o Apple Silicon: segun el autor, cuatro imagenes tardan unos 14 segundos en un Mac con Apple Silicon, lo que permite experimentar sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no dispone de puntuacion de calidad de imagen (no hay FID) y que la evaluacion debe hacerse a partir de las muestras publicadas. El unico dato numerico de rendimiento es la perdida de validacion final: 0,0790 (EMA 0,0789).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 98 MB en fp16, por lo que la huella de memoria es muy reducida y cabe en practicamente cualquier GPU.
- GPU de entrenamiento utilizada: una GTX 1660 Ti de 6 GB en fp32, durante aproximadamente 4,3 dias y 850.000 pasos.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo; el autor menciona ejecucion en CUDA, Apple MPS y CPU.
- Opciones de despliegue: el repositorio incluye `generate.py` basado en PyTorch, NumPy, Pillow y tokenizers. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: segun el autor, cuatro imagenes tardan aproximadamente 14 segundos en un Mac con Apple Silicon. No se proporcionan datos de latencia en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos texto-a-imagen, y el modelo es un experimento desde cero de escala muy reducida (49,1M de parametros, 64x64) sin equivalentes directos documentados en la ficha.

## Limitaciones y advertencias

- Resolucion fija de 64x64: ampliar la salida produce imagenes borrosas y suaves.
- Rendimiento pobre en animales (gatos, perros y caballos salen como formas borrosas con colores y entorno aproximados), caras y manos (manchas), objetos concretos ("un bol de fruta" produce platos de comida cocinada, "una taza de cafe" produce boles arremolinados), detalles pequenos, objetos contables y cualquier texto dentro de la imagen.
- Los prompts se siguen de forma laxa: por ejemplo, "una casa blanca con tejado rojo" siempre produce tejado rojo, pero no siempre casa blanca.
- Los captions de entrenamiento son generados por maquina (BLIP-2), por lo que el modelo ha aprendido tambien los habitos y errores de ese captioner.
- El dataset de entrenamiento incluye personas, y el modelo puede generar formas similares a personas (aunque no es bueno en ello).
- No hay filtro de seguridad ni evaluacion detallada de sesgos; el modelo se entreno con fotos publicas ordinarias y puede reflejar sus sesgos.
- Es una vista previa de investigacion a escala de aficionado: el autor desaconseja su uso para cualquier aplicacion que requiera imagenes precisas o realistas de personas u objetos concretos.
- Licencia Apache-2.0 para el modelo, pero las fotografias de entrenamiento pertenecen a sus creadores individuales bajo CC-BY 4.0 y se acreditan a traves del dataset CommonCatalog CC-BY.
- No se proporcionan datos sobre idiomas soportados; los captions de entrenamiento estan en ingles, por lo que los prompts en otros idiomas probablemente funcionen peor.

## Enlaces

- [Hugging Face: VertexAGI/sunstone-image-1-preview](https://huggingface.co/VertexAGI/sunstone-image-1-preview)
- [Dataset CommonCatalog CC-BY](https://huggingface.co/datasets/common-canvas/commoncatalog-cc-by)
- [Vertex AGI](https://vertexagi.dev)
