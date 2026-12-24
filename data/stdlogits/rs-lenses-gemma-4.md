# stdlogits/rs-lenses-gemma-4

## Resumen

`stdlogits/rs-lenses-gemma-4` es un conjunto de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas sobre los modelos `google/gemma-4-12B` y `google/gemma-4-12B-it`, de 12.000 millones de parámetros y 48 capas de anchura 3.840. No es un modelo generativo: son matrices lineales que traducen un vector intermedio del modelo (estado residual o entrada de MLP) a un ranking de tokens, o a la inversa, permitiendo leer qué "dice" o qué "escucha" una neurona o cabeza de atención concreta.

La propuesta se inscribe en la línea de trabajo del *logit lens* y del *Jacobian lens*, pero añade dos operadores diferenciados: la R-lens proyecta la salida de una capa hacia la salida de la penúltima capa (usando la norma final y la matriz de desanclaje `W_U` del modelo), y la S-lens proyecta las embeddings `W_E` hacia la entrada o la salida de una capa. Al estar Gemma 4 equipado con embedders lineales para imagen y audio, las lentes se extienden también a esos dominios: la S-lens puede retrotraer un vector hasta píxeles o muestras de audio.

El artefacto es relevante para investigación en interpretabilidad mecanística porque permite atribuir el comportamiento de cada neurona MLP y cada cabeza de atención de Gemma 4 12B de forma sistemática, y porque se publica junto al dataset `stdlogits/neuron-lens-gemma-4`, que contiene las lecturas de todas las neuronas y cabezas de estos modelos. El código, los métodos y los hallazgos están en el repositorio GitHub de stdlogits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices dispersas de proyección) ajustadas sobre un transformer Gemma 4 12B; no es un modelo generativo |
| Parametros totales | Matrices `[d, d]` con d = 3.840 por capa; 59 MB por capa en la variante it (2,8 GB por fichero). El modelo base subyacente tiene 12B parámetros |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (artefacto de interpretabilidad); las lentes se siembran desde la posición 16 en adelante |
| Tipos de cuantizacion | No aplica; los ficheros son matrices en fp32 |
| Idiomas soportados | No disponible (heredados del modelo base Gemma 4 12B) |
| Licencia | MIT |
| Formato de pesos | Ficheros `.pt` (PyTorch) con diccionarios de matrices fp32 por capa; layout compatible con `camilablank/workspace-lenses` |

## Arquitectura y entrenamiento

Las lentes se ajustan sobre los modelos Gemma 4 12B (base e instruction-tuned) con un único estimador y sobre el mismo corpus de 1.000 documentos web. La R-lens (`J[L]`) se define como el mapeo lineal desde la salida de la capa `L` hasta la salida de la penúltima capa (el residual que entra en el último bloque), y se lee con la norma final y la matriz de desanclaje `W_U` del modelo; las capas `n-2` y `n-1` son la identidad. La S-lens (`K[L]`) mapea las embeddings de tokens hacia la entrada de MLP o la salida de una capa, y permite leer qué entradas producen un vector dado. Existen variantes `mid` (entrada de MLP, residual tras la atención) y `out` (salida de capa / entrada de atención).

Entre los detalles técnicos específicos de Gemma 4 que las lentes modelan están: el *softcap* de logits `30 · tanh(x/30)`, que la R-lens incorpora en sus probabilidades; la escala `√d` con la que las embeddings entran en el residual, que la S-lens reproduce al leer `W_E`; y la exclusión del token `<bos>` (posición 0, *attention sink*) sembrando las lentes desde la posición 16. Además, Gemma 4 usa capas de ventana deslizante con 8 cabezas clave-valor de dimensión 256 y, cada sexta capa, una capa global con una cabeza clave-valor de dimensión 512 cuyas claves son también sus valores.

