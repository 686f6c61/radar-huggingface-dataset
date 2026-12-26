# NeuroPlato/neuroplato-base

## Resumen

NeuroPlato es un modelo fundacional multimodal desarrollado por el grupo de investigación de Dongyang Li, Fan Ye, Liyuan Wang y Xiaoxuan Jia en la Universidad de Tsinghua. Su propósito es unificar en un único espacio latente imágenes y registros de actividad cerebral procedentes de siete modalidades distintas (EEG, MEG y fMRI humanos; actividad multiunitaria y LFP de macaco; spikes de Neuropixels y calcium imaging de ratón) y de tres especies diferentes.

El modelo resuelve un problema clásico de las neurociencias computacionales: hasta ahora cada modalidad y cada dataset requerían su propio modelo especializado. NeuroPlato emplea tokenizadores conscientes del sensor para procesar cualquier señal cerebral y comparte un único conjunto de pesos entre las tres tareas de decodificación (cerebro a imagen), codificación (imagen a cerebro) y conversión (cerebro a cerebro, incluso entre especies).

Es relevante en este momento porque se distribuye en tres tamaños (S, M y L) con hasta 278,8 millones de parámetros, se ha preentrenado desde cero sobre 6,5 millones de ensayos procedentes de 16 datasets, y su tamaño de repositorio (3,4 GB) lo hace desplegable en hardware de consumo. La versión actual (v2) dobla la cobertura de especies y señales respecto a la v1 inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con tokenizadores conscientes del sensor (no se detalla configuración de capas ni dimensiones ocultas) |
| Parametros totales | 278.776.836 (tamaño L, excluyendo el codificador de imagen congelado); M: 113,9 M; S: 49,4 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de extracción de características sobre señales neuronales e imágenes) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NeuroPlato es un transformer multimodal que proyecta imágenes y registros neuronales a un espacio compartido. La pieza técnica diferencial son sus tokenizadores conscientes del sensor (*sensor-aware tokenizers*), que permiten procesar registros con topologías y muestreos heterogéneos (canales EEG, voxels fMRI, electrodos Neuropixels, etc.) sin modelos específicos por dataset. El codificador de imagen se mantiene congelado durante el entrenamiento y no se cuenta en el número de parámetros publicados.

El preentrenamiento se realizó desde cero sobre 6,5 millones de ensayos provenientes de 16 datasets, cubriendo las siete modalidades y las tres especies mencionadas. El modelo aprende simultáneamente tres tareas con el mismo conjunto de pesos: brain-to-image (decodificación), image-to-brain (codificación) y brain-to-brain (conversión entre sujetos, modalidades e incluso especies, como MEG humano a macaco). No se especifica en la información disponible la composición exacta del dataset, la estrategia de RLHF/DPO ni detalles de la función de pérdida.

## Capacidades

