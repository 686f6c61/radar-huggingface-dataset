# porasnagar/djq

## Resumen

DJQ es un contador de multitudes basado en mapas de densidad, desarrollado por el autor porasnagar y descrito en el articulo *DJQ: Counting Crowds at Native Resolution* (en revision en el momento de publicacion). El modelo parte de un backbone DINOv3 ViT-H+/16 congelado (facebook/dinov3-vith16plus-pretrain-lvd1689m) al que se anaden adaptadores LoRA de rango 16 en las proyecciones query, key, value y output de cada capa de atencion, junto con un pequeno decodificador convolucional. El repositorio publicado contiene unicamente los adaptadores, el decodificador y sus normas, unos 33 MB por variante; el backbone debe descargarse por separado aceptando la licencia de Meta.

El modelo resuelve el conteo de personas en imagenes mediante la estimacion de un mapa de densidad, no mediante deteccion de individuos. Se entrena sobre las particiones de entrenamiento de cinco benchmarks publicos de conteo de multitudes (SHA, SHB, UCF-QNRF, JHU-Crowd++ y NWPU-Crowd) y se evalua leyendo las imagenes a su resolucion nativa en teselas de 768 pixeles. Es relevante por su enfoque en resolucion nativa y por el analisis de sensibilidad a las transformaciones del fichero de imagen que documenta el autor.

