# oteam/bioemu

## Resumen

BioEmu es un modelo generativo de difusión diseñado para muestrear conjuntos conformacionales de equilibrio de proteínas, es decir, distribuciones de estructuras tridimensionales que una cadena proteica puede adoptar en condiciones fisiológicas. El modelo original fue desarrollado por un equipo de Microsoft Research junto con colaboradores académicos (Lewis, Hempel, Jiménez-Luna, Gastegger, Noé y otros) y publicado en Science en 2025. Esta ficha corresponde a `oteam/bioemu`, una implementación no oficial publicada por el equipo OFoldX dentro de su librería `ofoldx`; el repositorio oficial es `microsoft/bioemu`.

Técnicamente, BioEmu es una red de score de atención de puntos invariante al estilo DiG, condicionada por embeddings simples y de pares compatibles con Evoformer. Predice campos de score para traslaciones de marcos cartesianos y rotaciones SO(3), y mediante difusión inversa con denoisers DPM-Solver o Heun estocástico genera muestras de la distribución de equilibrio aprendida. El checkpoint por defecto (v1.1) tiene 31,28 millones de parámetros y genera coordenadas de los átomos de backbone `N`, `CA`, `C`, `CB` y `O`.

La relevancia del modelo radica en que sustituye, al menos parcialmente, simulaciones de dinámica molecular de milisegundos por inferencia generativa: la variante v1.2 se entrenó con 145,4 ms de trayectorias de MD y 1,3 millones de medidas de energía libre de plegamiento, lo que permite explorar plasticidad conformacional a un coste computacional muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de score de difusión con atención de puntos invariante (estilo DiG), condicionada por embeddings simples y de pares compatibles con Evoformer |
| Parametros totales | 31.284.486 (31,28 M) en v1.0 y v1.1; 53,108 M en v1.2 (con embeddings extra de tipo de residuo y de par de residuos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible. La arquitectura procesa secuencias de proteína completas; no se especifica una longitud máxima en la información disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Otras especificaciones de arquitectura por variante:

| Variante | Capas de atención | Cabezas | Ancho de modelo | Ancho de pares | Ancho feed-forward | Buckets posicionales relativos | Embeddings extra | Parámetros (M) | FLOPs (G) | MACs (G) |
|---|---|---|---|---|---|---|---|---|---|---|
| bioemu-v1.0 | 8 | 32 | 512 | 256 | 1024 | 64 | No | 31,284 | 1,553 | 0,775 |
| bioemu-v1.1 | 8 | 32 | 512 | 256 | 1024 | 64 | No | 31,284 | 1,553 | 0,775 |
| bioemu-v1.2 | 8 | 32 | 512 | 256 | 1024 | 64 | Sí | 53,108 | 1,553 | 0,775 |

Los valores de FLOPs y MACs son estimaciones de un único forward pass para la arquitectura por defecto sobre la entrada sintética pequeña del ejemplo de la API, medidas con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

## Arquitectura y entrenamiento

BioEmu es un modelo de difusión sobre marcos de residuos de backbone proteico. Una red de score de atención de puntos invariante al estilo DiG, condicionada por embeddings simples y de pares compatibles con Evoformer, predice campos de score para las traslaciones cartesianas de los marcos y para las rotaciones en SO(3). La difusión inversa, con un denoiser DPM-Solver (50 pasos por defecto) o Heun estocástico (100 pasos), muestrea un conjunto de conformaciones de backbone de la distribución de equilibrio aprendida, incluyendo los átomos `N`, `CA`, `C`, `CB` y `O`. El postprocesado filtra por defecto las muestras no físicas (campo `physical_valid`), aunque puede desactivarse con `filter_samples=False`.

Los datos de entrenamiento de las distintas variantes son:

- AFDB (AlphaFold Database), snapshot curado de julio de 2024, con estructuras predichas heterogéneas agrupadas por secuencia y estructura.
- Simulaciones de dinámica molecular todos-átomo (MD).
- Medidas de energía libre de plegamiento: 19.000 en v1.0, 502.000 en v1.1 y 1,3 millones en v1.2.
- Volumen de MD: v1.0 y v1.1 con 216 ms de MD; v1.2 con 145,4 ms de MD.

Las innovaciones destacables son el muestreo generativo de ensambles de equilibrio (en lugar de una única estructura) y, en v1.2, la incorporación de embeddings aprendidos de tipo de residuo y de par de residuos, que añaden 21,8 M de parámetros sobre el checkpoint base. No se documenta en la información disponible el uso de RLHF, DPO u otras técnicas de alineación, lo cual es esperable en un modelo biológico.

## Capacidades

- Generación de conjuntos conformacionales de equilibrio de proteínas mediante muestreo de difusión inversa sobre marcos de backbone.
- Predicción de coordenadas atómicas de `N`, `CA`, `C`, `CB` y `O` para una secuencia dada.
- Condicionamiento flexible: acepta embeddings simples y de pares explícitos o los recupera de una caché precomputada en disco (`embedding.cache_dir` con ficheros `<sha256(sequence)>_single.npy` y `<sha256(sequence)>_pair.npy`).
- Control de la herramienta de muestreo: denoisers DPM (por defecto, 50 pasos) y Heun (100 pasos), además de `num_samples` y `seed` para reproducibilidad.
- Filtrado de muestras no físicas en el postprocesado, con salida estructurada (`BioEmuFoldResult`).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, tool calling, agentes ni visión. El pipeline declarado en el Hub es `other`, orientado a biología y proteínas.

## Casos de uso

- **Caracterización de plasticidad conformacional:** muestrear 10, 100 o 1.000 conformaciones de una proteína con `num_samples` y analizar la variabilidad del backbone, útil para identificar regiones flexibles o la existencia de subestados funcionales sin ejecutar MD de microsegundos.
- **Predicción de efectos de mutaciones en la estabilidad:** combinando el muestreo de ensambles con las medidas de energía libre de plegamiento usadas en entrenamiento, se puede evaluar cómo cambia la distribución de conformaciones entre la secuencia mutante y la silvestre.
- **Filtrado de candidatos en diseño de proteínas in silico:** generar ensambles para secuencias diseñadas y descartar candidatos con conformaciones no físicas antes de sintetizarlos, apoyándose en el filtro `physical_valid` del postprocesado.
- **Integración en pipelines de análisis estructural:** mediante la API de `ofoldx.pipeline("fold", model="oteam/bioemu")`, se puede encadenar el muestreo con análisis de RMSD, contactos o distancias para flujos automatizados de biología computacional.
- **Estudio de transiciones de plegamiento y desplegamiento parcial:** al muestrear la distribución de equilibrio, es posible obtener conformaciones parcialmente desplegadas como muestras de baja probabilidad, siempre dentro de la cobertura del entrenamiento.
- **Reproducibilidad de experimentos:** el soporte de `seed` y de caché de embeddings por hash de secuencia permite reproducir ensambles concretos y reutilizar cálculos de embeddings entre ejecuciones.
- **Selección del checkpoint adecuado:** las variantes v1.0, v1.1 y v1.2 permiten escoger entre menor coste (31,28 M) y mayor cobertura de datos (1,3 M medidas de energía libre en v1.2, 53,1 M de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el artículo de Science (*Scalable emulation of protein equilibrium ensembles with generative deep learning*), pero la información proporcionada no incluye tablas ni cifras de evaluación. Tampoco se publican estimaciones de latencia o throughput del muestreo.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma explícita. Con 31,28 M de parámetros en v1.1 y pesos en safetensors, el tamaño de los pesos es del orden de 125 MB en FP32 (el repositorio completo ocupa 0,1 GB), y en v1.2, con 53,108 M, del orden de 212 MB en FP32. No se documenta la cuantización, por lo que no se pueden dar cifras de INT8/INT4.
- **GPU recomendadas:** no disponible. Por el tamaño del modelo y los 1,553 GFLOPs por forward estimados, la inferencia es viable en GPU de consumo, aunque la model card no especifica GPU soportadas.
- **Compatibilidad con GPU de consumo:** probablemente sí, dado el tamaño reducido del checkpoint, pero no está documentado en la información disponible.
- **Opciones de despliegue:** la librería oficial de uso es `ofoldx` (`pip install ofoldx`), que expone `ofoldx.pipeline("fold", model="oteam/bioemu")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un modelo de lenguaje.
- **Latencia y throughput:** no disponibles. El coste de muestreo depende del número de muestras (`num_samples`) y del denoiser (50 pasos en DPM por defecto, 100 en Heun).

## Comparativa con modelos similares

La información disponible no documenta rendimiento comparativo con otros modelos de generación de ensambles conformacionales (por ejemplo, aproximaciones basadas en MD o modelos de predicción de estructura única como AlphaFold). Las alternativas que sí se identifican dentro de la información son las propias variantes de BioEmu:

| Variante | Parámetros (M) | Datos de MD | Medidas de energía libre | Embeddings extra | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oteam/bioemu (v1.1, por defecto) | 31,284 | 216 ms | 502.000 | No | AGPL-3.0 | Hugging Face |
| oteam/bioemu-v1.0 | 31,284 | 216 ms | 19.000 | No | AGPL-3.0 | Hugging Face |
| oteam/bioemu-v1.2 | 53,108 | 145,4 ms | 1.300.000 | Sí | AGPL-3.0 | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- **Implementación no oficial:** `oteam/bioemu` es una implementación no oficial de BioEmu publicada por el equipo OFoldX; el propio equipo que desarrolló BioEmu no escribió esta model card ni la implementación, por lo que pueden existir diferencias respecto al modelo de referencia en `microsoft/bioemu`.
- **Licencia AGPL-3.0:** es una licencia copyleft fuerte. El uso comercial es posible, pero obliga a distribuir el código fuente de las obras derivadas bajo la misma licencia y puede imponer requisitos sobre el software que integre el modelo o lo ofrezca como servicio en red. Conviene revisar el impacto legal antes de incorporarlo a productos cerrados.
- **Metadatos incompletos:** el repositorio tiene 0 descargas y 0 likes, la fecha de creación coincide con la de actualización y no se documentan idiomas aplicables ni cuantizaciones; el nivel de mantenimiento y validación comunitaria es desconocido.
- **Riesgo de muestras no físicas:** el propio pipeline aplica un filtro (`physical_valid`) porque la difusión puede generar conformaciones no realistas; ese filtro puede descartar muestras y sesgar el ensamble si no se controla.
- **Cobertura del entrenamiento:** los ensambles dependen de la distribución de AFDB (snapshot de julio de 2024) y de las simulaciones de MD disponibles; proteínas fuera de esa distribución o con dinámicas no representadas pueden producir ensambles poco fiables.
- **Granularidad limitada:** el modelo devuelve átomos de backbone (`N`, `CA`, `C`, `CB`, `O`), no cadenas laterales completas.
- **Dependencia de embeddings:** los resultados dependen de los embeddings simples y de pares compatibles con Evoformer; si se proporcionan embeddings incorrectos o zerificados (como en el ejemplo de la API), el ensamble no estará condicionado de forma realista.
- **Sin mediciones de rendimiento publicadas** en la información disponible, por lo que no es posible cuantificar su precisión frente a MD de referencia sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/bioemu
- Variante v1.0: https://huggingface.co/oteam/bioemu-v1.0
- Variante v1.1: https://huggingface.co/oteam/bioemu-v1.1
- Variante v1.2: https://huggingface.co/oteam/bioemu-v1.2
- Repositorio oficial de Microsoft: https://github.com/microsoft/bioemu
- Código de la implementación OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/bioemu
- Librería OFoldX: https://ofoldx.valtech.ai/
- Artículo de Science: https://www.science.org/doi/10.1126/science.adv9817