Para imagen y audio, Gemma 4 no tiene encoder visual ni de audio independiente: una imagen son 64 slots de parches de 48×48 píxeles y un sonido son 64 slots de 40 ms a 16 kHz, cada uno entrando en el residual mediante unas pocas normas y un mapa lineal. Las lentes específicas para esos dominios se ajustan respectivamente sobre las imágenes de validación de COCO 2014 y sobre clips de ESC-50, con bases de dimensión `k = 2048` (imagen) y `k = 640` (audio). Los ficheros `scale.pt` almacenan la desviación típica por coordenada a la entrada de cada norma (`in[L]` y `mid[L]`).

## Capacidades

- Lectura de la salida de cada neurona MLP de Gemma 4 12B en forma de ranking de tokens (R-lens, fichero `r-lens/lens.pt`).
- Lectura de la dirección de lectura de cada neurona MLP (filas gate y up) mediante la S-lens (`s-lens/mid.pt` en su versión inversa o `r-lens/mid.pt`).
- Lectura de lo que "lee" una cabeza de atención (claves y valores) con la S-lens (`s-lens/out.pt` a la salida de la capa `L-1`).
- Lectura de consultas tardías de atención (qué está a punto de decir una posición) con la R-lens (`r-lens/lens.pt`).
- Extensión a dominio visual: lentes ajustadas sobre COCO 2014 que devuelven, además de tokens, direcciones en el espacio de píxeles de la base de 2.048 componentes.
- Extensión a dominio de audio: lentes ajustadas sobre ESC-50 que devuelven direcciones en una base de 640 componentes de muestras de audio.
- Métrica de fiabilidad por capa (diferencia entre mitades del corpus) incluida en la clave `provenance` de cada fichero.

## Casos de uso

- Investigación en interpretabilidad mecanística: usar `r-lens/lens.pt` y `s-lens/mid.pt` para identificar qué neurona MLP de la capa 20 de Gemma 4 12B activa un token concreto en una prompt dada, y comprobar si esa neurona actúa de forma causal con un *ablation study* posterior.
- Auditoría de comportamiento de un modelo en producción: aplicar la R-lens a una representación intermedia de una consulta sensible para ver qué tokens "empuja" hacia arriba el modelo antes de generar, permitiendo detectar sesgos antes de que salgan en la respuesta.
- Análisis de atención en cabezas concretas: leer con `s-lens/out.pt` qué tokens de la capa `L-1` son atendidos por una cabeza de la capa `L`, útil para diagnosticar patrones de copia, inductivos o de *retrieval* en un pipeline de Gemma 4.
- Construcción de datasets de análisis neuronal: las lentes son la base del dataset `stdlogits/neuron-lens-gemma-4`, que se puede cruzar con activaciones de un prompt nuevo para automatizar la anotación de qué hace cada neurona.
- Interpretabilidad multimodal: con `gemma-4-12b/image/s-lens/` se puede leer a qué regiones o píxeles corresponde un vector del residuo cuando Gemma 4 12B procesa una imagen, lo que sirve para evaluar si un fallo de descripción de imagen se origina en una atención defectuosa.
- Análisis de modelos de audio: con `gemma-4-12b/audio/s-lens/` se puede trazar un fallo de clasificación de un clip de ESC-50 hasta las muestras concretas de la señal que empujaron cierta neurona, útil para depurar modelos de audio.
- Validación de interpretaciones de un modelo propio: usar la fiabilidad split-half publicada por capa (`provenance`) para decidir en qué capas tiene sentido aplicar la lente y en qué capas el ruido es demasiado alto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica numérica que aparece en la model card es la fiabilidad split-half por capa, de 0,01 a 0,11 en la R-lens y de 0,01 a 0,11 en la S-lens para `gemma-4-12B-it`, y de 0,01 a 0,11 (R-lens) y de 0,01 a 0,07 (S-lens) para `gemma-4-12B`; más la escala de las embeddings, 0,01 a 0,02 y 0,01 a 0,01 respectivamente. No son resultados de evaluación del modelo sobre tareas de NLP.

