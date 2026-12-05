# scrollprize/stos

## Resumen

`stos` es un checkpoint de deteccion de tinta en 3D desarrollado por el equipo de Scroll Prize (Vesuvius Challenge) para su pipeline `vesuvius.ink_detection.stos`. No es un modelo de lenguaje: es una red neuronal convolucional 3D entrenada para predecir, voxel a voxel, la probabilidad de que exista tinta en el interior de un rollo de papiro carbonizado escaneado con tomografia de rayos X de alta resolucion. Su proposito es reconstruir el texto de los papiros de Herculano sin abrirlos fisicamente.

El checkpoint contiene 25,57 millones de parametros y se distribuye como pesos EMA (exponential moving average) del profesor de un esquema de aprendizaje semiconservativo. La arquitectura es una U-Net 3D con cabecera de tinta lineal y un `field_stride` de 4, lo que permite escribir predicciones directamente sobre la rejilla del nivel 2 de la piramide CT. El repositorio ocupa aproximadamente 0,1 GB y la licencia es MIT.

Es relevante porque forma parte de la infraestructura abierta del Vesuvius Challenge, un esfuerzo comunitario para recuperar bibliotecas clasicas perdidas. El modelo se entrena sobre seis rollos publicos del challenge y se publica junto con los datos de etiquetas y el codigo de inferencia y fine-tuning, lo que permite reproducir y adaptar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con bloque residual (`residual` 3D U-Net) y cabecera de tinta lineal (`linear` ink head) |
| Parametros totales | 25,57 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D sobre volumenes; ventana definida por el bounding box `zyx` de inferencia) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en `.pt`, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no aplica (no es un modelo linguistico; procesa volumenes de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`stos-25.57m-linear-fs4.pt`, 98 MiB) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D con bloques residuales que opera sobre volumenes de tomografia de rayos X y produce un volumen de probabilidad de tinta. La cabecera de salida es lineal y se aplica con un `field_stride = 4`, lo que permite escribir predicciones directamente sobre la rejilla del nivel 2 de la piramide CT. El checkpoint distribuido corresponde a los pesos EMA del profesor, con un `update = 100000` en el esquema de media movil, lo que indica un entrenamiento largo y estabilizado.

El entrenamiento se realizo sobre seis rollos publicos del Vesuvius Challenge (`PHerc1667`, `PHerc0139`, `PHercParis4`, `PHerc0814`, `PHerc0009B`, `PHerc0500P2`) usando etiquetas 3D de tipo scribble y grown-region publicadas en el bucket `scrollprize/datasets/stos` (`stos_ink_labels.parquet`, `manifest.json`). El comando de fine-tuning documentado usa 8 GPUs, `batch-size 8`, `max-queries 8192`, `tube-radius 0`, `papyrus-threshold 0.25`, `ink-anchor-share 0.40`, `ink-loss-share 0.30`, `updates 100000`, `learning-rate 3e-4` con decaimiento a `3e-5`, `warmup 2000` y un `cooldown` de 20000 updates a partir del update 80000. La inferencia admite escribir sobre un bounding box `zyx` en formato OME-Zarr o sobre una superficie `.tifxyz`, con un desplazamiento trilineal de `+3/8` de celda para centrar las predicciones en `4j + 1.5`.

## Capacidades

- Deteccion de tinta en volumenes 3D de tomografia de rayos X de papiros carbonizados.
- Prediccion de volumenes de probabilidad de tinta en formato OME-Zarr sobre un bounding box `zyx` arbitrario.
- Prediccion sobre superficies `.tifxyz` (segmentos de superficie de papiro ya extraidos).
- Escritura directa sobre la rejilla del nivel 2 de la piramide CT con `--output-stride 4`.
- Fine-tuning sobre nuevos rollos o etiquetas usando el manifiesto de datos publicado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision 3D.

## Casos de uso

- Reconstruccion de texto en papiros de Herculano: el modelo predice la probabilidad de tinta voxel a voxel sobre el volumen CT de un rollo, lo que permite a los investigadores segmentar y leer texto sin desenrollar fisicamente el papiro.
- Segmentacion de superficies de papiro: usando `--tifxyz`, se puede aplicar el modelo a segmentos de superficie ya extraidos para obtener una imagen 2D de tinta lista para OCR o lectura manual.
- Preprocesado para pipelines de OCR de papiros: el volumen de probabilidad generado se puede usar como entrada a modelos de reconocimiento de caracteres o a herramientas de visualizacion.
- Fine-tuning sobre nuevos rollos: el comando de entrenamiento documentado permite adaptar el checkpoint a rollos no vistos usando el manifiesto de etiquetas publicado.
- Validacion y benchmarking de metodos de deteccion de tinta: al ser un checkpoint abierto con datos y codigo, sirve como linea base para comparar nuevos enfoques.
- Investigacion en vision 3D medica o arqueologica: la arquitectura U-Net 3D residual con cabecera lineal es reutilizable para otras tareas de segmentacion volumetrica con etiquetas escasas (scribbles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 25,57 M de parametros el checkpoint es pequeno (98 MiB), pero el consumo depende del tamano del bounding box `zyx` y del volumen de entrada.
- GPU recomendadas: no disponible; el comando de fine-tuning documentado usa 8 GPUs (`--nproc_per_node=8`), lo que sugiere entrenamiento multi-GPU, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: probablemente si para inferencia sobre bounding boxes moderados, dado el tamano reducido del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el pipeline oficial `vesuvius.ink_detection.stos` via `uv run --extra models`, con inferencia sobre OME-Zarr o `.tifxyz`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de deteccion de tinta 3D para papiros del Vesuvius Challenge con los que establecer una comparativa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Entrenado solo sobre seis rollos publicos del Vesuvius Challenge; el rendimiento en rollos con condiciones de escaneo o material diferentes no esta documentado.
- Depende de etiquetas 3D de tipo scribble y grown-region, que son escasas y potencialmente ruidosas; esto puede limitar la generalizacion.
- La inferencia requiere volumenes CT en formato OME-Zarr o superficies `.tifxyz` con la geometria y resolucion esperadas por el pipeline.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion, pero no se documentan garantias ni soporte.
- El checkpoint es un EMA teacher; su comportamiento puede diferir del modelo estudiante durante el entrenamiento.
- No se especifican requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/scrollprize/stos
- Datos de entrenamiento (bucket): https://huggingface.co/buckets/scrollprize/datasets/stos
- Volumen de ejemplo (PHerc1667): https://vesuvius-challenge-open-data.s3.us-east-1.amazonaws.com/PHerc1667/volumes/20251217075048-2.399um-0.2m-78keV-masked.zarr
- Vesuvius Challenge: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
