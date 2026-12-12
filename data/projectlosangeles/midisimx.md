# projectlosangeles/midisimx

## Resumen

midisimx es un modelo de embeddings para calcular, buscar y analizar similitud entre archivos MIDI a escala. Lo desarrolla projectlosangeles (Alex Sokolov) como una bifurcacion mejorada y unificada de su predecesor midisim, y se distribuye bajo licencia Apache 2.0. El modelo transforma secuencias de eventos MIDI en vectores densos de 768 dimensiones que permiten comparar piezas musicales mediante similitud coseno, habilitando tareas de descubrimiento musical, identificacion de artistas y busqueda por similitud sobre corpus de millones de archivos.

La relevancia de midisimx radica en su escala y en la unificacion arquitectonica: sustituye los dos modelos mas pequenos de midisim por un unico transformer de 16 capas y 12 cabezas de atencion, entrenado sobre mas de 3 millones de MIDIs filtrados y procesados (frente al millon de MIDIs en bruto de la version anterior). Incorpora ademas una representacion de eventos MIDI mas rica, con tiempo de inicio, nota o acorde, altura y duracion.

El modelo se publica junto a un paquete PyPI (`midisimx`), conjuntos de embeddings precalculados sobre el Discover MIDI Dataset (3,2 millones de MIDIs) y el LAKH MIDI Dataset (17.203 MIDIs), y muestras de resultados de busqueda por similitud. No es un modelo generativo de texto: es un codificador especializado en musica simbolica, por lo que sus capacidades se limitan a la representacion y comparacion de MIDI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (x-transformers 2.3.1), codificador unico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `.pth`; inferencia en bf16 documentada) |
| Idiomas soportados | ingles (metadatos y documentacion); el modelo opera sobre MIDI, no sobre texto |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch); embeddings en `.npy` |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Dimension del modelo | 768 |
| Profundidad | 16 capas |
| Cabezas de atencion | 12 |
| Representacion de eventos MIDI | tiempo de inicio, nota o acorde, altura, duracion |
| Corpus de entrenamiento | mas de 3 millones de MIDIs filtrados y procesados |
| Checkpoint publicado | `midisimx_trained_model_14391_steps_0.255_loss_0.9036_acc.pth` |
| Epocas de entrenamiento | 2 epocas completas sobre Discover Piano |
| Metrica declarada | accuracy |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

midisimx es un codificador transformer basado en la libreria x-transformers (version 2.3.1), con 16 capas, dimension oculta de 768 y 12 cabezas de atencion. A diferencia de midisim, que combinaba dos modelos mas pequenos (512 de dimension, 16 + 8 capas y 8 cabezas), midisimx unifica todo en un unico modelo mayor. La entrada no es texto sino una secuencia de tokens de eventos MIDI codificados como tiempo de inicio, nota o acorde, altura y duracion; el modelo produce representaciones por token que se agregan en un unico vector de embedding.

El entrenamiento se realizo sobre el dataset Discover Piano durante 2 epocas completas, con un corpus total de mas de 3 millones de MIDIs filtrados y procesados. El checkpoint publicado corresponde al paso 14.391, con una perdida de 0,255 y una precision de 0,9036 segun la nomenclatura del archivo. La model card no detalla la composicion exacta del dataset, el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de representacion y no generativo, estas tecnicas no resultan aplicables en el sentido habitual. La agregacion de embeddings se realiza mediante pooling de media ponderada, con pesos configurables por campo (por ejemplo, la configuracion 1-2-1-2 da el doble de peso a alturas y acordes frente a tiempos de inicio y duraciones).

## Capacidades

- Generacion de embeddings de similitud MIDI a MIDI, con vectores de 768 dimensiones por pieza.
- Busqueda por similitud a escala sobre corpus de millones de MIDIs mediante comparacion de embeddings.
- Pooling de media ponderada configurable para enfatizar alturas y acordes (pesos 2) frente a tiempos y duraciones (pesos 1).
- Calculo en GPU y CPU, con soporte documentado de bf16 en CUDA.
- Identificacion de artista y cancion a partir de embeddings del subconjunto clean_midi de LAKH.
- Descubrimiento musical: filtrado y agrupacion de grandes colecciones MIDI por similitud.
- Codigo y paquete listos para uso: `pip install midisimx`, con funciones para descargar modelo, cargar embeddings, convertir MIDI a tokens y calcular embeddings.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni generacion de texto.

## Casos de uso

