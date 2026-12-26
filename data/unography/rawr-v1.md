# unography/RAWR-v1

## Resumen

RAWR-v1 es un modelo de visión por computador desarrollado por unography que convierte una imagen JPEG o PNG en un fichero DNG editable de 16 bits en espacio de color Linear Rec.2020. Resuelve el problema de llevar fotografías ya comprimidas al flujo de trabajo de revelado RAW, de modo que Lightroom, Camera Raw, RawMakase y Photopea abran el resultado con un aspecto coherente con la imagen original, gracias a una `ProfileToneCurve` embebida como As-Shot. La ficha se publicó en Hugging Face el 23 de diciembre de 2026 y el repositorio ocupa 0,7 GB. La documentación del autor cita la etiqueta `arxiv:2304.07193`, que corresponde al artículo de DINOv2, uno de los componentes de los que el modelo toma su backbone visual. No es un modelo de lenguaje: no genera texto, no tiene parámetros activos por mezcla ni una ventana de contexto textual, por lo que las filas de la tabla de especificaciones que no aplican se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de restauracion de imagen NAFNet acoplada a un backbone visual DINOv2 con registros (según la citación y las licencias de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto); no disponible |
| Tipos de cuantizacion | no disponible; la model card usa bfloat16 en CUDA y tipo por defecto en CPU/MPS, con salida DNG de 16 bits (`dtype="uint16"`) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | no disponible; la documentación indica un checkpointer tipo PyTorch cargado mediante `rawr.from_pretrained` y el fichero `rawr.py` |
| Tamano del repositorio | 0,7 GB |
| Entrada | JPEG o PNG |
| Salida | DNG de 16 bits, Linear Rec.2020, con `ProfileToneCurve` As-Shot |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de forma detallada. Las referencias de la sección de citas y de licencias apuntan a dos piezas: NAFNet (Simple Baselines for Image Restoration, ECCV 2022), una red de restauración de imagen de propósito específico, y DINOv2 con registros, en concreto la variante `facebook/dinov2-with-registers-small` de Meta AI Research (Apache-2.0), junto con el artículo Vision Transformers Need Registers (ICLR 2024). La API de uso expone tres objetos devueltos por `rawr.from_pretrained` (`model`, `backbone` y un tercer elemento sin describir), y la inferencia se lanza con `rawr.infer_image_to_dng`, que recibe por separado el modelo y el backbone. El repositorio pesa 0,7 GB, consistente con un backbone ViT pequeño más un cabezal de restauración.

No se detallan en la información disponible ni el número de tokens o pasos de entrenamiento, ni la composición del dataset, ni si hubo ajuste fino con RLHF o DPO (no aplica en este tipo de modelo). Las licencias de datos citadas sugieren las fuentes empleadas: Poly Haven HDRIs (CC0-1.0), el subconjunto CC0 del repositorio RAW de Pixls.us (CC0-1.0), Cube++ de Visillect (CC-BY-4.0), MIT CSAIL Multi-Illumination (CC-BY-4.0), el OpenEXR de *Tears of Steel* de Blender Foundation (CC-BY-3.0) y Signature Edits Free RAWs (licencia propia que permite uso comercial y no comercial sin redistribuir los RAW). La innovación técnica declarada por el autor es el emparejamiento de la salida DNG con una curva de tono As-Shot embebida que hace que los reveladores compatibles muestren un resultado fiel al JPEG o PNG de entrada.

## Capacidades

- Conversión de imagen JPEG o PNG a DNG de 16 bits en espacio lineal Rec.2020.
- Escritura de DNG con `ProfileToneCurve` As-Shot para compatibilidad visual en Lightroom, Camera Raw, RawMakase y Photopea.
- Inferencia en CPU, CUDA (bfloat16) y MPS (Apple Silicon), según el código de ejemplo del autor.
- Distribución como script y pesos descargables desde Hugging Face mediante `huggingface_hub`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de procesado de imagen.

## Casos de uso

