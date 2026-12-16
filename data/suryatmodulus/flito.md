# suryatmodulus/FLiTo

## Resumen

FLiTo (Fast High-Fidelity 3D Generation via Image Supervision) es un modelo de generación de 3D a partir de una sola imagen desarrollado por Apple AIML Research, publicado en el repositorio `suryatmodulus/FLiTo` en Hugging Face. Se trata de un generador de destilación de un paso que produce los tokens latentes del tokenizador de LiTo (Surface Light Field Tokenization, ICLR 2026), los cuales se decodifican en gaussianas 3D con apariencia dependiente de la vista y en mallas poligonales.

Su relevancia radica en la velocidad: genera los tokens latentes y los decodifica a gaussianas 3D en 0,2 s sobre una GPU B200 y en 3,2 s sobre un MacBook con M5 Max, promediado sobre 50 objetos de Objaverse. Frente al teacher de flow-matching (25 pasos Heun, CFG 3.0), que tarda 5,1 s en B200 y 188 s en M5 Max, FLiTo reduce el coste de inferencia en más de un orden de magnitud manteniendo la calidad mediante pérdidas de destilación diseñadas específicamente para preservar la fidelidad de LiTo.

El modelo se distribuye en formato MLX (librería `mlx`), con checkpoints en `.ckpt`, y está entrenado sobre los datasets `allenai/objaverse` y `allenai/objaverse-xl`. El repositorio ocupa 33,5 GB e incluye generadores de 1 y 4 pasos, teachers, tokenizadores y cabezas auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de destilación de un paso sobre tokenizador LiTo (Surface Light Field Tokenization); codificador de imagen DINOv2 (stock de Meta) |
| Parametros totales | No disponible (los checkpoints individuales oscilan entre 0,33 GB y 8,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apple Machine Learning Research Model license (`apple-amlr`) |
| Formato de pesos | `.ckpt` (checkpoints MLX) |
| Entrada | Imagen de 518 x 518 píxeles |
| Salida | Gaussianas 3D con apariencia dependiente de la vista y mallas (SDF y PBR) |
| Libreria | MLX |
| Tamano del repo | 33,5 GB |
| Pipeline | `image-to-3d` |

## Arquitectura y entrenamiento

FLiTo es un generador de destilación que aprende a producir en uno (o cuatro) pasos los tokens latentes del tokenizador de LiTo. LiTo tokeniza campos de luz de superficie y su decodificador convierte esos tokens en gaussianas 3D con apariencia dependiente de la vista y en mallas. El generador incorpora un codificador de imagen basado en DINOv2 (stock de Meta, descargado vía `torch.hub`, licencia Apache-2.0) que procesa la imagen de entrada de 518 x 518.

El entrenamiento parte de un teacher de flow-matching de LiTo (`flito_teacher_fm.ckpt`, 25 pasos Heun con CFG 3.0) y de un teacher MeanFlow (`flito_teacher_meanflow.ckpt`, 7,0 GB), del que arrancan las recetas de 1 paso y de inicialización MF. Existen dos recetas de destilación a 4 pasos: DMD init (`flito_4step_dmdinit.ckpt`, 3,6 GB, con una etapa 1 de 8,6 GB) y MF init (`flito_4step_mfinit.ckpt`, 4,1 GB). La innovación técnica principal son las pérdidas de destilación diseñadas para retener la calidad de LiTo durante la destilación, lo que permite colapsar el muestreo de 25 pasos a 1 paso sin degradar la fidelidad. Los datos de entrenamiento provienen de Objaverse y Objaverse-XL. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de 3D a partir de una sola imagen (image-to-3D) en un paso o cuatro pasos.
- Producción de gaussianas 3D con apariencia dependiente de la vista.
- Decodificación a mallas: malla SDF y malla PBR (esta última en desarrollo, mediante `lito_ovoxel_head.ckpt`).
- Tokenización de campos de luz de superficie mediante el tokenizador LiTo.
- Inferencia rápida: 0,2 s en B200 y 3,2 s en M5 Max por imagen (promedio sobre 50 objetos de Objaverse), excluyendo la eliminación de fondo y el guardado del resultado.
- Ejecución en Apple Silicon mediante MLX y en Linux con GPU NVIDIA.
- No dispone de capacidades de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado rápido de activos 3D en pipelines de diseño: el modelo convierte una imagen de producto o concepto en gaussianas 3D en 0,2 s en B200, lo que permite iterar sobre variaciones de diseño sin esperar minutos por render.
- Generación de activos para escenas de realidad aumentada y virtual: las gaussianas 3D con apariencia dependiente de la vista son adecuadas para representar objetos capturados desde una sola foto en visores web o móviles.
- Reconstrucción de mallas para impresión 3D o motores de juego: la decodificación a malla SDF permite obtener geometría utilizable en herramientas de modelado, aunque la malla PBR está marcada como trabajo en curso.
- Catalogación de inventario en comercio electrónico: a partir de la foto de un producto se genera una representación 3D navegable, útil para fichas de producto con vista 360 grados.
- Investigación en destilación de modelos generativos 3D: los checkpoints de teachers, etapas intermedias y tokenizadores permiten reproducir y extender las recetas de destilación DMD y MF.
- Demostración interactiva en local: el demo FastAPI (`fastapi_flito_demo.py`) permite servir el modelo en un Mac con Apple Silicon para pruebas de concepto sin infraestructura de GPU.
- Generación de datos sintéticos 3D para entrenamiento de otros modelos: la velocidad de un paso facilita producir grandes volúmenes de objetos 3D a partir de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son tiempos de inferencia:

| Modelo | Tamano | Runtime (B200) | Runtime (M5 Max) |
|---|---|---|---|
| `flito_1step.ckpt` (1 paso) | 4,1 GB | 0,2 s | 3,2 s |
| `flito_4step_dmdinit.ckpt` (4 pasos, DMD init) | 3,6 GB | 0,3 s | 8,5 s |
| `flito_4step_mfinit.ckpt` (4 pasos, MF init) | 4,1 GB | 0,4 s | 9 s |
| `flito_teacher_fm.ckpt` (teacher, 25 pasos Heun, CFG 3.0) | 3,6 GB | 5,1 s | 188 s |

Los tiempos cubren de la imagen de entrada a las gaussianas 3D (generación de tokens latentes más decodificación), promediados sobre 50 objetos de Objaverse, y excluyen la eliminación de fondo y el guardado del resultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los checkpoints del generador ocupan entre 3,6 GB y 4,1 GB en disco; el teacher MeanFlow ocupa 7,0 GB y la etapa 1 de la receta DMD 8,6 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead del codificador DINOv2 y del decodificador.
- GPU recomendadas: NVIDIA B200 (0,2 s por imagen con el generador de 1 paso); cualquier GPU NVIDIA con memoria suficiente para el checkpoint y el codificador.
- Apple Silicon: funciona en MacBook con M5 Max (3,2 s por imagen con el generador de 1 paso) mediante MLX.
- Cabe en GPU consumer: no disponible (no se especifican requisitos para RTX 4090 u otras GPU consumer).
- Opciones de despliegue: MLX en Apple Silicon; Linux con GPU NVIDIA; demo FastAPI incluido (`demos/flito/fastapi_flito_demo.py`) con selección de checkpoint mediante `--checkpoint_url`; descarga de checkpoints con `hf download`.
- Latencia y throughput estimados: 0,2 s (B200, 1 paso), 3,2 s (M5 Max, 1 paso), 0,3-0,4 s (B200, 4 pasos), 8,5-9 s (M5 Max, 4 pasos), 5,1 s / 188 s para el teacher de 25 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Runtime (B200) | Runtime (M5 Max) | Licencia |
|---|---|---|---|---|---|
| FLiTo 1-step | Generador destilado image-to-3D | 1 | 0,2 s | 3,2 s | Apple AMLR |
| FLiTo 4-step (DMD init) | Generador destilado image-to-3D | 4 | 0,3 s | 8,5 s | Apple AMLR |
| FLiTo 4-step (MF init) | Generador destilado image-to-3D | 4 | 0,4 s | 9 s | Apple AMLR |
| LiTo flow-matching teacher | Teacher image-to-3D | 25 (Heun, CFG 3.0) | 5,1 s | 188 s | Apple AMLR |

No se dispone de datos de benchmarks ni de comparativas con modelos externos de image-to-3D en la información proporcionada.

## Limitaciones y advertencias

- La malla PBR está marcada como trabajo en curso (`lito_ovoxel_head.ckpt`).
- Los tiempos de inferencia excluyen la eliminación de fondo y el guardado del resultado; el pipeline completo es más lento.
- El eliminador de fondo por defecto del demo, BRIA RMBG-2.0, tiene licencia solo para uso no comercial; para uso comercial es necesario sustituirlo.
- Los checkpoints se publican bajo la Apple Machine Learning Research Model license, cuyos términos deben revisarse antes de uso comercial.
- El código descarga modelos de terceros en tiempo de ejecución (DINOv2, Apache-2.0; BRIA RMBG-2.0) que mantienen sus propias licencias.
- Los checkpoints no incluyen pesos de DINOv2 ni la pérdida LPIPS del tokenizador; se construyen o descargan en tiempo de ejecución.
- El paper y la entrada BibTeX del README contienen marcadores `TODO(release)` sin URL definitiva, por lo que la referencia académica no está disponible.
- No hay información sobre sesgos, tasas de alucinación geométrica ni evaluación cuantitativa de calidad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y el autor del espacio (`suryatmodulus`) no coincide con el autor original citado en la model card (Apple AIML Research); conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/FLiTo
- Model card original (referenciada): https://huggingface.co/apple/FLiTo
- Project page: https://apple-aiml-research.github.io/ml-flito/
- Code: https://github.com/apple-aiml-research/ml-flito
- LiTo (tokenizador base): https://github.com/apple/ml-lito
- Paper: https://arxiv.org/abs/XXXX.XXXXX (marcador TODO en la model card; URL no disponible)
- Acknowledgements / licencias de terceros: https://github.com/apple-aiml-research/ml-flito/blob/main/ACKNOWLEDGEMENTS
- Datasets: https://huggingface.co/datasets/allenai/objaverse y https://huggingface.co/datasets/allenai/objaverse-xl