- **Decodificación cerebro a imagen**: identifica qué imagen ha visto un sujeto a partir de su registro neuronal, con recuperación top-1 del 97,4 % en THINGS-EEG2 (200 candidatas, azar 0,5 %) y 94,0 % en THINGS-fMRI (100 candidatas).
- **Codificación imagen a cerebro**: predice la respuesta neuronal a una imagen nueva.
- **Conversión cerebro a cerebro**: transfiere un registro de un cerebro, modalidad o especie a otro; el modelo reporta conversión incluso de MEG humano a macaco.
- **Cobertura multimodal y multi-especie**: EEG, MEG y fMRI humanos; actividad multiunitaria y LFP de macaco; spikes de Neuropixels y calcium imaging de ratón.
- **Generalización a sujetos no vistos**: 26,2 % top-1 en participantes de EEG excluidos del entrenamiento (modelos de validación cruzada, no incluidos en este repositorio).
- **Extracción de características** (pipeline_tag `feature-extraction`) sobre imágenes y señales neuronales.
- No se reportan capacidades de generación de texto, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- **Interfaces cerebro-computadora (BCI) basadas en EEG**: el modelo permite identificar la imagen percibida por un usuario a partir de una única prueba de EEG (35,8 % top-1 con una sola trial, 97,4 % promediando repeticiones), lo que es aplicable a sistemas de comunicación asistida para personas con movilidad reducida.
- **Estudios de neurociencia visual con fMRI**: para investigadores que adquieren datos del NSD o THINGS-fMRI, el modelo ofrece un decodificador listo para usar (97,4 % top-1 sobre 300 candidatas en NSD) sin entrenar modelos ad hoc por sujeto.
- **Predicción de respuestas neuronales para diseño de estímulos**: el modo de codificación (imagen a cerebro) permite estimar respuestas corticales a estímulos candidatos antes de experimentar con sujetos vivos, útil en diseño de experimentos y evaluación de modelos de visión.
- **Investigación cross-species**: la conversión cerebro a cerebro (por ejemplo, de MEG humano a macaco) facilita comparar hallazgos entre especies sin requerir registros simultáneos ni diseños experimentales equivalentes.
- **Modelos de visión de ratón con Neuropixels y calcium imaging**: los laboratorios que registran corteza visual de ratón obtienen un decodificador preentrenado con 43,3 % top-1 sobre 100 imágenes (spikes) o 38,5 % sobre 500 (calcium imaging de Du et al. 2025), evitando reentrenar por laboratorio.
- **Benchmark y evaluación de modelos fundacionales neuronales**: al compartir pesos entre siete modalidades, el modelo sirve como referencia unificada para comparar tratamientos de señal, arquitecturas de codificación o datasets en condiciones homogéneas.
- **Demostración interactiva e integración en pipelines**: el modelo se carga con `from_pretrained()` tras `pip install`, incluye nueve grabaciones de ejemplo y ofrece una demo en Hugging Face Spaces; es adecuado para prototipos rápidos y validación de pipelines de extracción de características.

## Benchmarks y rendimiento

Image retrieval on held-out images, for individuals included in training (size L, mean of two training runs, repeated presentations averaged):

| Benchmark | Signal | Individuals | Candidates | Chance | Top-1 |
|---|---|---|---|---|---|
| THINGS-EEG2 | Human EEG | 10 | 200 | 0.5% | 97.4% |
| THINGS-MEG | Human MEG | 4 | 200 | 0.5% | 81.8% |
| THINGS-fMRI | Human fMRI | 3 | 100 | 1.0% | 94.0% |
| NSD | Human fMRI | 4 | 300 | 0.33% | 97.4% |
| TVSD | Macaque multi-unit activity | 2 | 100 | 1.0% | 100% |
| TVSD | Macaque LFP | 2 | 100 | 1.0% | 100% |
| MTSD | Mouse Neuropixels spikes | 9 | 100 | 1.0% | 43.3% |
| Sensorium 2022 | Mouse calcium imaging | 4 | 100 | 1.0% | 86.9% |
| Du et al. 2025 | Mouse calcium imaging | 5 | 500 | 0.2% | 38.5% |

Resultados de los pesos liberados por tamaño (una ejecución de entrenamiento, semilla 0):

| Benchmark | Candidates | L | M | S |
|---|---|---|---|---|
| THINGS-EEG2 | 200 | 97,0% | 96,6% | 93,2% |
| THINGS-EEG2, single trials | 200 | 35,5% | 34,1% | 29,6% |
| THINGS-MEG | 200 | 81,9% | 78,1% | 72,0% |
| THINGS-fMRI | 100 | 93,3% | 93,7% | 89,7% |
| NSD | 300 | 97,4% | — | — |

No se han publicado resultados de benchmarks de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje; los datos anteriores son sus métricas nativas de recuperación de imágenes desde señales neuronales.

## Requisitos de hardware

