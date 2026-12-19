# ZhengPeng7/BiRefNet_lite-matting

## Resumen

BiRefNet_lite-matting es la variante especializada en matting general (extraccion de primer plano con canal alfa) de la familia BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation), desarrollada por Peng Zheng y colaboradores de la Nankai University, Northwestern Polytechnical University, National University of Defense Technology, Aalto University, Shanghai AI Laboratory y University of Trento. Resuelve el problema de la segmentacion dicotomica de imagen (DIS) de alta resolucion y la generacion de mascaras de primer plano con bordes finos, un caso de uso critico en eliminacion de fondos, edicion grafica y segmentacion de anime.

El modelo es una red de segmentacion de imagenes de 44,36 millones de parametros, publicada en formato safetensors con codigo personalizado (`custom_code`) y compatible con `transformers` y `transformers.js`. Se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones, y su repo ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegue en entornos con recursos limitados. La variante `lite` reduce el coste computacional respecto al BiRefNet completo manteniendo metricas muy altas en los conjuntos de validacion de matting.

La relevancia actual radica en que combina calidad de matting de alta resolucion (S-measure 0,978 en TE-P3M-500-NP y 0,970 en TE-AM-2k) con un tamano de modelo lo suficientemente pequeno para inferencia en GPU de consumo, y con soporte nativo en el ecosistema Hugging Face (pipeline `image-segmentation`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentacion de imagenes con referencias bilaterales (BiRefNet, segun paper arXiv:2401.03407); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 44.362.660 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin idioma textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

BiRefNet es una arquitectura de segmentacion de imagen propuesta en el paper "Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2401.03407). El modelo emplea un mecanismo de referencia bilateral para refinar la localizacion de objetos y los bordes en imagenes de alta resolucion, orientado a tareas de segmentacion dicotomica (separar primer plano y fondo). La model card no detalla el backbone concreto ni el numero de capas de esta variante `lite`, por lo que esos datos se consideran no disponibles.

El entrenamiento de esta variante de matting se realizo sobre los siguientes conjuntos: P3M-10k (excepto TE-P3M-500-NP), TR-humans, AM-2k, AIM-500, Human-2k (sintetizado con BG-20k), Distinctions-646 (sintetizado con BG-20k), HIM2K y PPM-100. La validacion se realizo sobre TE-P3M-500-NP. No se especifica en la informacion disponible el numero total de tokens, imagenes o iteraciones, ni si se emplearon tecnicas de RLHF/DPO (no aplicables a un modelo de segmentacion).

## Capacidades

- Segmentacion dicotomica de imagen de alta resolucion (separacion primer plano/fondo).
- Matting general con generacion de mascaras de primer plano y bordes finos.
- Eliminacion de fondos (background removal) en imagenes.
- Generacion de mascaras (mask generation) para pipelines de edicion.
- Segmentacion de objetos salientes (Salient Object Detection).
- Segmentacion especializada en anime (Anime Segmentation).
- Inferencia via `transformers` (pipeline `image-segmentation`) y `transformers.js`.
- Compatible con endpoints de Hugging Face.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Eliminacion de fondos en produccion para e-commerce: el modelo genera mascaras de primer plano con bordes precisos sobre imagenes de producto; su S-measure de 0,978 en TE-P3M-500-NP y su tamano de 44,36 M de parametros permiten procesar lotes de imagenes en GPU de consumo.
- Segmentacion de personajes de anime: la variante esta entrenada con AM-2k y AIM-500 y etiquetada para Anime Segmentation, por lo que es adecuada para pipelines de edicion de ilustracion y video.
- Edicion fotografica y retoque: el matting general con canal alfa permite extraer sujetos (personas, objetos) para composicion en herramientas de diseno, aprovechando el entrenamiento en TR-humans, Human-2k, Distinctions-646, HIM2K y PPM-100.
- Automatizacion de flujos de edicion de video: la generacion de mascaras por fotograma permite integrar el modelo en pipelines de segmentacion de video para sustitucion de fondos o efectos.
- Preprocesado para modelos generativos: las mascaras de alta calidad sirven como condicionamiento para inpainting, outpainting o generacion controlada por region.
- Segmentacion en aplicaciones de vision por computador: deteccion de objetos salientes en imagenes medicas, industriales o de vigilancia donde se requiere separar el objeto de interes del fondo.
- Despliegue en navegador o edge: la compatibilidad con `transformers.js` y el tamano de repo de 0,1 GB permiten ejecutar la segmentacion en entornos ligeros sin servidor GPU dedicado.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante BiRefNet-matting (epoch 100):

| Dataset | Metodo | Smeasure | maxFm | meanEm | MSE | maxEm | meanFm | wFmeasure | adpEm | adpFm | HCE | mBA | maxBIoU | meanBIoU |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TE-P3M-500-NP | BiRefNet-matting--epoch_100 | 0,978 | 0,996 | 0,990 | 0,003 | 0,996 | 0,987 | 0,989 | 0,962 | 0,980 | 0,000 | 0,825 | 0,934 | 0,888 |
| TE-AM-2k | BiRefNet-matting--epoch_100 | 0,970 | 0,995 | 0,989 | 0,003 | 0,996 | 0,986 | 0,987 | 0,985 | 0,990 | 0,000 | 0,830 | 0,937 | 0,876 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 44,36 M de parametros en precision completa (FP32) los pesos ocupan aproximadamente 177 MB, y en FP16 aproximadamente 89 MB, a lo que hay que sumar la memoria de activaciones dependiente de la resolucion de imagen.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo es viable en GPU de consumo (por ejemplo, RTX 4090) y en GPU de datacenter (A100, H100), aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: si, por el tamano de pesos (repo de 0,1 GB); no se detallan modelos concretos verificados.
- Opciones de despliegue: `transformers` (pipeline `image-segmentation`), `transformers.js`, endpoints de Hugging Face y la libreria `birefnet` con `custom_code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, otras variantes de BiRefNet o modelos de matting alternativos) con metricas en los mismos conjuntos. La model card remite a la variante principal BiRefNet_lite y al repositorio GitHub de BiRefNet para mas informacion, pero no incluye tablas comparativas con terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con conjuntos centrados en humanos, anime y objetos salientes, el rendimiento puede degradarse en dominios no representados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en segmentacion, el riesgo es producir mascaras incorrectas o bordes imprecisos en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); no se especifican restricciones de resolucion de entrada.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: requiere `custom_code` y la libreria `birefnet` para cargar los pesos, lo que implica dependencias adicionales respecto a un modelo estandar de `transformers`; no se documentan requisitos de precision, resolucion maxima ni tiempos de inferencia.
- La model card advierte de que este repo contiene los pesos oficiales solo para matting general; para otras tareas debe consultarse el repo principal BiRefNet_lite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet_lite-matting
- Repo principal BiRefNet_lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Modelo BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
- Repositorio GitHub: https://github.com/ZhengPeng7/BiRefNet
- Paper arXiv: https://arxiv.org/pdf/2401.03407
- Pagina del proyecto: https://www.birefnet.top
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Colab de inferencia de imagen unica: https://colab.research.google.com/drive/14Dqg7oeBkFEtchaHLNpig2BcdkZEogba?usp=drive_link
- Colab de inferencia y evaluacion: https://colab.research.google.com/drive/1MaEiBfJ4xIaZZn0DqKrhydHB8X97hNXl#scrollTo=DJ4meUYjia6S
- Version en chino de la model card: https://drive.google.com/file/d/1aBnJ_R9lbnC2dm8dqD0-pzP2Cu-U1Xpt/view?usp=drive_link
- Recursos adicionales (Drive): https://drive.google.com/drive/folders/1s2Xe0cjq-2ctnJBR24563yMSCOu4CcxM
