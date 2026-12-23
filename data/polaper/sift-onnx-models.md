# polaper/sift-onnx-models

## Resumen

`sift-onnx-models` es una coleccion de cuatro modelos de vision por computador en formato ONNX, empaquetados por el autor `polaper` para el proyecto Sift, un organizador de archivos local y offline escrito en .NET 11 con NativeAOT. No se trata de un modelo generativo, sino de un conjunto de clasificadores de imagenes especializados en deteccion de contenido NSFW y clasificacion de ilustracion 2D, anime y manga, optimizados para ejecutarse en CPU con latencias de entre 2,7 y 15,8 ms por imagen.

Los cuatro modelos comparten un contrato de entrada y salida uniforme (`"image"` de forma `float32[1, 3, 384, 384]` en NCHW normalizada a `[-1, 1]`, y `"probs"` de forma `float32[1, N]` con Softmax fusionada en el grafo), lo que permite decodificar, redimensionar y normalizar cada imagen una sola vez para los cuatro clasificadores. El paquete ocupa 37,0 MB frente a los 72,9 MB de los modelos originales, gracias a especializacion de forma estatica a batch 1, eliminacion de metadatos e inicializadores no usados, fusion de grafos de ONNX Runtime y compresion de pesos a FP16.

Su relevancia practica reside en la combinacion de tamano reducido, latencia sub-16 ms en CPU y verificacion de integridad mediante SHA-256 fail-closed, lo que lo hace adecuado para pipelines de moderacion de contenido y clasificacion masiva de archivos en entornos sin GPU. El repositorio no incluye pesos en `safetensors` ni GGUF, y no publica datos de entrenamiento propios: son derivados optimizados de modelos upstream de `deepghs` y `Marqo`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales tipo MobileNetV3 (derivadas de los modelos upstream); no se especifica la arquitectura exacta del detector NSFW general |
| Parametros totales | No disponible (el repositorio publica tamanos de archivo, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | Compresion de pesos a FP16 en `Conv`, `FusedConv`, `MatMul` y `Gemm`; entrada y salida en FP32 |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Mixta: Apache-2.0 (Marqo), MIT (`anime_rating`), OpenRAIL (`anime_real_cls` y `anime_classification`) |
| Formato de pesos | ONNX (grafo optimizado, batch 1 estatico) |

Detalle de los cuatro archivos incluidos:

| Archivo | Funcion | Etiquetas | Tamano original | Tamano optimizado | Latencia CPU | Deriva maxima | Upstream |
|---|---|---|---:|---:|---:|---:|---|
| `anime_real.onnx` | Router 2D/anime vs foto real | `anime`, `real` | 16,82 MB | 8,48 MB | ~2,8 ms | 0,00094 | `deepghs/anime_real_cls` (`mobilenetv3_v1.4_dist`) |
| `anime_cls.onnx` | Clasificador de estilo 2D, manga y UI | `3d`, `bangumi`, `comic`, `illustration`, `not_painting` | 16,84 MB | 8,49 MB | ~2,7 ms | 0,00158 | `deepghs/anime_classification` (`mobilenetv3_v1.5_dist`) |
| `anime_rating.onnx` | Niveles de seguridad 2D/anime/manga | `safe`, `r15`, `r18` | 16,83 MB | 8,48 MB | ~3,3 ms | 0,00063 | `deepghs/anime_rating` (`mobilenetv3_v1_pruned_ls0.1`) |
| `nsfw_general.onnx` | Detector NSFW general y de fotos reales | `nsfw`, `safe` | 22,45 MB | 11,56 MB | ~15,8 ms | 0,00033 | `Marqo/nsfw-image-detection-384` via `KanariKanaru/nsfw-image-detection-384-onnx` |

## Arquitectura y entrenamiento

Los modelos son clasificadores de imagenes convolucionales derivados de pesos upstream ya entrenados; el autor de este repositorio no ha realizado entrenamiento adicional, sino unicamente transformacion de grafos. Los tres clasificadores de `deepghs` corresponden a variantes de MobileNetV3 (`mobilenetv3_v1.4_dist`, `mobilenetv3_v1.5_dist` y `mobilenetv3_v1_pruned_ls0.1`), mientras que el detector NSFW general proviene de `Marqo/nsfw-image-detection-384` a traves de una conversion previa a ONNX.

Las optimizaciones aplicadas, reproducibles mediante `tools/strip_models.py` del repositorio `AlPeFe/sift`, son: especializacion de forma estatica a batch 1 (`[1, 3, 384, 384]`), eliminacion de metadatos, docstrings e inicializadores no usados, fusion extendida de grafos de ONNX Runtime (`Conv+BN`, `FusedConv`, `MatMul+Add`) y compresion FP16 de los pesos de capas convolucionales y matriciales. El resultado es una reduccion del 49,3 % del tamano total con una deriva maxima de probabilidad inferior al 0,16 % respecto a los modelos FP32 originales.

La salida Softmax esta fusionada dentro del grafo, de modo que el consumidor recibe directamente probabilidades normalizadas. Cada archivo incluye su digest SHA-256 en `manifest.json`, que el runtime de Sift verifica en modo fail-closed antes de cargar el modelo.

## Capacidades

- Clasificacion binaria de imagenes en `anime` o `real` para enrutar el procesamiento posterior.
- Clasificacion de estilo 2D en cinco categorias: `3d`, `bangumi`, `comic`, `illustration` y `not_painting`.
- Clasificacion de niveles de seguridad en contenido 2D/anime/manga: `safe`, `r15` y `r18`.
- Deteccion binaria de contenido NSFW en imagenes reales y generales: `nsfw` y `safe`.
- Inferencia en CPU con latencias de 2,7 a 15,8 ms por imagen en batch 1.
- Contrato de E/S uniforme entre los cuatro modelos, con una unica decodificacion, redimensionado y normalizacion por imagen.
- Verificacion de integridad criptografica de los pesos mediante SHA-256.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Moderacion de contenido en plataformas de imagenes: `nsfw_general.onnx` clasifica fotos reales en `nsfw` o `safe` en aproximadamente 15,8 ms por imagen en CPU, lo que permite filtrar lotes grandes sin GPU antes de la publicacion.
- Organizacion automatica de bibliotecas de archivos: Sift usa `anime_real.onnx` para separar ilustraciones de fotografias y enrutar cada archivo a la carpeta correspondiente, con un coste de 2,8 ms por imagen.
- Clasificacion de colecciones de manga y doujinshi: `anime_cls.onnx` distingue `comic`, `illustration`, `bangumi`, `3d` y `not_painting`, lo que permite etiquetar y ordenar bibliotecas mixtas de imagenes 2D.
- Filtrado por franjas de edad en foros o comunidades de arte: `anime_rating.onnx` asigna niveles `safe`, `r15` o `r18`, util para aplicar politicas de visibilidad o avisos de contenido en ilustraciones.
- Pipeline de preprocesado en aplicaciones de escritorio offline: al compartir el mismo tensor de entrada `[1, 3, 384, 384]`, una aplicacion .NET puede ejecutar los cuatro clasificadores sobre la misma imagen normalizada sin repetir el preprocesado.
- Clasificacion masiva en servidores sin GPU: la combinacion de modelos de 8,5 a 11,6 MB y latencias de milisegundos permite procesar miles de imagenes por minuto en CPU, con verificacion de integridad previa a la carga.
- Control de calidad en ingesta de datasets de imagenes: usar los cuatro clasificadores en secuencia para etiquetar automaticamente un corpus con estilo, origen (2D o real) y nivel de seguridad antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son las latencias de inferencia en CPU y la deriva maxima de probabilidad respecto a los modelos FP32 originales, recogidas en la tabla de especificaciones tecnicas.

## Requisitos de hardware

- VRAM estimada: no aplica en ejecucion CPU; en caso de ejecucion con ONNX Runtime en GPU, los modelos ocupan entre 8,48 y 11,56 MB de pesos, por lo que caben en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: no se especifican; el diseno esta orientado a CPU (`cpu-optimized`).
- Compatibilidad con GPU de consumo: si, cualquier GPU de consumo puede alojar los cuatro modelos simultaneamente con holgura.
- Opciones de despliegue: ONNX Runtime (con las fusiones extendidas usadas en la optimizacion), integracion nativa en Sift (.NET 11 NativeAOT); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de clasificacion de imagenes.
- Latencia estimada en CPU: ~2,7 ms (`anime_cls`), ~2,8 ms (`anime_real`), ~3,3 ms (`anime_rating`) y ~15,8 ms (`nsfw_general`) por imagen en batch 1.
- Throughput estimado: no disponible de forma explicita; a partir de las latencias publicadas, los tres clasificadores 2D rondarian cientos de imagenes por segundo por nucleo en batch 1, y el detector NSFW general decenas por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sift-onnx-models` (este paquete) | 4 clasificadores ONNX optimizados | 37,0 MB total (8,48-11,56 MB por archivo) | 384x384 RGB, batch 1 | Mixta (Apache-2.0, MIT, OpenRAIL) | Hugging Face, ONNX |
| `deepghs/anime_real_cls` | Clasificador 2D vs real | 16,82 MB | No disponible en la informacion | OpenRAIL | Hugging Face |
| `deepghs/anime_classification` | Clasificador de estilo 2D | 16,84 MB | No disponible en la informacion | OpenRAIL | Hugging Face |
| `deepghs/anime_rating` | Clasificador de niveles de seguridad 2D | 16,83 MB | No disponible en la informacion | MIT | Hugging Face |
| `Marqo/nsfw-image-detection-384` | Detector NSFW general | 22,45 MB | 384x384 | Apache-2.0 | Hugging Face |

Frente a los modelos upstream, este paquete reduce el tamano total en un 49,3 % (de 72,9 MB a 37,0 MB), fija un contrato de E/S comun y anade verificacion SHA-256, a cambio de restringir la forma de entrada a batch 1 estatico y de introducir una deriva maxima de probabilidad de 0,00158.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion NSFW y de niveles de edad, sin metricas publicadas de precision o recall.
- La forma de entrada esta fijada a batch 1 estatico (`[1, 3, 384, 384]`); no se puede procesar un lote de imagenes en una sola llamada sin reexportar el grafo.
- La compresion FP16 introduce una deriva de probabilidad de hasta 0,00158 respecto a los modelos FP32 originales, relevante en umbrales de decision muy ajustados.
- Las licencias son mixtas y dependen del modelo: OpenRAIL para `anime_real.onnx` y `anime_cls.onnx`, MIT para `anime_rating.onnx` y Apache-2.0 para `nsfw_general.onnx`; el uso comercial debe respetar la licencia de cada archivo y las restricciones de uso de OpenRAIL.
- No se especifican los datos de entrenamiento, la composicion de los datasets ni el proceso de ajuste de los modelos upstream.
- El repositorio figura con 0 descargas y 0 likes y un tamano de repo de 0,0 GB en el momento de la consulta, lo que sugiere que los archivos pueden no estar subidos o que la metadata no esta actualizada.
- El modelo no procesa texto ni idiomas; cualquier capacidad multilingue es inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/polaper/sift-onnx-models
- Proyecto Sift: https://github.com/AlPeFe/sift
- Modelo upstream `deepghs/anime_real_cls`: https://huggingface.co/deepghs/anime_real_cls
- Modelo upstream `deepghs/anime_classification`: https://huggingface.co/deepghs/anime_classification
- Modelo upstream `deepghs/anime_rating`: https://huggingface.co/deepghs/anime_rating
- Modelo upstream `Marqo/nsfw-image-detection-384`: https://huggingface.co/Marqo/nsfw-image-detection-384
- Conversion ONNX de `KanariKanaru/nsfw-image-detection-384`: https://huggingface.co/KanariKanaru/nsfw-image-detection-384-onnx
