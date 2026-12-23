# NeoChen1024/siglip2-so400m-patch16-naflex-picurate

## Resumen

SigLIP 2 SO400M Patch16 NaFlex en formato W8A8 INT8 es una version cuantizada y empaquetada del modelo multimodal de Google `google/siglip2-so400m-patch16-naflex`, preparada por NeoChen1024 para el motor de inferencia nativo en CPU x86-64 `picurate-cpu`. El modelo original es un encoder de vision y texto que produce embeddings conjuntos para tareas de feature extraction, como recuperacion imagen-texto, clasificacion zero-shot y busqueda semantica multimodal.

La relevancia de este repositorio radica en que permite ejecutar un modelo de mas de 1.100 millones de parametros en CPU sin GPU, gracias a una cuantizacion W8A8 (pesos INT8 simetricos por fila y activaciones dinamicas asimetricas por token) con SmoothQuant, weight clipping y GPTQ. El paquete pesa aproximadamente 1,97 GiB en disco, frente a los 6,7 GB del repositorio completo del Hub, lo que facilita su despliegue en entornos con recursos limitados.

El modelo soporta dos ramas: `main` con precision W8A8 INT8 (por defecto) y `fp32` con pesos de referencia empaquetados en FP32 para verificar precision. La verificacion en holdout reportada por el autor muestra similitud coseno media superior a 0,998 frente a los pesos FP32 en todos los casos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder dual, variante SO400M Patch16 NaFlex) |
| Parametros totales | 1.137.036.672 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 INT8 (pesos INT8 simetricos por fila, activaciones uint8/int8 dinamicas por token); rama alternativa FP32 |
| Idiomas soportados | No disponible (la calibracion incluye textos en ingles, chino y japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1,94 GiB) |

## Arquitectura y entrenamiento

El modelo base es `google/siglip2-so400m-patch16-naflex`, un encoder de vision y texto de la familia SigLIP 2 con tamano SO400M, parches de 16x16 y soporte NaFlex (resolucion flexible). La arquitectura combina un encoder de imagenes de tipo Vision Transformer con un encoder de texto, entrenados de forma conjunta para alinear representaciones de imagen y texto en un espacio comun mediante una funcion de perdida de tipo sigmoide (SigLIP).

La version distribuida en este repositorio no ha sido reentrenada: es un repackaging cuantizado del modelo original de Google (revision `cc24074f717b612951c2dead130904ab9b65a81e`). La cuantizacion aplica SmoothQuant con 108 grupos pre-norm plegados y 97 grupos smooth explicitos, seguido de GPTQ con weight clipping, que segun el autor mejora 529.075 de 543.456 filas (97,4%). La calibracion se realizo con 96 imagenes y 128 textos, con un conjunto de holdout de 32 imagenes y 32 textos extraidos de `nlphuji/flickr30k`, `HuggingFaceM4/COCO` y `wikimedia/wikipedia` (ingles, chino y japones).

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio vectorial compartido.
- Recuperacion imagen-texto y texto-imagen (image-text retrieval) mediante similitud coseno.
- Clasificacion zero-shot de imagenes usando prompts textuales.
- Busqueda semantica multimodal sobre colecciones de imagenes y textos.
- Soporte de resolucion flexible de imagen mediante NaFlex (parches de 16x16).
- Inferencia en CPU x86-64 con aceleracion AVX2, AVX-512 y VNNI.
- Servidor HTTP y Unix-socket integrado en `picurate-cpu` para despliegue local.
- No dispone de generacion de texto autoregresiva, tool calling ni modo de razonamiento: es un modelo de extraccion de caracteristicas.

## Casos de uso

