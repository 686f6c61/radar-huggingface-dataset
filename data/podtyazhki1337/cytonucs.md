# Podtyazhki1337/cytonucs

## Resumen

CytoNucs es un conjunto de modelos preentrenados para segmentación de instancias anidadas (nested instance segmentation) en imágenes de microscopía y volúmenes biomédicos. Lo desarrolla el autor independiente Podtyazhki1337 y se distribuye a través de Hugging Face. El modelo resuelve un problema específico: en imágenes biológicas los objetos están contenidos unos dentro de otros (núcleos dentro de células, nucléolos dentro de núcleos), y la segmentación convencional trata cada nivel por separado sin establecer la relación jerárquica padre-hijo entre ellos.

La propuesta técnica combina StarDist con un mecanismo de refinamiento de máscaras guiado por prompts. Cada objeto de cada nivel recibe una máscara de instancia propia y cada objeto hijo queda vinculado explícitamente a su padre. El repositorio incluye variantes para datos 2D (TissueNet, HeLaCytoNuc, BBBC020) y volúmenes 3D (KiTS23, esferoides HeLa, volúmenes sintéticos de tres niveles).

El modelo es relevante para el análisis de imagen biomédica porque aborda la cuantificación conjunta de estructuras jerárquicas sin anotaciones completas en todos los niveles, e incluye experimentos de anotación parcial que muestran cómo degrada el rendimiento al reducir la supervisión. El repositorio ocupa 15,5 GB y se distribuye en formato TensorFlow (`.weights.h5`), con licencia propia `cytonucs-weights`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarDist con refinamiento de máscaras guiado por prompts (segmentación de instancias anidadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | `cytonucs-weights` (license: other) |
| Formato de pesos | TensorFlow `.weights.h5` (`weights_best.weights.h5`, `weights_final.weights.h5`, `weights_epoch_040.weights.h5`) |

## Arquitectura y entrenamiento

CytoNucs se construye sobre StarDist, un detector de instancias basado en formas estrelladas convexas, al que se añade un módulo de refinamiento de máscaras guiado por prompts para resolver la anidación. La salida es jerárquica: cada objeto de cada nivel recibe su máscara de instancia y cada objeto hijo se vincula a su padre. El modelo admite configuraciones de dos o tres niveles (por ejemplo, núcleo y célula, o nucléolo, núcleo y célula).

El entrenamiento se realizó sobre varios conjuntos de datos con preparaciones específicas documentadas en el repositorio de código: TissueNet v1.1 (2D RGB), HeLaCytoNuc (2D RGB, split limpio), BBBC020 (2D RGB a resolución nativa), KiTS23 (TC volumétrico, HU recortado y remuestreado a 3 × 0,78 × 0,78 mm), volúmenes sintéticos de tres niveles y esferoides HeLa en 3D. Se incluyen ablaciones de pérdidas de anidación y experimentos de anotación parcial (por ejemplo, nucléolos anotados en el 10 % de los núcleos). La versión de los modelos de esferoide HeLa se actualizó el 2026-12-11 para incorporar la anisotropía real del vóxel (12,87 a media resolución XY; 25,75 a resolución completa); los pesos de la primera versión quedan en la revisión `fe9e2bd`.

## Capacidades

- Segmentación de instancias anidadas en 2D y 3D: asigna una máscara a cada objeto de cada nivel jerárquico.
- Vinculación padre-hijo entre niveles (núcleo-célula, nucléolo-núcleo, masa-riñón).
- Segmentación de núcleos y células en imágenes de microscopía de fluorescencia (TissueNet, HeLaCytoNuc, BBBC020).
- Segmentación de tumores o quistes y riñón en TC 3D (KiTS23).
- Segmentación de tres niveles en volúmenes sintéticos (nucléolo, núcleo, célula).
- Segmentación de esferoides HeLa en 3D con anisotropía configurable.
- Entrenamiento con anotación parcial: el modelo mantiene el rendimiento en niveles con supervisión completa aunque otros niveles estén anotados de forma dispersa.
- Refinamiento de máscaras guiado por prompts.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Análisis de citología e histología de fluorescencia: segmentar simultáneamente núcleos y células en imágenes TissueNet para cuantificar ratios núcleo-citoplasma y morfología celular, usando la vinculación padre-hijo para agregar métricas por célula.
- Cuantificación de nucléolos en estudios de biología celular: el modelo de tres niveles permite medir el número y tamaño de nucléolos por núcleo, útil en cribados de estrés nucleolar o de biogénesis ribosomal.
- Segmentación de tumores en TC abdominal: la variante KiTS23 separa masa tumoral o quiste del parénquima renal, adecuada para volumetría preoperatoria y seguimiento de lesiones renales.
- Análisis de esferoides 3D en cribados de fármacos: la variante de esferoide HeLa segmenta núcleos y células en volúmenes completos, permitiendo medir penetración de compuestos y viabilidad en el interior del esferoide.
- Anotación asistida en pipelines de imagen biomédica: el modelo puede generar máscaras iniciales que un experto corrige, reduciendo el coste de anotación en experimentos con anotación parcial (el autor documenta el impacto de anotar solo el 10-50 % de los objetos).
- Control de calidad en experimentos de microscopía de alto contenido: la vinculación padre-hijo permite detectar objetos huérfanos o mal segmentados (núcleos sin célula asignada) como señal de artefactos de imagen o de fallos de tinción.
- Procesamiento por bloques (tiling) de imágenes de gran tamaño: el código incluye `evaluate_blocks.py` con tiling StarDist para volúmenes de esferoides, aplicable a muestras que no caben en memoria de una sola pasada.

## Benchmarks y rendimiento

Resultados publicados en la model card (AP inner / AP outer / linked JTPR, salvo indicación):

| Conjunto | Modelo | AP nivel interno | AP nivel externo | JTPR vinculado |
|---|---|---|---|---|
| TissueNet v1.1 (test) | `tissuenet_e7_b32` | 0,652 | 0,534 | 0,886 |
| TissueNet v1.1 (held-out) | `tissuenet_e7_b32` | 0,580 | 0,472 | 0,853 |
| HeLaCytoNuc (test dibujado a mano) | `helacytonuc_e7_clean` | 0,493 | 0,324 | 0,736 |
| HeLaCytoNuc (test CellProfiler) | `helacytonuc_e7_clean` | 0,698 | 0,424 | 0,838 |
| BBBC020 (test) | `bbbc020_e7` | 0,525 | 0,464 | 0,923 |
| KiTS23 (test) | `kits_e8` | 0,166 | 0,838 | 0,621 |
| Sintético 3 niveles (test) | `h3l_syn_rerun` | 0,141 / 0,515 / 0,585 | — | 0,528 / 0,848 |
| Esferoide HeLa (test) | `e_zaug` | 0,316 | 0,240 | 0,679 |
| Esferoide HeLa (test) | `p_all` | 0,316 | 0,236 | 0,625 |

Ablaciones de anotación parcial (sintético, seed 0): con nucléolos anotados en el 10 % de los núcleos, AP del nucléolo baja a 0,037 mientras el núcleo (0,514) y la célula (0,582) se mantienen. Sin pérdidas de anidación, AP del nucléolo cae a 0,051 y el JTPR nucléolo-núcleo a 0,323.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio pesa 15,5 GB, pero incluye múltiples variantes; el consumo por modelo individual no está documentado.
- GPU recomendadas: no disponible. Al ser un modelo TensorFlow/StarDist, se puede ejecutar en GPU NVIDIA con CUDA, pero la model card no especifica modelos concretos.
- ¿Cabe en GPU consumer? No confirmado; el tamaño del repo (15,5 GB) sugiere que una variante individual podría caber en GPUs con 8-24 GB, pero no hay datos publicados.
- Opciones de despliegue: TensorFlow (librería nativa). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Niveles anidados | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CytoNucs | StarDist + refinamiento por prompts | Sí (2-3 niveles) | Imagen 2D RGB / volumen 3D | `cytonucs-weights` | Hugging Face + GitHub |
| StarDist (original) | Detección de instancias con formas estrelladas | No | Imagen 2D / volumen 3D | BSD-3 (código) | GitHub, ampliamente usado |
| Cellpose | Segmentación de instancias con modelos generalistas | No (por nivel) | Imagen 2D / volumen 3D | BSD-3 (código) | GitHub, muy extendido |
| Mesmer (DeepCell) | Segmentación de núcleos y células en tejido | Parcial (núcleo-célula por postproceso) | Imagen 2D de fluorescencia | Modificada (DeepCell) | GitHub, API en la nube |

No se dispone de comparaciones directas publicadas entre CytoNucs y estos modelos en la información proporcionada; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Modelo de nicho: solo válido para segmentación de imagen biomédica; no es un modelo de lenguaje ni un asistente general.
- Licencia `cytonucs-weights` (license: other): las condiciones exactas de uso comercial no están detalladas en la información disponible; es necesario consultar el repositorio del autor antes de un uso en producción.
- Requiere preparación específica de los datos de entrada (orden de canales, recorte de HU, remuestreo, anisotropía) documentada por conjunto de datos; usar una preparación distinta degrada el rendimiento.
- El rendimiento en KiTS23 para el nivel interno (masa tumoral) es bajo (AP 0,166), lo que limita su uso en volumetría tumoral automatizada sin revisión.
- Los resultados en el conjunto sintético de tres niveles son modestos (AP del nucléolo 0,141), y la anotación parcial degrada fuertemente el nivel interno.
- Riesgo de sobreajuste al dominio: los modelos están entrenados por conjunto de datos y no hay evidencia de generalización a modalidades no vistas.
- No hay información sobre sesgos demográficos, pero al tratarse de imágenes biológicas, la variabilidad de tinción, microscopio y preparación puede introducir sesgos de dominio.
- No se documentan latencias ni requisitos de hardware, lo que dificulta la planificación de despliegues en producción.
- Repositorio de 15,5 GB: la descarga y el almacenamiento pueden ser costosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Podtyazhki1337/cytonucs
- Código, entrenamiento y evaluación: https://github.com/podtyazhki1337/Cyto-Nucs-Stardist-2D-3D
- Dataset sintético: https://huggingface.co/datasets/Podtyazhki1337/cytonucs-synthetic
- Imágenes y anotaciones del esferoide HeLa: https://doi.org/10.6084/m9.figshare.24982227