El repositorio tiene un tamano total de 46,6 GB porque incluye un archivo de experimentos previos (98 ejecuciones con backbones DINO y LoRA, unos 23 GB), partes entrenadas de un sistema DJQ mayor y un Qwen2.5-VL con adaptador fusionado (unos 15 GB). Para usar el contador solo se necesitan los cinco ficheros principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-H+/16 congelado + adaptadores LoRA (rango 16) en q, k, v y output de cada capa de atencion + decodificador convolucional |
| Parametros totales | No disponible (los ficheros publicados contienen solo adaptadores y decodificador, unos 33 MB por variante; el backbone ViT-H+/16 se descarga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (vision; procesamiento por teselas de 768 pixeles, imagenes de NWPU-Crowd limitadas a 2048 pixeles en el lado largo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (licencia de DINOv3 de Meta); los datasets de entrenamiento tienen sus propias licencias, varias solo para investigacion |
| Formato de pesos | safetensors (adaptadores y decodificador); backbone en el repositorio de Facebook |

Variantes publicadas:

| Fichero | Nombre en el paper | Imagenes de entrenamiento | Recortes nativos | Semilla | Pasos |
|---|---|---|---|---|---|
| joint_n | Joint-N | todas las particiones de train de SHA, SHB, UCF-QNRF, JHU-Crowd++, NWPU-Crowd | 30% | 0 | 21.000 |
| joint_r | Joint-R | las mismas cinco particiones | ninguno | 0 | 21.000 |
| joint_r2 | Joint-R, segunda ejecucion | las mismas cinco particiones | ninguno | 1 | 21.000 |
| half_n | Half-N | mitad de cada particion (fold A) | 30% | 0 | 10.500 |
| half_r | Half-R | mitad de cada particion (fold A) | ninguno | 0 | 10.500 |

## Arquitectura y entrenamiento

La arquitectura combina un backbone ViT-H+/16 de DINOv3 congelado con adaptadores LoRA de rango 16 insertados en las proyecciones query, key, value y output de todas las capas de atencion, mas un decodificador convolucional ligero que produce el mapa de densidad. Solo se entrenan los adaptadores, el decodificador y las normas asociadas; el backbone permanece intacto. El entrenamiento usa recortes de las imagenes: en las variantes Joint-N y Half-N el 30% de los recortes se cortan sin remuestreo (resolucion nativa) y el resto se redimensionan; en las variantes Joint-R y Half-R todos los recortes se redimensionan. Las ejecuciones Joint-R y Joint-R (seed 1) se diferencian tambien en el uso de volteos horizontales.

El entrenamiento se realizo sobre las particiones de entrenamiento de cinco datasets publicos de conteo de multitudes: SHA, SHB, UCF-QNRF, JHU-Crowd++ y NWPU-Crowd. Las variantes completas usan 21.000 pasos y las variantes Half usan 10.500. En inferencia, las imagenes de test se leen a su tamano original en teselas de 768 pixeles, con las imagenes de NWPU-Crowd limitadas a 2048 pixeles en el lado largo. El autor indica que las ejecuciones del paper usaron una GPU de 40 GB. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el modelo no genera texto.

## Capacidades

- Conteo de personas en imagenes mediante estimacion de mapas de densidad.
- Extraccion de caracteristicas de imagen (pipeline declarado: image-feature-extraction) heredada del backbone DINOv3.
- Procesamiento a resolucion nativa mediante teselado de 768 pixeles, lo que permite manejar imagenes de gran tamano sin remuestreo global.
- Produccion de un recuento escalar y un mapa de densidad como salida.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision multimodal conversacional, audio ni video.

## Casos de uso

- Analisis de aforo en eventos: el modelo estima la densidad de personas en una fotografia de una multitud y devuelve un recuento, util para comparar la ocupacion estimada con la capacidad declarada de un recinto.
- Investigacion en vision por computador: sirve como punto de partida para estudiar el efecto de la resolucion nativa frente al remuestreo en tareas de conteo, gracias a las variantes Joint-N y Joint-R que aislan esa variable.
- Monitorizacion de aglomeraciones en espacios publicos a partir de imagenes fijas: el mapa de densidad permite identificar zonas de mayor concentracion sin identificar a individuos.
- Evaluacion comparativa de metodos de conteo: las cinco variantes publicadas (con y sin recortes nativos, con distintas semillas y volumenes de datos) permiten reproducir experimentos de ablacion sobre los mismos datasets.
- Analisis de imagenes aereas o de gran formato: el teselado de 768 pixeles y el limite de 2048 pixeles para NWPU-Crowd permiten procesar imagenes de alta resolucion sin redimensionarlas globalmente.
- Docencia y validacion de pipelines de conteo: el codigo de `count.py` y `dino_counter.py` facilita montar un flujo completo de descarga de pesos, construccion del contador e inferencia sobre una imagen.
- Estudios de sensibilidad a la codificacion de imagen: el autor documenta que un cambio del 2% en el redimensionado o una recodificacion de JHU-Crowd++ altera el MAE en mas de diez cabezas, lo que convierte al modelo en herramienta para analizar la robustez frente a artefactos de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper *DJQ: Counting Crowds at Native Resolution* (en revision) y al repositorio de GitHub para los resultados numericos y el registro de ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que las ejecuciones del paper usaron una GPU de 40 GB, lo que sugiere que el backbone ViT-H+/16 a resolucion nativa con teselado de 768 pixeles requiere memoria significativa.
- GPU recomendadas: A100 de 40 GB (usada en el paper); no se documentan otras configuraciones.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano del backbone ViT-H+/16 y el procesamiento por teselas hacen probable que las GPU de consumo con poca VRAM no sean suficientes sin cuantizacion, que no se documenta.
- Opciones de despliegue: el flujo oficial usa PyTorch, transformers, safetensors, huggingface_hub y Pillow mediante `count.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni comparaciones con otros contadores de multitudes, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los recuentos dependen de como se genero el fichero de imagen: redimensionar un 2% altera los conteos de los modelos entrenados solo con recortes redimensionados, y una copia recodificada de JHU-Crowd++ cambia el MAE en mas de diez cabezas. El autor pide indicar que copia de cada dataset se uso.
- Entrenado sobre datasets publicos cuyas licencias aplican; varias permiten solo uso de investigacion. Los pesos deben usarse para investigacion.
- El contador devuelve un recuento y un mapa de densidad, no la posicion ni la identidad de ninguna persona.
- No se ha probado en video, de noche ni en entornos distintos a los cinco datasets de entrenamiento.
- La licencia dinov3-license condiciona el uso del backbone, que debe descargarse por separado aceptando la licencia de Meta.
- El repositorio incluye material de archivo (experimentos previos, partes de un sistema mayor y un Qwen2.5-VL fusionado) que el autor describe como instantaneas de investigacion no ajustadas ni soportadas; no deben confundirse con los cinco ficheros principales.
- Riesgo de sesgo: no se documenta en la informacion disponible un analisis de sesgos por demografia, iluminacion u otras condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/porasnagar/djq
- Backbone DINOv3 ViT-H+/16: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Codigo, recuentos por imagen y registro de ejecuciones: https://github.com/porasnagar/djq
