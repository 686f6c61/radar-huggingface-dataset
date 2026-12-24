# Podtyazhki1337/cytonucs

## Resumen

CytoNucs es una coleccion de modelos preentrenados de segmentacion de instancias con objetos anidados (nested instance segmentation), desarrollada por Podtyazhki1337 y publicada en Hugging Face. El modelo resuelve un problema concreto de imagen biomedica: asignar una mascara de instancia a cada objeto de cada nivel jerarquico (por ejemplo, nucleos y celulas) y enlazar cada objeto hijo con su padre. Combina el framework StarDist con un mecanismo de refinamiento de mascaras guiado por prompts.

La relevancia actual del proyecto radica en que cubre aplicaciones tanto 2D (microscopia, TissueNet, HeLaCytoNuc, BBBC020) como 3D (volumenes sinteticos, esferoides de HeLa y TC de KiTS23 para tumores y rinones). El repositorio ocupa 15.5 GB e incluye multiples variantes de pesos, una version con datos parcialmente anotados y ablaciones sistematicas, todo respaldado por un preprint en bioRxiv y codigo de entrenamiento y evaluacion publico.

Los pesos se distribuyen en formato TensorFlow/Keras (`.weights.h5`) bajo la libreria TensorFlow, con licencia propia denominada `cytonucs-weights`. El proyecto esta orientado a investigadores en imagen biomedica mas que a despliegues de produccion generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes StarDist (segmentacion de instancias basada en mapas de distancia) con enlace jerarquico entre niveles y refinamiento de mascaras guiado por prompts |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precision completa de entrenamiento, formato `.weights.h5`) |
| Idiomas soportados | no disponible (modelo de imagenes, sin capacidades linguisticas) |
| Licencia | cytonucs-weights (licencia propia, campo `license: other` en Hugging Face) |
| Formato de pesos | TensorFlow/Keras (`.weights.h5`) |
| Library | tensorflow |
| Pipeline | image-segmentation |
| Tamano del repositorio | 15.5 GB |

## Arquitectura y entrenamiento

CytoNucs emplea el framework StarDist, una familia de redes de segmentacion de instancias que predicen mapas de distancia y flujos de objetos en lugar de solo probabilidades por pixel. Sobre esa base se anade un esquema jerarquico que permite segmentar niveles anidados: cada nivel (por ejemplo, nucleolo, nucleo y celula, o masa y rinon) recibe su propia mascara de instancia y los objetos hijos se enlazan a sus padres. La model card menciona tambien un refinamiento de mascaras guiado por prompts, que se aplica posteriormente a la segmentacion de StarDist.

El entrenamiento se realizo sobre varios conjuntos de datos segun la variante: TissueNet v1.1, HeLaCytoNuc, BBBC020, KiTS23 e volumenes sinteticos de dos y tres niveles. Los pesos mostrados corresponden a distintas epocas (por ejemplo, `weights_best.weights.h5` o `weights_final.weights.h5` de la epoca 120). La model card documenta ablaciones sistematicas sobre anotacion parcial (por ejemplo, nucleolos anotados en solo el 10 % de los nucleos) y sobre la perdida de anidamiento (nesting losses), comparando el efecto de retirar dicha perdida. Para los volumenes 3D de esferoides de HeLa se introdujo anisotropia basada en el tamano de voxel (12.87 a media resolucion XY, 25.75 a resolucion completa), y se ofrecen variantes de validacion cruzada (`e_zaug_cv1` a `e_zaug_cv3`) junto con un preentrenamiento sintetico (`a1_syn_pre2`). No se especifica el numero total de tokens ni el detalle del dataset de entrenamiento en terminos de composicion exacta mas alla de los conjuntos citados.

## Capacidades

- Segmentacion de instancias 2D con objetos anidados (nucleos y celulas) en imagenes RGB de microscopia.
- Segmentacion de instancias 3D en volumenes (TC de KiTS23, esferoides de HeLa y volumenes sinteticos de tres niveles).
- Enlace jerarquico entre niveles: cada objeto hijo queda vinculado a su objeto padre.
- Refinamiento de mascaras guiado por prompts.
- Manejo de anotacion parcial y escenarios con distintos niveles de sparse labelling.
- Evaluacion mediante metricas de promedio de precision (AP) por nivel y JTPR enlazado (linked JTPR).
- Compatible con el framework StarDist, lo que facilita la integracion con tuberias de imagen biomedica.
- No dispone de capacidades de texto, generacion, vision general, tool calling ni agentes, al ser un modelo especializado en imagen.

