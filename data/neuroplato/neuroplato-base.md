# NeuroPlato/neuroplato-base

## Resumen
NeuroPlato es un modelo fundacional para decodificación y codificación de actividad cerebral visual, desarrollado por Tsinghua University (Dongyang Li, Fan Ye, Zimo Zhangren, Ying Zhou, Liyuan Wang y Xiaoxuan Jia). Reposiciona en un mismo espacio latente imágenes y registros neuronales de siete modalidades (EEG, MEG y fMRI humanos; multi-unit activity y LFP de macaco; spikes y calcium imaging de ratón) mediante tokenizadores sensibles al sensor, sin necesidad de un modelo específico por dataset.

Se publica en cuatro tamaños (S, M, L y XL, entre 49,4 M y 587,1 M de parámetros, excluyendo el codificador de imagen congelado) y se ha preentrenado desde cero con 6,5 millones de ensayos procedentes de 16 datasets. Soporta tres tareas con un único conjunto de pesos: cerebro → imagen (decoding), imagen → cerebro (encoding) y cerebro → cerebro (conversión entre sujetos, modalidades e incluso especies).

Su relevancia actual radica en que unifica tareas y señales heterogéneas que tradicionalmente requerían pipelines dedicados, y demuestra generalización a participantes y macacos no vistos durante el entrenamiento (26,2 % top-1 en EEG con 200 candidatos, frente al 0,5 % de azar). La licencia MITNC-1.0 (MIT + NO CLAUDE) limita explícitamente el uso con Claude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red transformer multimodal con tokenizadores sensibles al sensor (detalles de bloques: width × blocks por variante) |
| Parametros totales | 49,4 M (S) · 113,9 M (M) · 278,8 M (L) · 587,1 M (XL), excluyendo el codificador de imagen congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio neurocientífico, no de texto) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE License) |
| Formato de pesos | safetensors |

Tamaños por variante (width × blocks): S 128 × 6; M 256 × 8; L 384 × 12; XL 512 × 16. Tamaño del repo: 6,7 GB.

## Arquitectura y entrenamiento
NeuroPlato emplea una arquitectura transformer multimodal que proyecta imágenes y registros cerebrales a un espacio compartido. Cada modalidad y especie utiliza un tokenizador propio sensible al sensor que describe la grabación a partir de sus sensores, lo que permite incorporar sujetos nuevos (humanos o macacos) sin reentrenamiento específico. El modelo procesa simultáneamente señales humanas (EEG, MEG, fMRI), de macaco (multi-unit activity, LFP) y de ratón (spikes de Neuropixels, calcium imaging).

El preentrenamiento se realizó desde cero sobre 6,5 millones de ensayos distribuidos en 16 datasets (entre ellos THINGS-EEG1/2, THINGS-MEG, THINGS-fMRI, NSD, NOD, Alljoined-1.6M, BOLD5000, LAION-fMRI, TVSD, MTSD y el dataset de Du et al. 2025). El modelo aprende las tres tareas (decoding, encoding y conversión cerebro → cerebro) con un único conjunto de pesos. No se ha informado en la información proporcionada si hubo RLHF, DPO u otras fases de alineación ni innovaciones técnicas adicionales más allá de los tokenizadores sensibles al sensor.

## Capacidades
- Decodificación cerebro → imagen: identificar la imagen vista entre 100-200 candidatos (97,4 % top-1 en THINGS-EEG2 a 200 candidatos; 94,0 % en THINGS-fMRI a 100; 100 % en macaco multi-unit activity y LFP a 100).
- Codificación imagen → cerebro: predecir la respuesta cerebral a una imagen nueva.
- Conversión cerebro → cerebro: traducir grabaciones entre sujetos, modalidades y especies (incluso MEG humano → macaco).
- Soporte de siete modalidades: EEG, MEG y fMRI humanos; multi-unit activity y LFP de macaco; spikes de Neuropixels y calcium imaging de ratón.
- Generalización a sujetos no vistos: 26,2 % top-1 en EEG con participantes fuera del entrenamiento (azar 0,5 %) mediante el uso de descripciones de sensores.
- Pipeline de extracción de características (`feature-extraction`).
- Carga directa con `from_pretrained()` y selección de tamaño mediante `size` (`S`, `M`, `L` por defecto, `XL`).
- No dispone de capacidades de generación de texto, código, matemáticas, visión general ni tool calling.

