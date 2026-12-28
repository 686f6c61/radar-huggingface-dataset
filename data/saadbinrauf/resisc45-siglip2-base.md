# saadbinrauf/resisc45-siglip2-base

## Resumen

resisc45-siglip2-base es un modelo de clasificacion de imagenes desarrollado por el usuario de Hugging Face saadbinrauf, consistente en un fine-tuning del encoder de vision de google/siglip2-base-patch16-224 (ViT base con parches de 16x16 y resolucion de entrada de 224x224, unos 92,9 millones de parametros) sobre el dataset timm/resisc45 (NWPU-RESISC45) para clasificar escenas de teledeteccion en 45 clases de uso del suelo.

El modelo resuelve la clasificacion de tiles aereos o satelitales en categorias como aeropuerto, puerto, campo de aviacion, rio, bosque o zona residencial, y su aportacion principal es triple: licencia Apache-2.0 (heredada del backbone), una auditoria de robustez frente a siete condiciones de perturbacion (brillo, desenfoque gaussiano, compresion JPEG y reescalado) y una exportacion ONNX en FP16 con entradas y salidas en float32 lista para ejecutarse en navegador. Ademas, segun el autor, ninguno de los diez modelos mas descargados con la etiqueta resisc45 en el Hub publicaba exportacion ONNX en el momento de la publicacion, lo que sitúa esta variante como una opcion de despliegue fuera de PyTorch.

Es relevante ahora porque combina un backbone actual (SigLIP 2) con artefactos de produccion verificados (paridad numerica frente a PyTorch y latencia medida en CPU), algo poco comun en modelos de nicho de teledeteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP 2, patch 16x16, 224x224) como encoder de clasificacion de imagenes |
| Parametros totales | 92.918.829 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 224x224 RGB) |
| Tipos de cuantizacion | FP16 (exportacion ONNX); pesos safetensors en punto flotante |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model_fp16.onnx) |
| Numero de clases | 45 |
| Tamano del repositorio | 3,9 GB |
| Modelo base | google/siglip2-base-patch16-224 |

## Arquitectura y entrenamiento

El modelo reutiliza unicamente el encoder de vision de SigLIP 2 en configuracion base (parches de 16x16 sobre imagenes de 224x224), sobre el que se anade una cabeza de clasificacion de 45 clases. El pipeline declarado es image-classification y la libreria de referencia es transformers; los pesos completos suman 92,9 millones de parametros, coherente con un ViT-B/16. La exportacion ONNX emplea un envoltorio de E/S en FP32 (denominado Method B, FP32IOHalfWrapper) con opset 17, un unico fichero de 171,92 MB sin sidecar `.data`, tensor de entrada `pixel_values` de forma `['batch', '3', '224', '224']` en float32 y tensor de salida `logits` de forma `['batch', '45']` en float32.

El fine-tuning se realizo sobre timm/resisc45, cuyas imagenes son tiles RGB de 256x256 redimensionados a 224x224. La model card no documenta el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se emplearon tecnicas de ajuste como RLHF o DPO (no procede en clasificacion de imagenes). Los detalles de hiperparametros, optimizador o epocas no estan disponibles. La innovacion practica del repositorio no es arquitectonica sino de evaluacion y despliegue: una auditoria de robustez en siete condiciones de perturbacion, matriz de confusion y pares confundidos, y una exportacion ONNX con paridad numerica verificada frente a PyTorch FP32.

## Capacidades

- Clasificacion de imagenes en 45 clases de escenas aereas y satelitales: airplane, airport, baseball diamond, basketball court, beach, bridge, chaparral, church, circular farmland, cloud, commercial area, dense residential, desert, forest, freeway, golf course, ground track field, harbor, industrial area, intersection, island, lake, meadow, medium residential, mobile home park, mountain, overpass, palace, parking lot, railway, railway station, rectangular farmland, residential, river, roundabout, runway, sea ice, ship, snowberg, sparse residential, stadium, storage tank, tennis court, terrace, thermal power station y wetland.
- Salida de logits por clase (45) apta para aplicar softmax, top-k y umbrales de confianza.
- Ejecucion en transformers (`pipeline("image-classification")`) y en ONNX Runtime, con E/S en float32 compatible con navegador.
- Robustez medida frente a variaciones de brillo (0,5x y 1,5x), desenfoque gaussiano r=1,5, compresion JPEG (Q=50 y Q=30) y reduccion de resolucion 128->224.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica).
- No hay soporte de vision mas alla de RGB de 3 canales a 224x224; no contempla bandas multiespectrales.

