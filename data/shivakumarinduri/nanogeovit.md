# shivakumarinduri/nanogeovit

## Resumen
NanoGeoViT es un Vision Transformer compacto desarrollado por el usuario de Hugging Face shivakumarinduri para clasificacion de cobertura y uso del suelo (LULC) en tres clases —agua, vegetacion y superficie construida— sobre imagenes satelitales RGB de 64x64 pixeles procedentes del conjunto EuroSAT. El modelo se entrena desde cero, sin pesos preentrenados, con 1,22 millones de parametros y una arquitectura ViT de 6 bloques, lo que lo situa en la categoria de modelos de vision ultraligeros aptos para inferencia en CPU.

Su relevancia inmediata radica en su eficiencia: el checkpoint en fp32 ocupa 4,67 MB, requiere 0,1695 GFLOPs por parche y alcanza una latencia de 3,31 ms en CPU y 3,62 ms en GPU (RTX 4050) con batch de 1. Sobre el split de test de la tarea de 3 clases obtiene un 96,20 % de accuracy y un 94,78 % en validacion, con F1 por encima de 0,92 en las tres categorias.

El modelo se distribuye con licencia MIT en formato safetensors e incluye codigo de carga (`model.py`), evaluacion (`validate.py`, `test.py`) y generacion de montajes de prediccion (`map.py`). Es un candidato claro para prototipado rapido y despliegue en entornos con recursos muy limitados, siempre que se tenga en cuenta que fue entrenado sobre una parte del propio EuroSAT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de 6 bloques, 4 cabezas de atencion, dimension de embedding 128, MLP ratio 4 con GELU, dropout 0,1 |
| Parametros totales | 1.223.427 (1,22 M); backbone 1.223.040 sin cabeza |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 64x64x3 con parches de 8x8 (64 parches + token CLS) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en fp32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 4,67 MB en fp32); tambien checkpoints PyTorch `.pt` |

## Arquitectura y entrenamiento
NanoGeoViT es un ViT estandar sin variantes hibridas ni mecanismos de atencion lineal: divide la imagen de 64x64 en parches de 8x8 (64 parches), anade un token CLS y procesa la secuencia con 6 bloques de atencion multi-cabeza de 4 cabezas y ancho 128. La cabeza de clasificacion proyecta el token CLS a 3 clases (`Water`, `Vegetation`, `Built-up`). El backbone consume 0,1695 GFLOPs por imagen segun el contador de operaciones registradas de PyTorch (`FlopCounterMode`, 1 MAC = 2 FLOPs).

El entrenamiento se realizo desde cero durante 20 epocas con AdamW (lr 3e-4, weight decay 1e-4), scheduler CosineAnnealingLR con T_max=20 y batch de 64, usando como datos 17.150 parches de entrenamiento derivados de EuroSAT RGB remapeados a 3 clases (se excluye la clase Highway): agua = River y SeaLake; vegetacion = AnnualCrop, PermanentCrop, Forest, HerbaceousVegetation y Pasture; construido = Industrial y Residential. Las divisiones son 17.150 de entrenamiento, 4.900 de validacion y 2.450 de test. Las unicas aumentaciones son flips horizontales y verticales, ColorJitter (0,1) y normalizacion con media y desviacion 0,5. No se documenta RLHF, DPO ni preentrenamiento previo.

## Capacidades
- Clasificacion de imagenes remotas RGB de 64x64 en tres clases LULC: agua, vegetacion y superficie construida.
- Extraccion de caracteristicas congeladas: el token CLS de 128 dimensiones sirve como embedding para sondas kNN y lineales (evaluado en el harness `geo-eval-harness` sobre EuroSAT de 10 clases).
- Inferencia ultrarrapida (milisegundos por parche) tanto en CPU como en GPU.
- Generacion de visualizaciones de prediccion por lotes mediante `map.py` (montaje de parches con RGB, ground truth y prediccion).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, matemáticas, vision generativa, audio ni modo thinking.