## Casos de uso

- Segmentacion de nucleos y celulas en imagenes de microscopia de fluorescencia: usando la variante `tissuenet_e7_b32` con entrada RGB (tincion nuclear en verde, membrana en azul), el modelo asigna mascaras de instancia a nucleos y celulas y enlaza cada nucleo con su celula, lo que permite analisis morfologicos por celula.
- Analisis de cultivos celulares etiquetados: la variante `helacytonuc_e7_clean` (citoplasma en rojo, nucleos en azul) obtiene AP de 0.698 y 0.424 en el test de CellProfiler, adecuada para pipelines de fenotipado celular.
- Segmentacion de celulas inmunes en imagenes BBBC020: el modelo `bbbc020_e7` procesa la imagen combinada c1+c5 (CD11b en rojo, DAPI en azul) a resolucion nativa, con linked JTPR de 0.923 en test.
- Segmentacion de organos y tumores en TC 3D: la variante `kits_e8`, entrenada sobre KiTS23 a 3 x 0.78 x 0.78 mm con HU recortado y remuestreado, separa masas (tumor o quiste) de rinon, con AP de rinon de 0.838 en test.
- Volumenes sinteticos de tres niveles (nucleolo, nucleo, celula): `h3l_syn_rerun` permite experimentar con segmentacion jerarquica de tres niveles y evaluar el efecto de anotacion parcial sin necesidad de datos reales costosos.
- Esferoides 3D de HeLa: las variantes `e_zaug` y `p_all` segmentan nucleos y celulas en volumenes con anisotropia corregida, utiles en estudios de organoides y esferoides con resolucion Z no isotropica.
- Validacion de metodos con anotacion parcial: las variantes `p_k50_s0`, `p_k20_s0` y `p_k5_s0` permiten estudiar cuanto se degrada la segmentacion cuando solo una fraccion de las celulas tiene anotacion, util para planificar anotaciones en proyectos nuevos.
- Investigacion reproducible en imagen biomedica: el codigo de entrenamiento y evaluacion publico (`Cyto-Nucs-Stardist-2D-3D`) y las ablaciones documentadas permiten reproducir y extrapolar resultados a nuevos datos.

## Benchmarks y rendimiento

Los resultados proporcionados en la model card (AP por nivel y linked JTPR) se resumen a continuacion.

| Variante | Dataset | AP inner / AP outer / linked JTPR |
|---|---|---|
| `tissuenet_e7_b32` | TissueNet v1.1 (test) | 0.652 / 0.534 / 0.886 |
| `tissuenet_e7_b32` | TissueNet v1.1 (held-out) | 0.580 / 0.472 / 0.853 |
| `helacytonuc_e7_clean` | HeLaCytoNuc (hand-drawn test) | 0.493 / 0.324 / 0.736 |
| `helacytonuc_e7_clean` | HeLaCytoNuc (CellProfiler test) | 0.698 / 0.424 / 0.838 |
| `bbbc020_e7` | BBBC020 (test) | 0.525 / 0.464 / 0.923 |
| `kits_e8` | KiTS23 (test) | 0.166 / 0.838 / 0.621 |
| `h3l_syn_rerun` | Sintetico 3 niveles (test) | 0.141 / 0.515 / 0.585 |
| `e_zaug` | HeLa spheroid 3D (test) | 0.316 / 0.240 / 0.679 |
| `p_all` | HeLa spheroid 3D (test) | 0.316 / 0.236 / 0.625 |
| `cyto_fullres` | HeLa spheroid 3D a resolucion completa (test) | 0.283 / 0.192 / 0.554 |
| `h3l_syn_2l_rerun` | Sintetico 2 niveles (test) | 0.592 / 0.678 (nucleo / celula), JTPR 0.866 |