- Descubrimiento musical a gran escala: indexar un corpus de millones de MIDIs con los embeddings precalculados de Discover MIDI Dataset y recuperar las piezas mas parecidas a una consulta mediante similitud coseno, aprovechando que los vectores ya estan calculados y solo hay que comparar.
- Identificacion de artista y cancion: usar los embeddings del subconjunto clean_midi de LAKH (17.203 pistas) para emparejar una consulta con la grabacion o el artista de origen, una tarea para la que la model card indica que ese conjunto esta especialmente disenado.
- Deduplicacion y limpieza de bibliotecas MIDI: calcular embeddings de una coleccion propia y agrupar por umbral de similitud para detectar versiones, covers o duplicados antes de publicar un dataset.
- Recomendacion musical simbolica: construir un motor de "temas similares" en una aplicacion de partituras o MIDI integrando el paquete `midisimx` y el modelo preentrenado en un servicio de backend con GPU.
- Investigacion en musicologia computacional: cuantificar similitud estilistica entre composiciones o generos usando la representacion enriquecida (inicio, nota o acorde, altura, duracion) y el pooling ponderado para aislar el efecto de la armonia frente al ritmo.
- Filtrado de datasets para entrenamiento de modelos musicales: usar el pipeline de descubrimiento de midisimx (cuyas muestras superan los 182.000 MIDIs filtrados) como paso previo para seleccionar material diverso o eliminar redundancia antes de entrenar modelos generativos de musica.
- Busqueda por similitud en produccion musical: comparar bocetos o loops MIDI contra un catalogo para sugerir referencias o detectar posibles coincidencias antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es la del checkpoint (`0.9036_acc` y `0.255_loss` en el paso 14.391), sin detalle del conjunto de evaluacion ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 1,5 GB y el checkpoint se carga en bf16, por lo que la inferencia cabe holgadamente en GPU de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no especificadas por el autor; el ejemplo de uso emplea `torch.device('cuda')` y bf16, lo que requiere GPU con soporte de bfloat16 (Ampere o posterior, como RTX 30/40, A100 o H100).
- GPU de consumo: previsiblemente cabe en cualquier GPU consumer moderna con varios GB de VRAM, dado el tamano del checkpoint; no hay cifra oficial.
- Despliegue: paquete PyPI `midisimx` para uso general y `x-transformers==2.3.1` para tareas personalizadas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor destaca calculo "ultrarrapido" en GPU y CPU, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Dimension | Profundidad | Cabezas | Corpus de entrenamiento | Representacion de eventos | Licencia |
|---|---|---|---|---|---|---|
| midisimx | 768 | 16 capas | 12 | mas de 3M MIDIs filtrados | inicio, nota o acorde, altura, duracion | Apache 2.0 |
| midisim (predecesor) | 512 | 16 + 8 capas (dos modelos) | 8 | mas de 1M MIDIs en bruto | inicio, duracion, altura | no disponible en la informacion |

No se dispone de informacion sobre otros modelos comparables de embeddings MIDI en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en MIDI: no procesa texto, audio ni imagenes, y no genera contenido.
- Solo se declara soporte de idioma ingles en los metadatos; la interfaz y documentacion estan en ingles.
- No se documentan sesgos especificos, pero al entrenar sobre Discover Piano el modelo puede reflejar la distribucion de ese corpus (predominantemente piano) y comportarse peor en otros instrumentos o generos.
- Riesgo de falsos positivos en similitud: dos piezas con estructura de eventos parecida pueden quedar proximas aunque musicalmente no lo esten; conviene calibrar umbrales con datos propios.
- El corpus de entrenamiento y los embeddings precalculados derivan de datasets con licencias propias (Discover MIDI Dataset y LAKH, este ultimo con restricciones no comerciales en algunos usos); verificar la licencia de los datos de origen antes de uso comercial, aunque el modelo se publique como Apache 2.0.
- El checkpoint se distribuye en `.pth` de PyTorch, no en safetensors, lo que implica cargar pesos con `torch.load` y las precauciones de seguridad habituales.
- No hay datos publicados de contexto maximo, por lo que piezas MIDI muy largas pueden requerir troceado o truncado.
- El proyecto tiene 0 descargas y 2 likes en Hugging Face en el momento de la consulta: ecosistema pequeno, poca validacion externa y riesgo de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projectlosangeles/midisimx
- Modelo preentrenado (checkpoint): https://huggingface.co/projectlosangeles/midisimxx
- Modelo base midisim: https://huggingface.co/projectlosangeles/midisim
- Embeddings precalculados: https://huggingface.co/datasets/projectlosangeles/midisimx-embeddings
- Muestras de busqueda por similitud: https://huggingface.co/datasets/projectlosangeles/midisimx-samples
- Dataset Discover Piano: https://huggingface.co/datasets/asigalov61/Discover-Piano
- Dataset Discover MIDI Dataset: https://huggingface.co/datasets/projectlosangeles/Discover-MIDI-Dataset
- LAKH MIDI Dataset: https://colinraffel.com/projects/lmd/
- DOI: https://doi.org/10.57967/hf/10589
- Paquete PyPI: `pip install -U midisimx` (sin URL directa en la informacion disponible)
- Libreria x-transformers: `pip install x-transformers==2.3.1` (sin URL directa en la informacion disponible)
