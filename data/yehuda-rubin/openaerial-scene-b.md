# Yehuda-Rubin/OpenAerial-Scene-B

## Resumen

OpenAerial-Scene-B es un clasificador multi-etiqueta de escenas en imagenes aereas RGB, desarrollado por Yehuda Rubin bajo el paraguas OpenAerialAI. Se construye como un adaptador LoRA de rango 8 sobre el codificador de vision facebook/dinov2-base, al que anade una cabeza de clasificacion entrenada para predecir combinaciones arbitrarias de 41 etiquetas de escena, ademas de exponer un vector de 1.536 dimensiones para recuperacion y clasificacion posterior. El modelo puntua la imagen completa: no localiza objetos, no los cuenta ni determina su ausencia de forma fiable.

Su relevancia actual radica en que ofrece una alternativa ligera, entrenada sobre fuentes heterogeneas y evaluada tanto en retencion interna (87,12 % de mAP medio en 19.121 imagenes) como en transferencia a fuentes externas (62,87 % en 6.100 imagenes de UOPNOA), con un checkpoint de 1,44 MB que se ejecuta en CPU y debe descargarse junto al backbone DINOv2 Base de 346 MB. La licencia Apache 2.0 permite uso comercial e investigacion sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2 Base congelado) + adaptador LoRA de rango 8 en atencion (queries y values) + cabeza de clasificacion multi-etiqueta |
| Parametros totales | No disponible (checkpoint de 1,44 MB con adaptador y cabeza; backbone DINOv2 Base en repositorio aparte de 346 MB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (entrada de imagen 224 x 224 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiquetas de escena) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema adaptativo: se congela el backbone ViT de DINOv2 Base y se insertan adaptadores LoRA de rango 8 en las proyecciones de query y value de la atencion, junto con una cabeza de clasificacion entrenada para 41 etiquetas. La salida se compone de puntuaciones sigmoidales independientes (una por etiqueta), y el vector de embedding de 1.536 dimensiones se obtiene del backbone. La entrada se convierte a RGB, se redimensiona a 224 x 224 con interpolacion bicubica y se normaliza con estadisticas de ImageNet.

El entrenamiento se realizo mapeando etiquetas de distintas fuentes a un vocabulario comun, muestreando por etiqueta y particion, y usando entropia cruzada binaria ponderada: las ausencias no confirmadas en imagenes con etiquetado debil reciben un peso reducido. Los umbrales de decision se ajustaron sobre datos de validacion, y el checkpoint publicado (version v1) corresponde a la ronda interna 2, variante `degrade`. No se documenta un proceso de RLHF o DPO, ni el numero exacto de tokens o imagenes de entrenamiento mas alla de las cifras de evaluacion.

## Capacidades

- Clasificacion multi-etiqueta de imagenes aereas RGB en un vocabulario de 41 etiquetas de escena.
- Extraccion de embeddings de 1.536 dimensiones para recuperacion semantica y entrenamiento de clasificadores posteriores.
- Puntuacion independiente por etiqueta mediante sigmoides, con umbrales ajustados en validacion y salida "unknown" cuando no se supera ningun umbral.
- Inferencia en CPU sin necesidad de GPU dedicada.
- Evaluacion de transferencia a conjuntos externos (BigEarthNet v2) mediante regresion logistica sobre caracteristicas congeladas.
- Capacidad multilingue: el modelo esta etiquetado para ingles; las etiquetas y la documentacion se presentan en ese idioma.

## Casos de uso

- Catalogacion y etiquetado masivo de archivos de imagenes aereas: se procesan mosaicos RGB de 224 x 224 con la cabeza de 41 etiquetas para generar metadatos de escena y alimentar un indice de busqueda geospatial.
- Recuperacion de imagenes por similitud: los embeddings de 1.536 dimensiones permiten construir un indice vectorial y recuperar escenas comparables a partir de una imagen o de una consulta descrita por etiquetas.
- Etiquetado previo para entrenamiento de modelos de deteccion: el clasificador a nivel de escena se emplea como filtro para seleccionar o descartar recortes antes de etiquetar objetos de forma manual.
- Monitorizacion de cambios en tiles correlacionados: comparando embeddings entre fechas se pueden detectar variaciones de escena en series temporales, siempre que se valide en el sensor y la region de uso.
- Clasificacion exploratoria con recursos limitados: el checkpoint de 1,44 MB mas el backbone de 346 MB puede ejecutarse en equipos sin GPU, por ejemplo en un portatil o en un nodo de CPU para prototipado.
- Punto de partida para ajuste especifico: al ser un adaptador LoRA sobre DINOv2, un equipo puede entrenar sus propios adaptadores y cabezas sobre etiquetas propias y comparar la transferencia con la evaluacion publicada en BigEarthNet v2.
- Filtrado para la construccion de datasets equilibrados: la salida multi-etiqueta con umbrales permite seleccionar muestras positivas para etiquetas con pocos ejemplos, como Mangrove o Estuary, aunque debe revisarse su fiabilidad dada su AP baja.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Particion retenida de las fuentes de entrenamiento (19.121 imagenes) | mAP medio | 87,12 % |
| Validacion con seis corrupciones de imagen (media) | mAP medio | 82,70 % |
| UOPNOA (6.100 imagenes de fuente separada) | mAP medio | 62,87 % |
| BigEarthNet v2, sonda lineal (micro-AP) | micro-AP | 81,76 % (IC 95 %: 81,08-82,31 %) |
| BigEarthNet v2, 5 vecinos mas cercanos | micro-AP | 69,81 % (IC 95 %: 68,90-70,51 %) |

En la evaluacion local de BigEarthNet v2, el modelo ocupa la posicion 8 de 107 en sonda lineal y la 7 de 99 en 5 vecinos, por detras de configuraciones como DEO Swin RGB (83,66 % / 72,11 %), DINOv3 ViT-L/16 SAT (83,42 % / 71,12 %) y TerraMind v1 Large RGB (83,27 %). El candidato interno anterior obtenia 87,97 %, 81,45 % y 61,72 % en las tres evaluaciones internas, y 81,33 % / 68,36 % en BigEarthNet v2; la version publicada se selecciono por su mejor robustez media y transferencia. El rendimiento por etiqueta varia ampliamente: Mangrove alcanza 17,22 % de AP con 53 positivos y Estuary 36,02 % con 121 positivos. La etiqueta Landslide carece de ejemplos positivos en test.

## Requisitos de hardware

- Inferencia en CPU viable: la model card indica explicitamente ejecucion en CPU con Python 3.13 y dependencias de `huggingface_hub`; el checkpoint publicado ocupa 1,44 MB y el backbone DINOv2 Base 346 MB.
- VRAM estimada: no disponible en la informacion proporcionada; no debe inferirse a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponibles en la documentacion; el modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer con memoria suficiente para DINOv2 Base.
- Opciones de despliegue: el repositorio incluye un cargador propio (`scene.py`) con clase `Scene` y dependencias en `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un codificador de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (micro-AP en BENV2, sonda lineal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAerial-Scene-B | DINOv2 Base + LoRA rango 8 y cabeza (1,44 MB) | Imagen 224 x 224 | 81,76 % (posicion 8/107 local); 5-NN 69,81 % | Apache 2.0 | Hugging Face |
| DEO Swin RGB | No disponible | No disponible | 83,66 % (posicion 1 local) | No disponible | Referencia en snapshot de geo-eval-harness |
| DINOv3 ViT-L/16 SAT | No disponible | No disponible | 83,42 % (posicion 2 local) | No disponible | Referencia en snapshot de geo-eval-harness |
| GeoRSCLIP ViT-H/14 | No disponible | No disponible | 83,08 % (posicion 5 local) | No disponible | Referencia en snapshot de geo-eval-harness |

Las cifras comparativas proceden de la instantanea fijada del repositorio TorchGeo geo-eval-harness y son comparaciones locales con un conjunto de referencia fijo, sin envio a un leaderboard oficial; pequenas diferencias pueden deberse a variabilidad de muestreo.

## Limitaciones y advertencias

- El modelo puntua la imagen completa: no localiza objetos, no los cuenta ni puede establecer su ausencia.
- Las puntuaciones son sigmoides independientes y no estan calibradas; "unknown" solo significa que no se supero ningun umbral.
- Rendimiento por etiqueta muy desigual: Mangrove 17,22 % de AP con 53 positivos, Estuary 36,02 % con 121 positivos; Landslide no tiene positivos en test.
- Los mosaicos cercanos pueden estar correlacionados y nombres de archivo distintos no garantizan escenas geograficamente independientes; la validacion debe hacerse por sensor, region y estacion.
- La transferencia a fuentes externas cae hasta 62,87 % en UOPNOA; es imprescindible validar antes de desplegar en produccion.
- Las ausencias no confirmadas en imagenes con etiquetado debil tienen peso reducido, lo que introduce incertidumbre en las predicciones negativas.
- Las bandas cientificas en bruto deben prepararse como RGB visible antes de la inferencia.
- La licencia Apache 2.0 no impone restricciones adicionales conocidas para uso comercial, pero el backbone DINOv2 Base se descarga por separado y debe revisarse su propia licencia.
- El alcance del recuento de parametros no esta verificado; no se deben derivar estimaciones de memoria o VRAM de el.
- El identificador interno `openaerial_scene_b_v2` permanece en las salidas de benchmark sin modificar por trazabilidad; la version publica es v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-Scene-B
- Backbone DINOv2 Base (version fijada): https://huggingface.co/facebook/dinov2-base/tree/f9e44c814b77203eaa57a6bdbbd535f21ede1415
- Snapshot del evaluador TorchGeo geo-eval-harness: https://github.com/torchgeo/geo-eval-harness/tree/8eba26a478df90a393275782ea2ceb78ea3479e2
- Resultados publicados en el snapshot: https://github.com/torchgeo/geo-eval-harness/tree/8eba26a478df90a393275782ea2ceb78ea3479e2/results/models
- Dataset BigEarthNet v2 (BENV2): https://huggingface.co/datasets/aialliance/benv2/tree/20ac91314d2959d585faef744e07a2beb219759d