No se han publicado resultados de benchmarks en la informacion disponible comparando directamente con modelos de terceros (por ejemplo, Cellpose o Mesmer); las cifras anteriores son las reportadas por los autores para los propios modelos.

## Requisitos de hardware

- El tamano del repositorio (15.5 GB) indica que el proyecto agrupa decenas de variantes de pesos; no se especifica el tamano individual de cada modelo ni los parametros totales, por lo que la VRAM necesaria por inferencia no esta cuantificada en la informacion disponible.
- GPU recomendadas: no disponible (no se especifican modelos concretos de GPU en la model card).
- No se indica si cabe en GPU de consumo (por ejemplo, RTX 4090) ni el consumo estimado.
- Opciones de despliegue: al estar en formato TensorFlow/Keras (`.weights.h5`) con la libreria TensorFlow y basarse en StarDist, el despliegue natural es mediante TensorFlow o Keras en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son stacks de LLM y no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CytoNucs | Segmentacion de instancias con objetos anidados (StarDist + refinamiento) | 2D RGB y 3D (TC, volumenes) | Mascaras por nivel + enlaces padre-hijo | cytonucs-weights (propia) | Hugging Face (`Podtyazhki1337/cytonucs`), codigo en GitHub |
| StarDist (original) | Segmentacion de instancias 2D/3D | Imagenes de microscopia | Mascaras de instancia | BSD 3-Clause (proyecto original) | GitHub `stardist/stardist`, PyPI |
| Cellpose | Segmentacion de instancias 2D/3D | Imagenes de microscopia | Mascaras de instancia | BSD 3-Clause (proyecto original) | GitHub, PyPI |
| Modelos de terceros para objetos anidados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos conocidos del mismo ambito (segmentacion de instancias en microscopia) que aparecen mencionados o son claramente afines; no se dispone de datos de rendimiento comparativo en la informacion proporcionada para cuantificar la diferencia de AP entre CytoNucs y esos modelos.

## Limitaciones y advertencias

- Licencia `cytonucs-weights`: es una licencia propia con campo `license: other` en Hugging Face. No se detallan los terminos concretos; es imprescindible revisar la licencia antes de cualquier uso comercial o de redistribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe comunidad de usuarios validada que haya reportado problemas o mejoras.
- Los resultados de AP son muy variables segun la variante: por ejemplo, `kits_e8` obtiene AP de 0.166 para masa frente a 0.838 para rinon, y las variantes de anotacion parcial en esferoides (`p_k5_s0`, `p_two`) bajan notablemente (AP de nucleo 0.101 y 0.132 respectivamente). El rendimiento depende criticamente del dataset y del nivel.
- Las variantes 3D requieren tratar la anisotropia del voxel (12.87 a media resolucion XY, 25.75 a resolucion completa); usar pesos con anisotropia incorrecta degrada el rendimiento. La primera release usaba anisotropia 2.5 y sus pesos quedan en la revision `fe9e2bd`.
- Los datos de entrada tienen formatos y canales de color especificos por variante (por ejemplo, TissueNet: nuclear en verde y membrana en azul; HeLaCytoNuc: citoplasma en rojo y nucleos en azul); alimentar los canales en el orden equivocado puede invalidar los resultados.
- No hay informacion sobre sesgos, alucinacion (en sentido de falsos positivos de segmentacion) ni sobre robustez frente a dominios de imagenes distintos a los de entrenamiento.
- El tamano del repositorio (15.5 GB) implica requisitos de almacenamiento considerables; no se especifica la VRAM necesaria por variante.
- Es un modelo exclusivamente de imagen: no soporta texto, razonamiento, codigo ni agentes, por lo que no es comparable con modelos de lenguaje.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Podtyazhki1337/cytonucs
- Dataset sintetico: https://huggingface.co/datasets/Podtyazhki1337/cytonucs-synthetic
- Codigo, entrenamiento y evaluacion: https://github.com/podtyazhki1337/Cyto-Nucs-Stardist-2D-3D
- Preprint bioRxiv: https://doi.org/10.64898/2026.12.11.771006
- Datos de esferoides de HeLa (Piccinini y Diosdi, 2024): https://doi.org/10.6084/m9.figshare.24982227