- Digitalización de archivo fotográfico: convertir lotes de JPEG y PNG heredados a DNG de 16 bits para preservar margen de edición en el flujo de revelado, sin partir de la copia comprimida como techo de calidad.
- Retoque profesional no destructivo: entregar al fotógrafo un DNG que abre en Lightroom o Camera Raw con la misma apariencia que el original, permitiendo aplicar curvas, exposición y balance de blancos en espacio lineal.
- Normalización de material de stock: homogeneizar ficheros de clientes o bancos de imágenes que llegan en JPEG antes de incorporarlos a un catálogo con requisitos de formato RAW.
- Integración en pipelines de automatización de imagen: el script `rawr.py` y la API de `infer_image_to_dng` permiten encadenar conversiones desde Python en un proceso por lotes sobre servidor.
- Flujos de trabajo en estaciones sin GPU: la inferencia en CPU y en MPS permite usar el modelo en portátiles y equipos modestos sin depender de CUDA.
- Experimentación con modelos de imagen de dominio específico: útil como referencia para investigar restauración y conversión de espacio de color con backbones DINOv2, y como base para comparar con alternativas propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,7 GB, lo que da una cota superior razonable del espacio en disco y en memoria para los pesos; la model card no desglosa el tamaño por componente (modelo y backbone).
- Inferencia en CUDA con bfloat16, según el ejemplo del autor; en CPU y MPS sin precisión especificada. No hay cifras publicadas de VRAM mínima.
- GPU recomendadas: no disponible. El ejemplo no exige GPU concreta; asume cualquier dispositivo CUDA con soporte de bfloat16 o MPS o CPU.
- Cabe en GPU de consumo por el tamaño del repositorio (0,7 GB), pero no hay datos oficiales de consumo de memoria que permitan confirmarlo para modelos concretos como RTX 4090.
- Opciones de despliegue: carga mediante `huggingface_hub` y el script `rawr.py`, con dependencias `torch`, `numpy`, `pillow`, `tifffile` e `imagecodecs`. No figura soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado comparativas ni modelos alternativos en la información proporcionada.

| Modelo | Tipo | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| RAWR-v1 (unography) | Conversión JPEG/PNG a DNG 16 bits | no disponible | MIT | Hugging Face, 127 descargas, 1 like |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo parte de una entrada ya comprimida (JPEG o PNG), por lo que la información ausente en el original no puede recuperarse realmente: la salida DNG de 16 bits amplía el margen de edición, no la fidelidad del origen.
- No se especifica el comportamiento ante entradas que no sean JPEG o PNG, ni los límites de resolución o tamaño de fichero soportados.
- No hay información sobre sesgos de color, fiabilidad por escenas (interiores, piel, altas luces) ni métricas objetivas de fidelidad.
- La compatibilidad visual se declara para Lightroom, Camera Raw, RawMakase y Photopea; otros reveladores pueden interpretar la `ProfileToneCurve` de forma distinta o ignorarla.
- La licencia del modelo es MIT, pero determinadas fuentes de datos de entrenamiento (Cube++, MIT CSAIL Multi-Illumination, *Tears of Steel*) son CC-BY y Signature Edits impone condiciones propias; conviene revisar las obligaciones de atribución si se redistribuye el modelo o se documenta el entrenamiento.
- El repositorio tiene muy poca tracción (127 descargas y 1 like) y no consta pipeline en Hugging Face; no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unography/RAWR-v1
- Space de demostración: https://huggingface.co/spaces/unography/RAWR-jpeg-to-raw
- Imagen de ejemplo del Space: https://huggingface.co/spaces/unography/RAWR-jpeg-to-raw/resolve/main/examples/andrew-s-ouo1hbizWwo-unsplash.jpg
- NAFNet (megvii-research): https://github.com/megvii-research/NAFNet
- DINOv2 with Registers (small): https://huggingface.co/facebook/dinov2-with-registers-small
- Artículo DINOv2: https://arxiv.org/abs/2304.07193
- Simple Baselines for Image Restoration (NAFNet, ECCV 2022): https://arxiv.org/abs/2205.01622
- Vision Transformers Need Registers (ICLR 2024): https://arxiv.org/abs/2309.16588
- Poly Haven HDRIs: https://polyhaven.com/
- Pixls.us RAW Repository: https://raw.pixls.us/
- Cube++: https://datasets.vision.ee.ethz.ch/
- Signature Edits Free RAW License: https://www.signatureedits.com/free-raw-license-terms/