- Recuperacion de imagenes por descripcion textual: se codifican las imagenes de un catalogo con el encoder visual y las consultas con el encoder de texto; la busqueda se resuelve por similitud coseno en el espacio comun, con la ventaja de ejecutarse integramente en CPU.
- Clasificacion zero-shot de imagenes en entornos sin GPU: se generan prompts textuales por clase y se asigna a cada imagen la clase con mayor similitud, adecuado para servidores de bajo coste o dispositivos edge.
- Moderacion y etiquetado automatico de contenido visual: el modelo permite filtrar imagenes por categorias definidas mediante texto sin necesidad de reentrenar un clasificador.
- Deduplicacion y agrupacion de imagenes: los embeddings permiten detectar imagenes visualmente cercanas o duplicadas en grandes repositorios mediante indexacion vectorial.
- Busqueda multimodal en bases documentales: combinando los embeddings de texto e imagen se puede construir un indice unificado para localizar figuras, capturas o ilustraciones a partir de consultas en lenguaje natural.
- Verificacion de alineacion imagen-texto en pipelines de datos: el modelo puntua la coherencia entre pares imagen-descripcion, util para curar datasets de entrenamiento o auditar catalogos de producto.
- Servicio local de embeddings en CPU: el servidor HTTP de `picurate-cpu` permite exponer el modelo en una red interna sin dependencias de GPU ni servicios en la nube.

## Benchmarks y rendimiento

El autor publica resultados de verificacion de la cuantizacion frente a los pesos FP32 empaquetados (similitud coseno en el conjunto de holdout):

| Caso de holdout | Muestras | Coseno medio | Coseno minimo |
|---|---:|---:|---:|
| `holdout_img_s1024` | 16 | 0,999220 | 0,998687 |
| `holdout_img_s256` | 16 | 0,998242 | 0,996844 |
| `holdout_text` | 32 | 0,998892 | 0,996925 |
| `smoke_fixed` | 5 | 0,998569 | 0,996485 |

No se han publicado resultados de benchmarks estandar (MMLU, Recall@K, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU x86-64 con soporte AVX2, AVX-512 y VNNI (las instrucciones disponibles determinan el rendimiento).
- El paquete W8A8 ocupa aproximadamente 1,97 GiB en disco; la RAM necesaria para cargar el modelo es del orden de 2-3 GB, dependiendo del motor y del batch.
- No requiere GPU; no se han publicado requisitos de VRAM porque el motor `picurate-cpu` es nativo de CPU.
- Despliegue mediante el binario `picurate-cpu` (servidor HTTP/Unix-socket y comando `bench`), distribuido en el repositorio `picurate-toolkit` de GitHub.
- Latencia y throughput estimados: no disponibles (el autor incluye un comando `bench` para medirlos localmente, pero no publica cifras).
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato esta empaquetado especificamente para `picurate-cpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SigLIP 2 SO400M Patch16 NaFlex (W8A8, este repo) | 1.137.036.672 | No disponible | W8A8 INT8, FP32 | Apache-2.0 | Hugging Face, motor `picurate-cpu` |
| `google/siglip2-so400m-patch16-naflex` (original) | 1.137.036.672 | No disponible | FP32/BF16 (original) | Apache-2.0 | Hugging Face, transformers |
| Otros modelos SigLIP 2 (variantes SO400M) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo original de Google, del que este repositorio es una version cuantizada; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de extraccion de caracteristicas: no genera texto ni responde preguntas de forma autoregresiva.
- La cuantizacion INT8 introduce una perdida minima pero medible de similitud coseno (minimo 0,996485 en los casos evaluados); para aplicaciones sensibles a la precision se recomienda la rama `fp32`.
- El modelo esta empaquetado para el motor `picurate-cpu` y no es directamente cargable con `transformers` u otras librerias estandar sin conversion.
- La calibracion se realizo con un conjunto reducido (96 imagenes y 128 textos); el comportamiento en dominios muy alejados de flickr30k, COCO y Wikipedia no esta verificado.
- No se han publicado datos sobre sesgos, tasas de alucinacion (no aplica en un encoder) ni cobertura linguistica detallada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeoChen1024/siglip2-so400m-patch16-naflex-picurate
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Toolkit `picurate-cpu`: https://github.com/NeoChen1024/picurate-toolkit
- Releases del toolkit: https://github.com/NeoChen1024/picurate-toolkit/releases
- Dataset de calibracion: https://huggingface.co/datasets/nlphuji/flickr30k
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceM4/COCO
- Dataset de calibracion: https://huggingface.co/datasets/wikimedia/wikipedia