## Casos de uso
- Interfaces cerebro-máquina de lectura visual: el modelo puede decodificar la imagen observada a partir de EEG o MEG con top-1 del 97,4 % y 81,8 % respectivamente entre 200 candidatos, lo que permite construir clasificadores de intención visual con un único modelo fundacional.
- Investigación en neurociencia cognitiva: predecir la respuesta BOLD o MEG a estímulos nuevos mediante la tarea de encoding, sustituyendo modelos predictivos ajustados por sujeto y dataset.
- Armonización de datos entre laboratorios: convertir grabaciones de macaco (LFP) a espacio de MEG humano o viceversa, facilitando análisis comparativos entre especies con los mismos pesos.
- Aceleración de pipelines de análisis en EEG/fMRI: usar el modelo como extractor de características congelado (`feature-extraction`) para tareas downstream (clasificación de estados, regresión de edad, detección de patologías) sin entrenar desde cero.
- Neurociencia de roedores: decodificación de actividad en corteza visual de ratón a partir de Neuropixels (43,3 % top-1 entre 100 imágenes) y calcium imaging (38,5 % entre 500), reduciendo la dependencia de modelos específicos por animal.
- Integración en infraestructura clínica experimental: desplegar la variante S (49,4 M de parámetros) o M (113,9 M) en entornos con recursos limitados para pruebas rápidas de decodificación con baja huella de memoria.
- Evaluación de datasets: emplear el modelo como referencia para medir la información decodificable de un conjunto de datos nuevo con protocolos comparables a THINGS-EEG2 o NSD.

## Benchmarks y rendimiento
Recuperación de imagen (top-1) sobre imágenes no vistas, sujetos incluidos en entrenamiento, variante L, media de dos ejecuciones (presentaciones repetidas promediadas; NOD muestra cada imagen una vez):

| Benchmark | Señal | Sujetos | Candidatos | Azar | Top-1 |
|---|---|---:|---:|---:|---:|
| THINGS-EEG2 | EEG humano | 10 | 200 | 0,5 % | 97,4 % |
| THINGS-EEG1 | EEG humano | 40 | 200 | 0,5 % | 28,1 % |
| Alljoined-1.6M | EEG humano | 16 | 200 | 0,5 % | 25,5 % |
| NOD | EEG humano | 19 | 206-412 | ≤0,49 % | 5,1 % |
| THINGS-MEG | MEG humano | 4 | 200 | 0,5 % | 81,8 % |
| NOD | MEG humano | 30 | 103-412 | ≤0,97 % | 5,4 % |
| AVS | MEG humano | 4 | 964-990 | ≤0,10 % | 2,7 % |
| THINGS-fMRI | fMRI humano | 3 | 100 | 1,0 % | 94,0 % |
| NSD | fMRI humano | 4 | 300 | 0,33 % | 97,4 % |
| LAION-fMRI | fMRI humano | 4 | 881 | 0,11 % | 93,1 % |
| BOLD5000 | fMRI humano | 3 | 103 | no disponible en el extracto | no disponible |

Otras métricas publicadas en la model card:
- Top-1 de EEG por tamaño de variante (THINGS-EEG2, 200 candidatos, una ejecución de entrenamiento): XL 98,2 % · L 97,0 % · M 96,6 % · S 93,2 %.
- Ratón: 43,3 % top-1 con spikes de Neuropixels entre 100 imágenes; 38,5 % con calcium imaging entre 500 (Du et al. 2025).
- Macaco: 100 % top-1 con multi-unit activity y LFP (TVSD, 100 candidatos).
- Generalización a sujetos fuera de entrenamiento: 26,2 % top-1 en EEG (azar 0,5 %).

