# Sompote/DinoV3-DETR-Seg-S-r3-full

## Resumen

DinoV3-DETR-Seg-S r3_full es un modelo de segmentación de instancias y detección de objetos desarrollado por Sompote Youwai (KMUTT Geotech Lab, Universidad Tecnológica King Mongkut de Thonburi). Parte del encoder DINOv3 ViT-S/16 de Meta y del decoder de RF-DETR Seg-S, y aplica una serie de modificaciones arquitectónicas orientadas a reducir la latencia de inferencia manteniendo la precisión sobre COCO 2017 a resolución de 512 píxeles.

El modelo tiene 33,5 millones de parámetros almacenados en fp32 (de los cuales 88.944 son añadidos por los parches sobre el modelo base DinoV3DETRSegSmall). No emplea destilación: los pesos se inicializan desde el encoder DINOv3 y el decoder RF-DETR Seg-S y se entrenan de nuevo sobre COCO train2017. Su relevancia radica en que demuestra una vía de optimización de latencia (0,71 veces el tiempo del modelo sin modificar) sin pérdida de precisión, aunque no supera al RF-DETR Seg-S publicado en el benchmark de referencia.

La variante se implementa mediante parches a nivel de clase en proceso, por lo que un checkpoint estándar de la clase del modelo no puede cargar estos pesos sin los parches correspondientes. Es un modelo de nicho, orientado a experimentación e investigación en detección y segmentación eficiente, no a producción directa sin trabajo de integración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: encoder DINOv3 ViT-S/16 + decoder RF-DETR (DETR con 100 queries) |
| Parámetros totales | 33,5 M (fp32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | DINOv3 License (license: other, license_name: dinov3-license) |
| Formato de pesos | .pth (state_dict de PyTorch, solo pesos de inferencia) |

## Arquitectura y entrenamiento

La arquitectura combina el encoder DINOv3 ViT-S/16 (parches de 16 píxeles) con el decoder de RF-DETR Seg-S y 100 queries. Sobre esta base, la variante `r3_full` introduce varios cambios: un stem convolucional estilo DEIMv2 (`sta`) cuya salida stride-16 se suma a P4 mediante una convolución 1x1 inicializada a cero y cuya salida stride-4 alimenta la cabeza de máscaras; una cabeza de máscaras (`b1`) con cuatro bloques depthwise a stride 8 (64x64 a 512 px) que calcula los 100 mapas de logits a stride 8 y los interpola bilinealmente a 128x128; features de detalle a stride 4 de 16 canales (`detail`) que entran en los logits de máscara mediante una proyección 1x1 inicializada a cero; un bloque de refinamiento depthwise de 64 canales a stride 4 (`rf64`) con proyección de query inicializada a cero; un LayerNorm separado por cada tap del encoder (`tapln5`); atención global en los bloques 2, 5, 8 y 11 del encoder y atención con ventana en los otros ocho (`g2581`); atención DINOv3 con RoPE cacheado en aritmética exacta (`fastrope`); y convoluciones depthwise a través de cuDNN (`cudnn`).

El entrenamiento se realizó sobre COCO train2017 a 512 px, partiendo de los pesos del encoder DINOv3 y del decoder RF-DETR Seg-S, sin destilación. La receta reportada corresponde a 12 épocas. La cadena de variante es `b1+sta+detail+rf64+tapln5+g2581+fastrope+cudnn`. Los parches se aplican como modificaciones a nivel de clase en proceso (`experiments/r3_full/patches/arch_patches5.py` y ficheros anteriores), lo que implica que la carga de pesos requiere usar el script `r3_full.py` del repositorio.

## Capacidades

- Detección de objetos sobre imágenes con salida de cajas en formato xyxy (píxeles), puntuaciones y etiquetas de categoría COCO (91 clases).
- Segmentación de instancias con máscaras booleanas por objeto.
- Procesamiento a resolución de 512 píxeles con parches de 16 píxeles (rejilla de 32x32).
- Salida de hasta 100 detecciones por imagen.
- Inferencia en fp16 con soporte de cuDNN para convoluciones depthwise.
- Umbral de confianza configurable en la API de detección (`threshold`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Segmentación de instancias en imágenes de teledetección o geotecnia: el modelo produce máscaras por objeto a 512 px, adecuado para inventariar elementos en ortofotos o imágenes de obra, aunque requiere validación sobre el dominio específico.
- Detección de objetos en pipelines de visión por computador embebidos: con 33,5 M de parámetros y latencias cercanas a 1 ms por imagen en RTX 5090, puede integrarse en sistemas de tiempo real con requisitos moderados de precisión.
- Prototipado e investigación en arquitecturas DETR eficientes: sirve como base para experimentar con las modificaciones `sta`, `b1`, `detail`, `rf64` y `g2581` sobre el encoder DINOv3.
- Anotación asistida de datasets: las máscaras y cajas generadas pueden usarse como preanotaciones para revisión humana en flujos de etiquetado de imágenes COCO-like.
- Análisis de escenas con objetos pequeños y medianos: aunque el APs es su punto débil (25,31), el APm (53,95) y el APl (70,91) permiten su uso en conteo y localización de objetos de tamaño medio y grande.
- Benchmarking de latencia en hardware consumer: al estar medido en una RTX 5090 con rutas default y cuDNN, es útil para comparar el impacto de optimizaciones depthwise en GPUs de gama alta.
- Docencia y experimentación con licencias restrictivas: permite estudiar el comportamiento de un encoder DINOv3 fine-tuneado en tareas densas dentro de los términos de la DINOv3 License.

## Benchmarks y rendimiento

Resultados sobre COCO val2017 (5.000 imágenes, pycocotools, top 100 detecciones, pesos `last_raw`). Velocidad en milisegundos por imagen a batch 32, fp16, modo eager, en una RTX 5090.

| Modelo | Res. | Box AP | APs / APm / APl | Mask AP (rescored) | Mask AP50 (rescored) | ms/img default | ms/img +cuDNN |
|---|---|---|---|---|---|---|---|
| r3_full (last_raw) | 512 | 48,85 | 25,31 / 53,95 / 70,91 | 41,91 (42,13) | 64,13 (64,22) | 1,029 | 0,918 |
| DinoV3-DETR-Seg-S sin modificar, misma receta 12 épocas (EMA) | 512 | 48,71 | 25,87 / 54,38 / 70,30 | 41,92 (42,16) | 64,06 (64,19) | 1,459 | no medido |
| RF-DETR Seg-S (modelo publicado) | 384 | 51,07 | 29,60 / 56,64 / 71,41 | 42,96 (43,18) | 66,24 (66,35) | 0,964 | 0,767 |

Frente al DinoV3-DETR-Seg-S sin modificar entrenado con la misma receta, r3_full mantiene la precisión con 0,71 veces la latencia de la ruta default (1,029 frente a 1,459 ms). No supera al RF-DETR Seg-S publicado: queda 2,2 puntos de Box AP y 1,05 de Mask AP por detrás, y es más lento (1,029 frente a 0,964 ms en default; 0,918 frente a 0,767 ms con cuDNN). La mayor brecha está en objetos pequeños (APs 25,31 frente a 29,60). RF-DETR Seg-S opera a 384 px con parches de 12 px y r3_full a 512 px con parches de 16 px, por lo que ambos tienen rejilla de 32x32. Los tiempos provienen de ejecuciones separadas en una sola tarjeta y las repeticiones difieren en milésimas de milisegundo. Solo se ha evaluado en COCO val2017.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,5 M de parámetros en fp32 (unos 134 MB de pesos) y resolución 512 px, el consumo es moderado y cabe holgadamente en GPUs consumer.
- GPU recomendadas: RTX 5090 (usada en los benchmarks), así como cualquier GPU con soporte CUDA y cuDNN para la ruta optimizada.
- Cabe en GPU consumer: sí, por tamaño de modelo y resolución; se ha medido en una RTX 5090.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de visión). El despliegue se realiza mediante el script `r3_full.py` del repositorio GitHub y la API `build`/`detect`.
- Latencia y throughput: 1,029 ms/imagen (ruta default) y 0,918 ms/imagen (ruta cuDNN) a batch 32, fp16, eager, en RTX 5090. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Box AP (COCO val2017) | Mask AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DinoV3-DETR-Seg-S r3_full | 33,5 M | 512 | 48,85 | 41,91 | DINOv3 License | Hugging Face + GitHub |
| DinoV3-DETR-Seg-S sin modificar (misma receta) | no disponible | 512 | 48,71 | 41,92 | DINOv3 License | Repositorio del autor |
| RF-DETR Seg-S (publicado) | no disponible | 384 | 51,07 | 42,96 | licencia de RF-DETR (ver repositorio) | Repositorio RF-DETR |

r3_full iguala en precisión al DinoV3-DETR-Seg-S sin modificar con menor latencia, pero queda por detrás del RF-DETR Seg-S en precisión y velocidad. La comparación es la reportada por el propio autor; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No supera al RF-DETR Seg-S publicado: 2,2 puntos de Box AP y 1,05 de Mask AP por detrás, y más lento en ambas rutas (default y cuDNN).
- Brecha notable en objetos pequeños (APs 25,31 frente a 29,60 del RF-DETR Seg-S).
- Evaluado únicamente en COCO val2017; no hay evidencia de generalización a otros dominios.
- Los pesos requieren los parches a nivel de clase del repositorio; un checkpoint estándar de la clase del modelo no puede cargarlos sin ellos, lo que complica la integración en producción.
- El builder carga primero los pesos del encoder desde el repositorio restringido `facebook/dinov3-vits16-pretrain-lvd1689m`, por lo que se necesita acceso a dicho repositorio con control de acceso.
- Licencia DINOv3 License: es restrictiva y debe leerse y cumplirse antes de usar o redistribuir los pesos; la tarjeta no concede una licencia permisiva independiente.
- El código es un fork de RF-DETR y se rige por el `LICENSE` del repositorio de GitHub, que conserva la licencia, los avisos de copyright y la cita de RF-DETR.
- Riesgo de alucinación y sesgos: no disponible (modelo de visión; no se documentan análisis de sesgo ni de falsos positivos).
- Sin soporte multilingüe ni de texto; no apto para tareas de lenguaje.
- Los tiempos reportados provienen de ejecuciones separadas en una sola tarjeta y varían en milésimas de milisegundo; no deben tomarse como cifras absolutas de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sompote/DinoV3-DETR-Seg-S-r3-full
- Repositorio GitHub: https://github.com/Sompote/DinoV3-DETR
- Script de carga y CLI: `experiments/r3_full/r3_full.py` (dentro del repositorio)
- Parches de arquitectura: `experiments/r3_full/patches/arch_patches5.py` (dentro del repositorio)
- Logs de benchmarks: `experiments/r3_full/logs/` (dentro del repositorio)
- Release `r3-full-v1`: adjunta el mismo fichero de pesos en GitHub
- Modelo base (encoder, repositorio restringido): https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- RF-DETR: https://github.com/roboflow/rf-detr (referenciado en los créditos)
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