## Casos de uso
- Clasificacion rapida de cobertura en pipelines de teledeteccion: dado un flujo de parches satelitales de 64x64, el modelo asigna una de las tres etiquetas en ~3 ms por parche en CPU, lo que permite procesar lotes grandes sin GPU dedicada.
- Prototipado academico de modelos ViT ligeros: con 1,22 M de parametros y codigo de entrenamiento reutilizable (`train.py`), sirve como linea base reproducible para comparar tecnicas de regularizacion o aumentaciones en clasificacion remota.
- Despliegue en dispositivos de borde: los 4,67 MB en fp32 y el requisito minimo de memoria permiten ejecutarlo en Raspberry Pi, moviles o microcontroladores con runtime PyTorch/ONNX, algo inviable con ViT de cientos de millones de parametros.
- Generacion de embeddings para busqueda o agrupamiento: el vector CLS de 128 dimensiones puede indexarse para agrupar imagenes similares o hacer kNN (0,8135 de accuracy con kNN5 sobre EuroSAT de 10 clases en el harness citado).
- Filtrado previo de escenas antes de modelos mayores: usar NanoGeoViT como primera etapa para descartar o preetiquetar parches de agua, vegetacion o urbano y reservar modelos pesados solo para regiones ambiguas.
- Validacion de datasets propios de etiquetado LULC: al estar entrenado sobre EuroSAT y publicar metricas por clase, puede emplearse como referencia para detectar sesgos de anotacion en nuevos conjuntos de imagenes.

## Benchmarks y rendimiento

### Tarea de 3 clases (EuroSAT RGB remapeado, checkpoint `nanogeovit_best.pt` / `model.safetensors`, GPU cuda)

| Split | Muestras | Accuracy | Water (P / R / F1) | Vegetation (P / R / F1) | Built-up (P / R / F1) |
|---|---:|---:|---|---|---|
| Validacion | 4.900 | 94,78 % (4.644/4.900) | 0,9581 / 0,8527 / 0,9024 | 0,9342 / 0,9774 / 0,9553 | 0,9735 / 0,9700 / 0,9718 |
| Test | 2.450 | 96,20 % (2.357/2.450) | 0,9447 / 0,9000 / 0,9218 | 0,9573 / 0,9793 / 0,9681 | 0,9908 / 0,9818 / 0,9863 |

### Sondas de caracteristicas congeladas en 10 clases (`geo-eval-harness`, 16.200 train / 5.400 val / 5.400 test, 200 muestras bootstrap)

| Dataset | kNN5 accuracy (IC 95 %) | Sonda lineal accuracy (IC 95 %) |
|---|---:|---:|
| eurosat | 0,8135 [0,8016; 0,8254] | 0,8448 [0,8340; 0,8546] |
| eurosat-spatial | 0,7278 [0,7124; 0,7383] | 0,7730 [0,7618; 0,7854] |

### Eficiencia