## Casos de uso

- Clasificacion automatica de catalogo de imagenes satelitales: para archivos de imagenes Sentinel-2 o Planet recortadas en tiles de 256x256, el modelo etiqueta cada tile en una de las 45 clases con 96,60 % de top-1 en test, lo que permite indexar y filtrar grandes volumenes sin etiquetado manual.
- Monitorizacion de cambios de uso del suelo: aplicando el modelo periodicamente sobre la misma cuadricula y comparando etiquetas entre fechas se detectan transiciones (por ejemplo, `forest` a `rectangular_farmland` o `medium_residential` a `dense_residential`), aunque conviene revisar los pares confundidos documentados.
- Deteccion rapida de infraestructura critica en imagenes aereas: clases como `airport`, `runway`, `harbor` o `thermal power station` presentan F1 alto (harbor 0,9930; airplane 0,9941), por lo que es adecuado como primer filtro en pipelines de analisis geoespacial.
- Procesamiento en el navegador del cliente: gracias a la exportacion ONNX FP16 con E/S float32 (171,92 MB, un solo fichero), puede desplegarse en una Static Space de Hugging Face o en una aplicacion web sin backend, manteniendo las imagenes en el dispositivo del usuario.
- Clasificacion en entornos con CPU o sin GPU: la latencia media medida en CPU con ONNX Runtime es de 424,6 ms por imagen, suficiente para procesos por lotes no interactivos: por ejemplo, clasificar 8.000 tiles en aproximadamente una hora en un unico nucleo.
- Etiquetado asistido para entrenamiento de datasets: usar el modelo como pre-etiquetador de imagenes aereas y revisar manualmente solo los casos de baja confianza, acelerando la construccion de conjuntos propios de teledeteccion.
- Control de calidad en ingesta de imagenes JPEG: el modelo mantiene 96,22 % de top-1 con JPEG Q=30 (descenso de 0,22 pp frente a limpio), por lo que tolera imagenes recomprimidas por cadenas de transmision.
- Filtrado previo en pipelines de vision por satelite: descartar tiles que no pertenecen al dominio de interes (por ejemplo, `cloud` o `desert`) antes de pasarlos a modelos mas costosos de segmentacion o deteccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| Top-1 Accuracy (test, n=6.300) | 96,603 % |
| Top-5 Accuracy (test) | 99,921 % |
| Macro F1 | 0,96579 |
| Weighted F1 | 0,9661 |
| Cross-entropy en test | 0,2026 |

Auditoria de robustez (n=1.350, estratificado, 30 imagenes por clase):

| Condicion | Top-1 | Macro F1 | Delta vs limpio |
|---|---|---|---|
| Limpio | 96,44 % | 0,9645 | — |
| Brillo 0,5x | 95,93 % | 0,9593 | -0,52 pp |
| Brillo 1,5x | 95,85 % | 0,9586 | -0,59 pp |
| Desenfoque gaussiano r=1,5 | 95,78 % | 0,9577 | -0,67 pp |
| JPEG Q=50 | 96,30 % | 0,9631 | -0,15 pp |
| JPEG Q=30 | 96,22 % | 0,9623 | -0,22 pp |
| Reduccion 128->224 | 96,30 % | 0,9630 | -0,15 pp |

Clases con mejor F1 y peor F1:

| Grupo | Clases (F1) |
|---|---|
| Mejores 5 | sea_ice (1,0000), airplane (0,9941), harbor (0,9930), island (0,9928), chaparral (0,9925) |
| Peores 5 | palace (0,8671), church (0,9053), dense_residential (0,9153), rectangular_farmland (0,9164), medium_residential (0,9172) |

Pares de confusion mas frecuentes (recuento): church->palace (13), medium_residential->dense_residential (11), palace->church (10), runway->airport (10), terrace->rectangular_farmland (8), rectangular_farmland->terrace (8), railway_station->railway (7), dense_residential->medium_residential (5), wetland->lake (5), sparse_residential->medium_residential (4).

