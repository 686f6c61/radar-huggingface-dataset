# ReaganWZY/MEPVA

## Resumen

MEPVA es un modelo de segmentacion semantica de polipos en imagenes de colonoscopia, publicado como peso de referencia de la propuesta "Motion-Equivariant Pseudo-Video Augmentation" presentada en BMVC 2026. Lo desarrolla Zhuoyu Wu y colaboradores (autor en Hugging Face: ReaganWZY) y se distribuye bajo licencia MIT con fines de investigacion.

El modelo resuelve el problema de generalizar a movimiento de camara y desenfoque cuando solo se dispone de un dataset estatico anotado. Para ello, convierte cada imagen y su mascara en un pseudo-video de duracion corta con movimiento conocido de forma exacta y entrena sobre el, sin necesidad de etiquetas de video. En inferencia se comporta como un segmentador de un solo fotograma.

Arquitectonicamente es un SegFormer-B0 (`mit_b0` como encoder) de 3,71 millones de parametros, con entrada RGB de 224 x 224 y salida de mapa de probabilidad de polipo del mismo tamano. Se entreno exclusivamente sobre Kvasir-SEG (800 imagenes de entrenamiento y 200 de validacion), e incluye el estado de pesos en PyTorch listo para cargar con `segmentation-models-pytorch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B0 (encoder `mit_b0`), transformer jerarquico con decoder ligero |
| Parametros totales | 3,71 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SegFormer-B0 de `segmentation-models-pytorch`: encoder MiT-B0 preentrenado en ImageNet, decoder con `decoder_segmentation_channels=256`, `in_channels=3`, `classes=1`, activacion sigmoide y factor de upsampling 4. La entrada se procesa como imagen RGB reescalada a 224 x 224 con valores normalizados unicamente dividiendo entre 255 (sin media ni desviacion estandar de ImageNet).

El entrenamiento se realizo sobre Kvasir-SEG (800 imagenes de entrenamiento, 200 de validacion) con semilla 42. La innovacion central es MEPVA: a partir de cada imagen y mascara estaticas se genera un pseudo-video de movimiento conocido, lo que introduce variabilidad de movimiento de camara y desenfoque durante el entrenamiento sin requerir datos de video etiquetados. El umbral de binarizacion recomendado en inferencia es 0,3.

## Capacidades

- Segmentacion semantica binaria de polipos en imagenes unicas de colonoscopia (mapa de probabilidad 224 x 224).
- Robustez frente a desenfoque y movimiento de camara gracias al entrenamiento con pseudo-videos.
- Inferencia en un solo fotograma, sin necesidad de secuencias de video.
- Integracion directa con `segmentation-models-pytorch` 0.5.0.
- Sin capacidades de texto, tool calling, agentes, vision general, audio ni multilingue.

## Casos de uso

- Investigacion en segmentacion medica: reproduccion de los experimentos del paper (BMVC 2026) cargando el peso y evaluando sobre Kvasir-SEG, CVC-ClinicDB, CVC-ColonDB, PolypGen y ETIS-LaribPolypDB con el umbral 0,3.
- Prototipado de pipelines de deteccion de polipos: como linea base ligera (3,71 M de parametros) para comparar tecnicas de aumento de datos frente a Basic, AugMix o CopyPaste.
- Evaluacion de tecnicas de aumento: el peso sirve como referencia concreta para medir el efecto de MEPVA en condiciones de desenfoque, comparando con las metricas publicadas del paper.
- Investigacion sobre generalizacion entre dominios: el modelo se entreno solo con Kvasir-SEG y se evalua sobre ETIS o PolypGen para estudiar la transferencia a otros hospitales y dispositivos.
- Uso docente y de formacion: ejemplo reproducible y de bajo coste de segmentacion con SegFormer-B0 y pseudo-videos como aumento de datos.
- Integracion en scripts de evaluacion: el manifest de reproduccion incluye ajustes de entrenamiento, puntuaciones registradas y SHA-256 del peso para verificar resultados.

## Benchmarks y rendimiento

Resultados del peso publicado sobre ETIS-LaribPolypDB (196 imagenes, umbral 0,3; el modelo no se entreno con ETIS):

| Metodo de promediado | Dice | IoU | Recall |
|---|:---:|:---:|:---:|
| Evaluador original del proyecto, lote de 16 (usado en el paper) | 0,718 | 0,604 | 0,792 |
| `evaluate.py`, por lote de 16 | 0,715 | 0,580 | 0,801 |
| `evaluate.py`, por imagen | 0,648 | 0,562 | 0,719 |
| `evaluate.py`, por lote de 32 | 0,742 | 0,603 | 0,805 |
| `evaluate.py`, dataset completo | 0,805 | 0,674 | 0,876 |

Resultados del metodo MEPVA en el paper con SegFormer-B0 (Dice, media ± desviacion estandar sobre tres semillas):

| Aumento | Clean | Blur | PolypGen | ETIS | Avg8 |
|---|:---:|:---:|:---:|:---:|:---:|
| Basic | 0,839 ± 0,008 | 0,630 ± 0,019 | 0,568 ± 0,018 | 0,684 ± 0,027 | 0,707 ± 0,010 |
| AugMix | 0,822 ± 0,006 | 0,652 ± 0,010 | 0,568 ± 0,013 | 0,681 ± 0,022 | 0,709 ± 0,004 |
| CopyPaste | 0,800 ± 0,014 | 0,608 ± 0,012 | 0,577 ± 0,026 | 0,648 ± 0,042 | 0,681 ± 0,006 |
| MEPVA | 0,851 ± 0,005 | 0,725 ± 0,007 | 0,552 ± 0,014 | 0,696 ± 0,020 | 0,747 ± 0,003 |

Los num abstractos son la media de tres modelos entrenados, no del peso individual publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo; con 3,71 M de parametros y entrada de 224 x 224 x 3, es apto para CPU y cualquier GPU con al menos 1-2 GB de VRAM (estimacion propia, no publicada por el autor).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano cabe en RTX 4090, RTX 3060, T4, L4, A100 y H100 sin problema.
- Cabe en GPU consumer y tambien en CPU.
- Opciones de despliegue: `segmentation-models-pytorch` 0.5.0 + PyTorch, `huggingface_hub` para descarga y OpenCV para lectura/preprocesado. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tamano).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros pesos de segmentacion de polipos de terceros. La informacion proporcionada incluye unicamente comparativas internas de la metodologia con los aumentos Basic, AugMix y CopyPaste sobre el mismo SegFormer-B0 (ver tabla del apartado de benchmarks). Para otras alternativas de la misma categoria (segmentadores ligeros tipo U-Net o DeepLab aplicados a Kvasir-SEG) no hay datos de comparacion verificables en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con un unico dataset publico (Kvasir-SEG); se espera menor precision en imagenes de otros hospitales y dispositivos.
- En PolypGen, CopyPaste obtiene mejor Dice que MEPVA (0,577 frente a 0,552): ese cambio esta mas relacionado con apariencia que con movimiento de camara.
- Segmenta fotogramas individuales; no hace seguimiento temporal del polipo a lo largo de un video.
- Riesgo de falsos positivos y negativos inherente a un segmentador binario con umbral fijo de 0,3; recalibrar el umbral si cambia el dominio.
- El Dice depende del tipo de promediado, tamano de lote y umbral; solo son comparables metricas obtenidas con la misma configuracion.
- Uso exclusivamente en investigacion. No es un dispositivo medico y no debe emplearse para diagnostico ni tratamiento.
- Licencia MIT en el peso y el codigo, pero el encoder se inicializo con pesos de ImageNet de SegFormer, que tienen su propia licencia; revisarla antes de usos derivados.
- El repositorio no incluye imagenes de dataset; hay que obtenerlos de sus titulares y respetar sus terminos.

## Enlaces

- Hugging Face: https://huggingface.co/ReaganWZY/MEPVA
- Pagina del paper (BMVC 2026): https://bmvc2026.bmva.org/proceedings/papers/paper_01413/
- arXiv: https://arxiv.org/abs/2612.39286
- Codigo: https://github.com/ReaganWu/MEPVA
- PDF del paper: https://www.bmva-archive.org.uk/bmvc/2026/assets/papers/01413.pdf
- Licencia de los pesos de SegFormer: https://github.com/NVlabs/SegFormer/blob/master/LICENSE