| Metrica | Valor |
|---|---:|
| Parametros totales | 1.223.427 (1,22 M) |
| Parametros del backbone | 1.223.040 |
| FLOPs del backbone (64x64x3) | 0,1695 GFLOPs |
| Tamano de `model.safetensors` | 4,67 MB (fp32) |
| Latencia CPU (batch 1, 200 iteraciones tras 20 de warmup) | 3,31 ms |
| Latencia GPU (batch 1, RTX 4050) | 3,62 ms |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible; las cifras anteriores son internas del autor.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en fp32 por el tamano de pesos (4,67 MB) y el coste de activaciones para 64 parches de 8x8; no se proporciona medicion de pico de memoria.
- GPU recomendadas: el autor mide sobre una RTX 4050; cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobrada. En A100 o H100 el cuello de botella sera el lanzamiento de kernels, no el computo, dado el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con PyTorch; tambien funciona en CPU a 3,31 ms por parche.
- Opciones de despliegue: PyTorch nativo mediante `from_pretrained` con `PyTorchModelHubMixin`; exportacion a ONNX o TorchScript es plausible pero no documentada; no hay pesos GGUF ni integracion con vLLM, TGI u Ollama (son frameworks orientados a modelos de lenguaje).
- Latencia y throughput estimados: 3,31 ms por imagen en CPU (batch 1) y 3,62 ms en GPU (RTX 4050, batch 1). No se publica throughput con batch mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Accuracy reportada | Licencia | Disponibilidad |
|---|---:|---|---|---|---|---|
| NanoGeoViT | 1,22 M | 64x64 RGB | 3 clases LULC (EuroSAT remapeado) | 96,20 % en test de 3 clases | MIT | Hugging Face Hub |
| ViT-Base (ImageNet) | ~86 M | 224x224 RGB | 1.000 clases ImageNet | Ajuste necesario para LULC | Apache 2.0 (tipo) | Widely available |
| ResNet-18 (ImageNet) | ~11,7 M | 224x224 RGB | 1.000 clases ImageNet | Ajuste necesario para LULC | BSD-3 (tipo) | Widely available |

No hay comparativas con otros checkpoints especificos de EuroSAT publicadas en la informacion disponible. Los modelos de la tabla son referencias genericas de la misma tarea (clasificacion de imagen satelital) y sus cifras no son directamente comparables porque corresponden a entrenamientos y conjuntos de evaluacion distintos.

## Limitaciones y advertencias
- Solapamiento train-test documentado por el autor: 3.397/5.400 (62,9 %) de los parches de test de `eurosat` y 3.476/5.400 (64,4 %) de `eurosat-spatial` coinciden en el stem de fichero con parches de preentrenamiento. Las metricas de las sondas de 10 clases no deben interpretarse como generalizacion sin fuga.
- Accuracy del 96,20 % en 3 clases corresponde a un split con solapamiento potencial con el entrenamiento; se recomienda evaluar sobre datos geograficos independientes antes de uso en produccion.
- Clase Water con el recall mas bajo (0,8527 en validacion y 0,9000 en test), lo que indica mayor confusion con otras clases que vegetacion o construido.
- Entrada fija de 64x64 RGB: las imagenes EuroSAT originales de mayor resolucion deben redimensionarse y normalizarse con la escala de display adecuada (`to_rgb_display_scale` seguido de `(x - 0.5)/0.5`), segun el autor.
- Modelo entrenado exclusivamente con datos EuroSAT (Europa) y solo 17.150 parches; el rendimiento puede degradarse en imagenes de otras regiones, sensores o epocas del ano.
- Licencia MIT sin restricciones de uso comercial, pero no se detalla el regimen de atribucion necesaria ni se declaran sesgos por clase.
- La model card no documenta cuantizaciones oficiales, solo el checkpoint fp32, por lo que los beneficios de cuantizacion son responsabilidad del usuario.
- No incluye capacidades generativas, textuales ni de razonamiento: cualquier pipeline que requiera explicaciones o detecccion de objetos necesitara un segundo modelo.

## Enlaces
- Hugging Face: https://huggingface.co/shivakumarinduri/nanogeovit
- Repositorio de codigo asociado: no disponible (archivos `model.py`, `dataset.py`, `train.py`, `validate.py`, `test.py`, `map.py` citados en la model card, sin URL publica)
- Paper: no disponible
- Dataset EuroSAT: https://huggingface.co/datasets/torchgeo/eurosat (referencia habitual de la comunidad; el enlace concreto no aparece en la informacion proporcionada)
- Dataset EuroSAT (Kaggle, `apollo2506/eurosat-dataset`): https://www.kaggle.com/datasets/apollo2506/eurosat-dataset (mencionado en la model card)
- `geo-eval-harness`: no disponible (referenciado en la model card sin URL)
- Demo o Space: no disponible