## Requisitos de hardware

- Inferencia del artefacto: cada fichero `.pt` ocupa 2,8 GB (48 capas × 59 MB), por lo que aplicarlo a un único prompt o capa requiere cargar una o un número reducido de matrices y basta con 16-32 GB de RAM o VRAM; la memoria para procesar el modelo Gemma 4 12B completo apunta a 24 GB en fp16 para el modelo base.
- GPU recomendadas: cualquier tarjeta con 24 GB o más (RTX 3090/4090, L40S, A6000) para cargar el modelo base completo junto con las lentes; A100/H100 si se quiere procesar corpus grandes en paralelo.
- En GPU de consumo cabe la colección completa: 38 GB de répositorio no caben en una sola GPU consumer, pero solo la variante de una familia (`gemma-4-12b-it/` o `gemma-4-12b/`) ocupa unos pocos GB de matrices, por lo que sí cabe en una RTX 4090 si el modelo base se carga aparte.
- Despliegue: no hay integración oficial con vLLM, llama.cpp, Ollama o TGI; se usa como script PyTorch junto a `transformers` con el modelo base de Gemma 4 y los ficheros `.pt`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Lente | Modelo base | Capas, d | Fiabilidad R-lens | Fiabilidad S-lens | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B (base e it) | 48, 3.840 | 0,01-0,11 | 0,01-0,11 | MIT | Pública en Hugging Face, código en GitHub |
| `stdlogits/rs-lenses-qwen3` | Qwen 3 | no disponible | no disponible | no disponible | no disponible | Pública en Hugging Face |
| `stdlogits/rs-lenses-qwen3.5` | Qwen 3.5 | no disponible | no disponible | no disponible | no disponible | Pública en Hugging Face |
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B | no disponible | no disponible | no disponible | no disponible | Pública en Hugging Face |
| `camilablank/workspace-lenses` | varios | no disponible | no disponible | no disponible | no disponible | Pública en Hugging Face (mismo layout que `lens.pt`) |

## Limitaciones y advertencias

- Las lentes no son un modelo generativo: no se pueden utilizar para generar texto ni como sustituto de Gemma 4 12B.
- Las lentes de la variante `gemma-4-12B-it` se ajustan en la plantilla del modelo base; la model card advierte que las correspondientes a la versión chat (`gemma-4-12B-it`) están pendientes de un run en su plantilla de chat (§16). Esto implica que la lectura en el modo it puede ser menos fiable que en el base hasta que se publique ese run.
- La fiabilidad split-half por capa (0,01-0,11) es baja: las lecturas a capas concretas deben tomarse como indicativas y no deterministas.
- Las lentes se siembran a partir de la posición 16, por lo que no son válidas para analizar el comienzo de una secuencia ni el token `<bos>`, que actúa de *attention sink*.
- La `scale.pt` y las bases de imagen/audio (`k = 2048` y `k = 640`) son específicas del modelo y dominio para el que se ajustaron; no son transferibles entre familias ni entre dominios sin reajuste.
- Aunque la licencia declarada es MIT, el uso comercial de las lentes va acompañado del uso de Gemma 4 12B, sujeto a los términos de Google (Gemma Terms of Use); conviene revisar esa cadena de licencias en un contexto comercial.
- No se han publicado resultados de benchmarks sobre tareas de NLP ni evaluación del artefacto en tareas de interpretabilidad más allá de la fiabilidad split-half.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Modelo base instruction-tuned: https://huggingface.co/google/gemma-4-12B-it
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Dataset de lecturas neuronales asociado: https://huggingface.co/datasets/stdlogits/neuron-lens-gemma-4
- Repositorio de código, métodos y hallazgos: https://github.com/stdlogits/neuron-lens
- Lentes de Qwen 3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes de Qwen 3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes de OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes de Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes de Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes de Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia para workspace lenses: https://huggingface.co/camilablank/workspace-lenses
- Paper citado (identificador arXiv): arxiv:2508.21258