- **Tamaño en disco**: repositorio de 3,4 GB; pesos L: 1,12 GB, M: 0,46 GB, S: 0,20 GB.
- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Con pesos de 0,20 a 1,12 GB, cabe holgadamente en GPU de consumo, aunque el pico de VRAM depende del tamaño de lote y de la longitud de las series neuronales, que no se documentan.
- **GPU recomendadas**: no se especifican; por tamaño de pesos, cualquier GPU de consumo reciente (p. ej. RTX 4090 o RTX 3090) debería ser suficiente incluso en tamaño L, salvo que las secuencias de registro sean muy largas.
- **Despliegue**: la librería nativa es `neuroplato` (`pip install` + `from_pretrained()`), con carga por tamaño (`size="M"`, `size="S"`) y por revisión (`revision="v1"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidades | Especies | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroPlato (este) | 49,4 M / 113,9 M / 278,8 M | EEG, MEG, fMRI, MUA, LFP, spikes, calcium imaging | Humano, macaco, ratón | MITNC-1.0 | Hugging Face, GitHub, Spaces |
| NeuroPlato v1 (revisión `v1`) | 91,7 M | Cinco señales humanas y de macaco | Humano, macaco | MITNC-1.0 | Rama `v1` del mismo repo |
| Otros modelos fundacionales neuronales (referencias citadas en la model card: arXiv 2305.05665, 2310.19812, 2506.09985, 2508.10104) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de parámetros y rendimiento de alternativas en la información proporcionada, más allá de las citas bibliográficas de la model card.

## Limitaciones y advertencias

- **Alcance experimental**: el modelo está orientado a neurociencia visual; no genera texto, no hace tool calling y no sirve para tareas de NLP.
- **Resultados dependientes del sujeto**: las cifras más altas (97,4 % en EEG, 94,0 % en fMRI, 100 % en macaco) se refieren a individuos incluidos en entrenamiento; para participantes de EEG no vistos el top-1 baja al 26,2 % (validación cruzada, modelos no incluidos en este repositorio).
- **Pruebas individuales**: en THINGS-EEG2 con una sola trial el top-1 baja al 35,8 %, por lo que aplicaciones en tiempo real deben asumir este orden de magnitud.
- **Rendimiento inferior en ratón**: las mejores cifras en ratón son 43,3 % (spikes) y 38,5 % (calcium imaging con 500 candidatas), lejos de los resultados en humano y macaco.
- **Número de individuos reducido**: los resultados se obtienen con 2 a 10 sujetos por benchmark, lo que limita la generalización a nuevas poblaciones.
- **Licencia**: MITNC-1.0 es una licencia MIT modificada con una cláusula "NO CLAUDE"; conviene revisar su compatibilidad con el uso comercial previsto antes de producción.
- **Datos no documentados**: no se especifican cuantizaciones oficiales, longitud de contexto, composición detallada del dataset de entrenamiento ni metodología de alineación (RLHF/DPO).
- **Riesgo de fuga de identidad**: los modelos de decodificación cerebral han mostrado capacidad de identificar imágenes, y en contextos con grabaciones reales de personas podrían plantear implicaciones de privacidad que conviene evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-base
- Paper (arXiv 2612.24909): https://arxiv.org/abs/2612.24909
- Project page: https://neuroplato.github.io
- Repositorio de código: https://github.com/NeuroPlato/NeuroPlato
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/NeuroPlato/NeuroPlato
- Licencia: https://huggingface.co/NeuroPlato/neuroplato-base/blob/main/LICENSE
- Revisión v1: https://huggingface.co/NeuroPlato/neuroplato-base/tree/v1
- Referencias citadas en la model card: arXiv 2206.08666, 2405.18765, 2412.07236, 2310.16046, 2403.11207, 2310.19812, 2305.05665, 2405.07987, 2103.00020, 2304.07193, 2508.10104, 2506.09985, 2511.21631, 2307.01952, 2308.06721