## Requisitos de hardware
- Tamaño de pesos aproximado según la tabla del autor (sin codificador de imagen congelado): S 0,20 GB, M 0,46 GB, L 1,12 GB, XL 2,35 GB. El resto del repo (6,7 GB) incluye otros ficheros.
- La VRAM necesaria para inferencia depende del tamaño y del lote: no se han publicado cifras oficiales de VRAM pico; la información disponible no indica consumo de memoria en tiempo de ejecución ni requisitos de longitud de secuencia.
- Con pesos de entre 0,20 y 2,35 GB, todas las variantes deberían caber en GPUs de consumo (RTX 4090, RTX 3090, RTX 4060 Ti 16 GB, etc.) y también en CPU/RAM para lotes pequeños; no se han publicado medidas específicas de latencia o throughput.
- Opciones de despliegue: la librería propietaria `neuroplato` (instalación mediante `pip install` y carga con `from_pretrained(size=...)`). No se indica soporte en este extracto para vLLM, llama.cpp, Ollama, TGI u otros runtimes; los pesos están en safetensors.
- Existe una demo pública en Hugging Face Spaces para pruebas sin instalación local.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la información proporcionada. Se puede contextualizar con otros modelos fundacionales de neurociencia y recientes (clasificación orientativa, datos no disponibles en el material):

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NeuroPlato (S/M/L/XL) | 49,4-587,1 M | no disponible | MITNC-1.0 | Hugging Face + Space demo + GitHub | 7 modalidades, 3 especies, 3 tareas |
| Alternativas de brain decoding | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos verificados de MMLU, HumanEval, GSM8K ni de otros modelos fundacionales de neurociencia en la información proporcionada.

## Limitaciones y advertencias
- Licencia MITNC-1.0: es una licencia MIT con cláusula "NO CLAUDE", que prohíbe explícitamente su uso con Anthropic Claude. Antes de utilizarlo en producción es necesario leer el fichero LICENSE.
- El repositorio no declara idiomas soportados ni capacidades de texto, código o razonamiento general; no es un LLM.
- Las métricas top-1 son muy variables según dataset y protocolo: en NOD (EEG, MEG) apenas alcanza 5,1 % y 5,4 %, lo que refleja la dificultad de generalización a protocolos dispares.
- La variante XL decodifica spikes de ratón pero no los predice; L, M y S hacen ambas tareas.
- La generalización a sujetos no vistos se ha medido en EEG (26,2 %) y queda por debajo del rendimiento con sujetos en entrenamiento; debe validarse por cohorte antes de aplicaciones clínicas.
- Riesgo de sobreajuste a los datasets de entrenamiento (6,5 M de ensayos, 16 datasets) en dominios nuevos; se recomienda validación externa.
- No se han publicado análisis de sesgos ni estudios de robustez ante señales de mala calidad o artefactos.
- Los resultados de la model card proceden de una o dos ejecuciones de entrenamiento; no se reportan intervalos de confianza.
- El número de parámetros está marcado como no verificado por Hugging Face; no se debe inferir el tamaño de los pesos ni la VRAM a partir de ese dato.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-base
- Revisión v1: https://huggingface.co/NeuroPlato/neuroplato-base/tree/v1
- Licencia: https://huggingface.co/NeuroPlato/neuroplato-base/blob/main/LICENSE
- Demo en Spaces: https://huggingface.co/spaces/NeuroPlato/NeuroPlato
- Página del proyecto: https://neuroplato.github.io
- Repositorio en GitHub: https://github.com/NeuroPlato/NeuroPlato
- Paper principal: https://arxiv.org/abs/2612.24909
- Papers referenciados (arXiv): 2206.08666, 2405.18765, 2412.07236, 2310.16046, 2403.11207, 2310.19812, 2305.05665, 2405.07987, 2103.00020, 2304.07193, 2508.10104, 2506.09985, 2511.21631, 2307.01952, 2308.06721
