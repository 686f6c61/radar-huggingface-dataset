# rashasalim22/dinov3s_water

## Resumen

DINOv3 ViT-S/16 natural water bodies es un modelo de segmentacion semantica de imagenes aereas y de satelite en RGB orientado a la deteccion de masas de agua naturales (lagos, estanques, rios, arroyos y embalses). Lo desarrollan Rasha Salim y Shashi Gharti en el marco del proyecto fAIr de HOT (Humanitarian OpenStreetMap Team), dentro de su convocatoria de modelos GeoAI de observacion de la Tierra en la categoria WASH. El modelo convierte una imagen de 256x256 pixeles con resolucion de 1 m GSD o mejor en una mascara binaria de probabilidad de agua y, tras la vectorizacion, en un poligono por masa de agua con un valor de `confidence`.

El interes practico esta en su tamano contenido: un encoder DINOv3 ViT-S/16 con decoder UperNet que se entrenó en 9,9 minutos con un pico de 1,67 GB de GPU, y que se distribuye tanto como grafo ONNX de inferencia (opset 18) como en checkpoint PyTorch completo para reentrenamiento en fAIr. Sobre el conjunto de test corregido obtiene un IoU de 0,8337, una precision de 0,9799 y un F1 de 0,9093, lo que lo hace util para inventariar y localizar masas de agua en flujos de mapeo humanitario.

Es relevante ahora porque el 29 de diciembre de 2026 se publicó una reevaluacion del modelo sobre un conjunto de test corregido (sin reentrenamiento), que sustituye la cifra previa de IoU 0,8765 por los valores actuales, y porque el modelo esta alineado con esquemas de etiquetado de OpenStreetMap (`natural=water`) y con imagenes de OpenAerialMap en licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 ViT-S/16 (LVD-1689M) + cuello piramidal sin pesos + decoder UperNet de 128 canales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 256x256 px RGB) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32 y PyTorch) |
| Idiomas soportados | no disponible (modelo de segmentacion de imagen, sin capacidades linguisticas) |
| Licencia | other (DINOv3 License, sin restricciones adicionales) |
| Formato de pesos | ONNX (opset 18) y checkpoint/state dict PyTorch (.pt) |

## Arquitectura y entrenamiento

El encoder es un DINOv3 ViT-S/16 preentrenado sobre LVD-1689M. Se extraen caracteristicas tras los bloques 3, 6, 9 y 12 (numeracion 1-based) con la LayerNorm final, y se pasan por un cuello piramidal sin pesos con escalas 4, 2, 1 y 0,5 que producen mapas de 64, 32, 16 y 8 px. El decoder es un UperNet de 128 canales con pyramid pooling de bins 1, 2, 3 y 6 y una FPN descendente; la fusion se hace a 64x64 y se reescala x2 hasta 256x256. En entrenamiento se usan cuatro cabezas: mascara de agua, banda de costa de 2 px, distancia con signo recortada a +/-15 px y una cabeza auxiliar sobre el tercer tap; solo la mascara de agua se emplea en inferencia, mientras las demas afinan los bordes de costa.

Durante el ajuste fino, los bloques 1-8 del encoder permanecen congelados y los bloques 9-12 se entrenan a 0,1x la tasa de aprendizaje del decoder, con el encoder siempre en modo eval. La funcion de perdida combina BCE de mascara ponderada por bordes (label smoothing 0,05, peso `1 + 4·exp(-d²/18)`), Dice por lote, BCE de frontera (`pos_weight=8`), Huber de distancia (peso 0,472) y cabeza auxiliar (peso 0,218), ignorando los pixeles no-data. El entrenamiento (R5_final) fue de 40 epocas, batch 8, lr 1e-3 con OneCycle (2 % warmup, backbone 1e-4), AdamW con weight decay 0,01, grad clip 1,0, EMA 0,998 (200 pasos de warmup, promediando buffers) y paciencia 15, seleccionando la mejor epoca por IoU de validacion y el umbral tambien en validacion (0,50). La aumentacion incluye volteos horizontales y verticales, rot90, scale_crop, zoom_out y variantes de lago/estanque, meandro, tejado y suelo desnudo, sin aumentacion fotometrica.

Los datos de entrenamiento son `dataset_clean_final`: 1.869 chips RGB de 256x256, compuestos por 1.466 principales (921 de OSM y 545 etiquetados a mano), 304 de RivAIrSet (rio Basento, Italia, 2019-2024) y 99 de OAM Asia (Banglades, Indonesia, Filipinas, India, Taiwan, etc.). El split, con regla de 25 km para ubicaciones completas, es de 1.372 de entrenamiento, 300 de validacion y 197 de test; todas las imagenes estan registradas con CC-BY-4.0 y las etiquetas proceden de OSM (ODbL) y de mascaras manuales o asistidas por modelo.

## Capacidades

- Segmentacion binaria de agua frente a fondo en imagenes RGB aereas y de satelite con resolucion de 1 m GSD o mejor.
- Salida en probabilidad por pixel (mapa de 256x256 con `water_prob`) y, tras vectorizacion, un poligono por masa de agua fusionado entre chips vecinos.
- Valor de `confidence` por poligono y parametros de inferencia por defecto (`confidence_threshold=0.35`, `min_area_px=32`).
- Deteccion de tipologias de agua natural: lagos, estanques, rios, arroyos y embalses (`natural=water` con valores `water=lake|pond|river|reservoir|oxbow|stream_pool|lagoon`).
- Exposicion como grafo ONNX (opset 18) con entrada `image` `(B,3,256,256)` float32 normalizada con media y desviacion de ImageNet y salida `water_prob` `(B,1,256,256)`.
- Checkpoint PyTorch completo para reentrenamiento e inferencia en el entorno fAIr.
- Exclusion de pixeles no-data mediante la regla de pixeles negros exactos (suma RGB ≤ 3) antes de vectorizar.
- Sin capacidades de texto, tool calling, agentes, vision general ni multimodalidad.

