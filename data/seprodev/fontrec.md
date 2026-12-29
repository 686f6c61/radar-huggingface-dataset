# seproDev/fontrec

## Resumen

fontrec es un modelo de extraccion de caracteristicas visuales orientado al reconocimiento e identificacion de tipografias (font recognition), desarrollado por el usuario seproDev. Convierte una imagen que contiene una linea de texto en un vector de 512 dimensiones, de modo que imagenes renderizadas con la misma tipografia o tipografias similares producen vectores proximos en el espacio de embeddings. La identificacion se realiza por comparacion contra un indice de vectores construido a partir de las fuentes que el usuario aporte.

El modelo no incluye un catalogo de tipografias ni fuentes: el indice se genera localmente indexando ficheros `.ttf`, `.otf`, `.ttc` y `.otc`, lo que permite anadir fuentes nuevas sin reentrenar. Esta disenado para texto presente en videos (rotulos, tarjetas de titulo, subtitulos), por lo que tolera contornos, sombras, distorsion y artefactos de compresion. Su relevancia actual radica en que resuelve un problema de recuperacion abierto (identificar la fuente de un texto mostrado en una imagen) mediante metric learning, con una arquitectura compacta de 88 millones de parametros y licencia permisiva.

La arquitectura es ConvNeXt-Base con average pooling global seguido de una capa lineal que proyecta a 512 dimensiones. El entrenamiento cubrio texto en latin, japones, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Base (red neuronal convolucional moderna) con average pooling y capa lineal a 512 dimensiones |
| Parametros totales | 88.092.800 (88M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 128 px de alto x 512 px de ancho, con ventanas para lineas mas largas |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | texto en latin, japones, coreano y chino en el entrenamiento; otros alfabetos sin probar |
| Licencia | Apache 2.0 (pesos preentrenados ConvNeXt de Meta bajo licencia MIT, ver `NOTICE`) |
| Formato de pesos | safetensors (`model.safetensors`, fp16); configuracion del modelo en los metadatos del fichero |
| Dimension del embedding | 512 |
| Pipeline | image-feature-extraction |
| Modelo base | timm/convnext_base.fb_in22k_ft_in1k |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de ConvNeXt-Base preentrenado por Meta (`timm/convnext_base.fb_in22k_ft_in1k`), al que se le anade una capa de average pooling global y una proyeccion lineal hasta un embedding de 512 dimensiones. La entrada tiene una altura fija de 128 px y una anchura de 512 px; las lineas de texto mas largas se dividen en ventanas y sus embeddings se promedian. El entrenamiento empleo una funcion de perdida CosFace sobre aproximadamente 300.000 clases de tipografia, con un enfoque de metric learning.

Los datos de entrenamiento fueron mayoritariamente sinteticos: texto renderizado sobre fotogramas de video, con efectos (contornos, sombras) y degradacion por compresion. Al final del entrenamiento se incorporaron imagenes reales con tipografia conocida. No se menciona el uso de RLHF ni de DPO, ni el numero total de tokens o imagenes empleadas.

## Capacidades

- Extraccion de embeddings visuales de 512 dimensiones para lineas de texto renderizado.
- Identificacion y recuperacion de tipografias por similitud coseno o equivalente en el espacio de embeddings.
- Indexacion local de colecciones de fuentes (`.ttf`, `.otf`, `.ttc`, `.otc`) sin necesidad de reentrenamiento.
- Robustez a efectos presentes en video: contornos, sombras, distorsion y compresion.
- Cobertura de texto en latin, japones, coreano y chino; soporte para otros sistemas de escritura anadiendo lineas de referencia al indice.
- Capacidad de anadir fuentes nuevas y de filtrar opcionalmente por idioma (`latin`, `ja`, `ko`, `zh`).
- No es un modelo generativo: no produce texto ni codigo, y no dispone de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Identificacion de tipografias en fotogramas de video: extraer el fotograma, recortar la linea de texto y consultar el indice de fuentes para obtener las 10 tipografias mas cercanas; es el escenario de diseno del modelo y tolera contornos, sombras y compresion.
- Digitalizacion y catalogacion de carteles o senaletica: a partir de fotografias de rotulos, recuperar las fuentes candidatas frente a un catalogo local de 1,3M de fuentes, con precision Top-1 del 29 % en latin, suficiente como filtro de primera pasada.
- Flujos editoriales y de diseno: indexar las fuentes instaladas en una organizacion y consultar imagenes de referencia para proponer alternativas equivalentes sin reentrenar el modelo.
- Busqueda de fuentes en tiendas o catalogos: comparar imagenes de producto con el indice local; en imagenes de producto de una tienda de fuentes el modelo alcanza un 79 % en Top-1 y un 90 % en Top-20.
- Reconocimiento de tipografia en subtitulos y tarjetas de titulo: al estar entrenado con texto sobre fotogramas de video, es adecuado para automatizar la extraccion de estilos tipograficos en pipelines de analisis de medios.
- Deteccion de tipografias para fines de conformidad de marca: indexar las fuentes corporativas y comprobar si las imagenes publicadas usan fuentes de la familia autorizada.
- Investigacion en metric learning visual: servir como modelo base para experimentos de recuperacion por similitud en un dominio especializado (glifos) con un backbone ConvNeXt-Base de referencia.

## Benchmarks y rendimiento

Exactitud de recuperacion del autor sobre imagenes reales consultadas frente a 1,3 millones de fuentes (las copias renombradas de la fuente correcta cuentan como acierto):

| Imagenes | Top 1 | Top 5 | Top 20 |
|---|---|---|---|
| Japones, coreano, chino | 64 % | 80 % | 86 % |
| Latin | 29 % | 45 % | 58 % |
| Imagenes de producto de una tienda de fuentes | 79 % | 87 % | 90 % |

El autor indica que el latin es dificil porque muchas tipografias son muy parecidas entre si, y que una coleccion de fuentes mas pequena mejora los resultados. No se han publicado datos de benchmarks estandar (MMLU, HumanEval, GSM8K y similares), que no aplican a un modelo de extraccion visual.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un ConvNeXt-Base de 88M de parametros en fp16, el modelo ocupa aproximadamente 0,18 GB de pesos; con activaciones y procesamiento por lotes de imagenes de 128 x 512 px cabe en menos de 1 GB de VRAM en la practica.
- GPU recomendadas: no requiere GPU de datacenter; cualquier GPU consumer moderna es suficiente. A100, H100, RTX 4090, RTX 3090, RTX 4080 o incluso RTX 3060 ejecutan el modelo sin problemas.
- CPU: puede ejecutarse en CPU para volumenes bajos, aunque la indexacion de colecciones de fuentes de gran tamano conviene hacerla en GPU.
- Opciones de despliegue: el repositorio incluye un script CLI (`fontrec.py`) con comandos `index` y `query`; puede servirse mediante `timm` y PyTorch, o exportarse a ONNX u otros formatos por parte del usuario (no se publican conversiones oficiales).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos publicos equivalentes de reconocimiento de tipografias por metric learning en la informacion disponible. Como referencia de backbone y tamano se compara con el modelo base y alternativas genericas de extraccion visual:

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seproDev/fontrec | 88M | Imagen 128 x 512 px, ventanas para lineas largas | Extraccion de embeddings de texto para identificacion de tipografia | Apache 2.0 | Hugging Face (`seproDev/fontrec`) |
| timm/convnext_base.fb_in22k_ft_in1k | ~88,6M (backbone de referencia) | Imagen 224 x 224 px tipica | Clasificacion y extraccion de caracteristicas de imagen genericas | MIT (Meta) | Hugging Face t inm / timm |
| Modelos de identificacion de fuente basados en OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Texto muy pequeno (por debajo de aproximadamente 24 px de alto) y texto vertical fueron los casos menos precisos en las pruebas del autor.
- Letras con acentos apilados, como en vietnamita, apenas estaban presentes en el texto de entrenamiento.
- Alfabetos no cubiertos (cirilico, arabe, tailandes y otros) no han sido probados.
- La precision en latin es baja (29 % Top-1) frente a una coleccion de 1,3M de fuentes; el modelo devuelve listas de candidatas y una coleccion mas pequena mejora la exactitud.
- El modelo no incluye catalogo de fuentes: requiere que el usuario construya y mantenga un indice local de vectores.
- El recorte debe limitarse a una unica linea de texto; este requisito afecta mas al resultado que cualquier otro parametro.
- No es un modelo generativo ni de razonamiento: no debe usarse para tareas de texto, codigo, agentes o tool calling.
- Riesgo de confusion entre tipografias muy similares, especialmente en latin.
- Licencia Apache 2.0: permite uso comercial con atribucion; los pesos ConvNeXt preentrenados son de Meta bajo MIT y deben conservarse los avisos correspondientes (`NOTICE`).
- No se proporcionan garantias de rendimiento en produccion ni datos de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/seproDev/fontrec
- Modelo base ConvNeXt-Base: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