Exportacion ONNX FP16 verificada por el autor: paridad 20/20 con PyTorch FP32 en 20 imagenes de test (diferencia maxima 0,006271; media 0,002844), precision contra ground truth de 19/20 en esas mismas 20 imagenes y latencia media en CPU con ONNX Runtime de 424,6 ms por imagen.

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en ONNX FP16: fichero de 171,92 MB; cabe holgadamente en la memoria de cualquier GPU de consumo o incluso en CPU.
- Inferencia en PyTorch: 92,9 millones de parametros; en FP32 ronda los 0,37 GB de pesos, en FP16 alrededor de 0,19 GB, mas activaciones. El repositorio completo ocupa 3,9 GB.
- GPU recomendadas: no requiere GPU de datacenter; cualquier RTX (por ejemplo RTX 3060 o superior) ejecuta el modelo con margen amplio. No se dispone de datos de latencia en GPU; el unico dato medido es el de CPU (424,6 ms/imagen con ONNX Runtime).
- GPU de consumo: si, cabe en cualquier GPU consumer actual e incluso en integradas con suficiente memoria.
- Opciones de despliegue: transformers (`pipeline`), ONNX Runtime (CPU o CUDA), navegador mediante ONNX Runtime Web o similar (hay demo estatica), y en general cualquier runtime compatible con ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a clasificacion de imagenes.
- Throughput estimado: no disponible en GPU; en CPU, 424,6 ms por imagen equivale a unos 2,35 imagenes por segundo por hilo de ejecucion segun la medicion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Metrica en RESISC45 | Licencia | Exportacion ONNX |
|---|---|---|---|---|---|
| saadbinrauf/resisc45-siglip2-base | 92,9 M | 224x224 RGB | Top-1 96,60 %; Macro F1 0,9658 (declarado) | Apache-2.0 | Si (FP16, E/S float32) |
| google/siglip2-base-patch16-224 | 92,9 M (vision) | 224x224 RGB | No aplica (modelo base multimodal) | Apache-2.0 | No documentada en esta ficha |
| prithivMLmods/RESISC45-SigLIP2 | No disponible | No disponible | No disponible | No disponible | No documentada en esta ficha |
| Resto de modelos con etiqueta resisc45 | No disponible | No disponible | No disponible | No disponible | 0/10 de los 10 mas descargados segun el autor |

## Limitaciones y advertencias

- Dominio estricto: entrenado sobre tiles RGB de 256x256 redimensionados a 224x224; no esta validado sobre bandas multiespectrales, angulos de nadir extremos ni fotografia a nivel de suelo.
- Confusiones sistematicas entre clases visualmente proximas: church/palace, medium_residential/dense_residential, runway/airport, terrace/rectangular_farmland y railway_station/railway. Las clases palace (F1 0,8671) y church (0,9053) son las mas debiles.
- La licencia Apache-2.0 cubre los pesos del modelo, heredada del backbone, pero el dataset timm/resisc45 figura con licencia "unknown"; conviene revisar los terminos del conjunto original antes de redistribucion comercial de derivados o datos.
- Riesgo de alucinacion en clasificacion: el modelo siempre devuelve 45 logits; no existe mecanismo de rechazo ante imagenes fuera de dominio, por lo que es necesario aplicar umbrales de confianza o deteccion de out-of-distribution.
- Los resultados declarados (96,60 % top-1 y auditoria de robustez) son "verified: false" en el model-index; no han sido reproducidos por un tercero.
- La robustez medida solo cubre brillo, desenfoque, compresion JPEG y reescalado; no hay evaluacion frente a rotaciones, oclusiones, nubes o cambios estacionales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; ecosistema de soporte minimo y sin mantenimiento garantizado.
- No apto para tareas generativas, de texto, de deteccion de objetos ni de segmentacion; unicamente clasificacion de imagen completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saadbinrauf/resisc45-siglip2-base
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Dataset de entrenamiento: https://huggingface.co/datasets/timm/resisc45
- Demo en navegador (Static Space): https://huggingface.co/spaces/saadbinrauf/resisc45-siglip2-demo
- Modelo comparable mencionado en la model card: https://huggingface.co/prithivMLmods/RESISC45-SigLIP2