## Casos de uso

- Inventario humanitario de masas de agua: el modelo produce poligono y confianza por cuerpo de agua, lo que permite cuantificar lagos y estanques en zonas afectadas por sequias o inundaciones en flujos de trabajo de HOT fAIr.
- Mapeo colaborativo para OpenStreetMap: la salida se ajusta al esquema `natural=water` y puede volcarse como sugerencia de edicion para revisores humanos, reduciendo el trabajo de digitalizacion manual.
- Deteccion de cambios en redes fluviales: aplicando el modelo sobre chips RivAIrSet de 2019-2024 se puede comparar la mascara de agua entre fechas para localizar variaciones de cauce o tramos secos en un rio concreto (Basento, Italia).
- Analisis regional en Asia meridional y sudoriental: los 99 chips de OAM Asia (Banglades, Indonesia, Filipinas, India, Taiwan) permiten usar el modelo sobre teselas z19 de OpenAerialMap a ~0,17 m GSD para inventarios locales.
- Monitorizacion de embalses y estanques para fines de planificacion hidrica: el umbral de confianza bajo (0,35 por defecto) favorece no perder cuerpos de agua pequenos, lo que encaja con inventarios amplios que luego se filtran por `min_area_px`.
- Integracion en pipelines de GeoAI ligeros: al caber en 1,67 GB de pico de entrenamiento y distribuirse en ONNX, puede desplegarse en entornos con GPU modesta o CPU para procesar lotes de chips en tareas de preetiquetado.
- Generacion de datos de entrenamiento asistida: sus mascaras pueden servir como etiquetas preliminares para reentrenar el propio checkpoint con el pipeline fAIr sobre nuevas regiones.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre la evaluacion final R5_final (semilla 42) reevaluada el 2026-12-29 sobre el conjunto de test corregido, sin reentrenamiento:

| Metrica | Valor |
|---|---|
| IoU de validacion (umbral 0,50) | 0,9138 (principal 0,9292 · OAM Asia 0,7917) |
| Perdida de validacion | 0,4313 |
| IoU de test | 0,8337 |
| Precision de test | 0,9799 |
| Recall de test | 0,8482 |
| F1 de test | 0,9093 |
| IoU test principal (170 chips) | 0,8190 |
| IoU test OAM Asia (27 chips) | 0,8777 |
| Boundary IoU (3 px) | 0,1887 |
| Perdida de test | 0,5468 |
| Mejor epoca | 34 / 40 |
| Tiempo de entrenamiento · GPU pico | 9,9 min · 1,67 GB |

La model card senala que la ejecucion original de test previa a la correccion (fila 46) reportaba un IoU de 0,8765, cifra sustituida por la reevaluacion anterior. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra de inferencia; como referencia, el entrenamiento completo tuvo un pico de 1,67 GB de GPU, lo que sugiere requisitos de inferencia muy por debajo de esa cifra con entrada de 256x256 y batch 1.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es apto para GPU de consumo.
- Cabida en GPU de consumo: si, segun el pico de 1,67 GB durante el entrenamiento; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (grafo `dinov3_vits16_natural_water.onnx`, opset 18) y PyTorch (`dinov3_vits16_natural_water.pt`) en fAIr; no se documentan otras integraciones como vLLM, llama.cpp o TGI, que no aplican a un modelo de vision de segmentacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-S/16 natural water bodies | no disponible | 256x256 px RGB, <1 m GSD | IoU test 0,8337; F1 0,9093 | DINOv3 License | HF (ONNX + PyTorch), fAIr |
| Alternativas de segmentacion de agua en RGB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El agua turbia, gris o azul claro se detecta de forma deficiente: en pruebas previas el IoU de agua marron turbia o gris era de ~0,33, y los tipos `light_blue` (0,000) y `none` (0,014) figuran como los mas debiles.
- Las bahias costeras o turbias tienen bajo recall, y el mar abierto puede detectarse como agua.
- No distingue agua natural de artificial: piscinas, fuentes y campos inundados pueden aparecer como agua.
- Solo RGB y entrenado con GSD inferior a 1 m; no es apto para SAR, multiespectral, imagenes de baja resolucion ni nocturnas.
- El Boundary IoU (3 px) de 0,1887 es bajo: los poligonos sirven para localizar y contar masas de agua, pero las lineas de costa pueden desviarse algunos pixeles.
- Las etiquetas de OAM Asia y parte de RivAIrSet son asistidas por modelo o derivadas de SAM y son ruidosas, por lo que conviene revisar las predicciones.
- Licencia DINOv3: es obligatorio respetar los terminos de la DINOv3 License (enlace en la model card); las imagenes de entrenamiento son CC-BY-4.0 y las etiquetas de OSM estan bajo ODbL, con obligaciones de atribucion.
- No hay garantia de funcionamiento fuera del rango de resolucion y del tipo de teselas usado en entrenamiento (mayoritariamente teselas OAM z19 a ~0,17 m GSD).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/rashasalim22/dinov3s_water)
- [Paper DINOv3 (arXiv:2508.10104)](https://arxiv.org/abs/2508.10104)
- [DINOv3 License](https://ai.meta.com/resources/models-and-libraries/dinov3-license/)
- No se han encontrado mas enlaces relevantes en la informacion proporcionada.
