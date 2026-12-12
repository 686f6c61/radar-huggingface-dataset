# oteam/esmfold2-experimental-fast-base600m-step1000k

## Resumen

ESMFold2 es una familia de modelos de predicción de estructura de proteínas desarrollada por el equipo de Biohub (Chan Zuckerberg Initiative), en la estirpe de trabajo que dio lugar a ESMFold y ESM-2. El modelo combina un codificador de lenguaje de proteínas congelado (ESMC-6B) con un tronco de plegamiento recurrente y una cabeza de difusión que genera coordenadas atómicas. Resuelve el problema de predecir la estructura tridimensional de una proteína a partir de su secuencia, incluyendo todos los átomos pesados, y en sus variantes experimentales permite además el diseño de secuencias de binders mediante inversión diferenciable.

La ficha que nos ocupa, `oteam/esmfold2-experimental-fast-base600m-step1000k`, es una implementación no oficial publicada por el equipo OFoldX (OTeam-AI4S) dentro de su librería `ofoldx`. Corresponde a la variante "Experimental Fast": 24 bloques de plegamiento, sin condicionamiento por MSA, pensada para optimización de secuencias de binders. El checkpoint declarado en el repositorio tiene 746.268.557 parámetros en safetensors, aunque la model card del autor indica que los recuentos de la tabla (unos 6.531 millones para esta variante) incluyen el codificador ESMC-6B congelado, que se descarga por separado.

Es relevante ahora porque la predicción de estructura all-atom y el diseño de binders con gradientes son dos frentes activos en biología computacional, y esta implementación permite ejecutar ambos flujos desde Python con una única dependencia (`ofoldx`). La licencia AGPL-3.0 y el carácter no oficial de la implementación son factores determinantes para cualquier evaluación de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento all-atom recurrente condicionado por ESMC, con cabeza de difusión para coordenadas; 24 bloques de plegamiento (variante Fast) |
| Parametros totales | 746.268.557 en el checkpoint safetensors del repo; la model card indica 6.531,003 M para la variante Experimental Fast incluyendo el ESMC-6B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el entrenamiento se realiza en tres etapas con contexto creciente, sin cifra publicada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteínas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

Otros parámetros de la variante, según la tabla de la model card: Single Size 384, Pair Size 256, Atom Size 128, Token Size 768, 4 pasadas de tronco (trunk passes) y 14 pasos de muestreo.

## Arquitectura y entrenamiento

ESMFold2 usa un codificador de lenguaje de proteínas congelado, ESMC-6B (checkpoint `multimolecule/esmc-6b`), que aporta representaciones de secuencia a un tronco de plegamiento recurrente. Sobre ese tronco, una cabeza de difusión genera las coordenadas atómicas, mientras que cabezas de distograma y de confianza puntúan la predicción. La variante Fast reduce el tronco a 24 bloques y prescinde del condicionamiento por MSA; la variante completa usa 48 bloques y acepta evidencia de MSA. Las variantes experimentales exponen inversión diferenciable para el diseño de secuencias de binders.

El entrenamiento se realizó sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El procedimiento combina objetivos de difusión, distograma y confianza para la predicción all-atom, y se organiza en tres etapas con tamaño de contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan únicamente las cabezas de difusión y confianza. ESMC se preentrenó por separado y su corpus de secuencias se documenta en su propia model card.

## Capacidades

- Predicción de estructura de proteínas all-atom (todos los átomos pesados) a partir de secuencia o de una estructura de entrada en formato CIF.
- Generación de múltiples muestras de estructura por ejecución, devueltas en orden de muestreo junto con sus valores de confianza.
- Puntuación de confianza de la predicción mediante cabeza dedicada.
- Distograma de distancias entre residuos como salida auxiliar.
- Diseño de secuencias de binders mediante optimización con gradientes, con ranking de candidatos basado en predicciones de plegamiento.
- Detección automática de diseños de anticuerpos y puntuación de CDR mediante ANARCI (requiere `hmmscan` de HMMER en el PATH).
- Condicionamiento por MSA en las variantes completas (no en esta variante Fast).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo biológico especializado.

## Casos de uso

- Predicción de estructura para cribado de dianas: dada una secuencia candidata, el pipeline `fold` devuelve estructuras muestreadas con confianza, lo que permite priorizar proteínas antes de pasar a cristalografía o criomicroscopía.
- Análisis de variantes y mutaciones: ejecutar el modelo sobre secuencias mutantes y comparar distogramas y confidencias para detectar cambios estructurales plausibles en regiones concretas.
- Diseño de binders de proteína: el pipeline `design` optimiza secuencias de binder con gradientes y las clasifica según la predicción de plegamiento; útil para generar candidatos iniciales en campañas de diseño de anticuerpos o péptidos de unión.
- Anotación de modelos de AlphaFold DB: usar el modelo como predictor independiente para contrastar estructuras depositadas y detectar discrepancias en regiones de baja confianza.
- Docencia e investigación metodológica: al ser una implementación abierta en Python, sirve para estudiar el comportamiento de un tronco recurrente con cabeza de difusión y experimentar con pasos de muestreo y semillas.
- Integración en pipelines de biología computacional: la API `ofoldx.pipeline` permite encadenar predicción y diseño dentro de flujos automatizados de evaluación, siempre que se respete la AGPL-3.0.
- Generación de conjuntos de entrenamiento sintéticos: las estructuras muestreadas con sus confidencias pueden alimentar modelos posteriores o servir como datos de aumento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El checkpoint del repo ocupa 3,0 GB, pero el codificador ESMC-6B congelado se descarga aparte y domina el consumo; con 6B parámetros en precisión de 16 bits se necesitan del orden de 12-13 GB solo para el codificador, más el tronco y las activaciones.
- GPU recomendadas: no hay recomendación publicada. Por el tamaño del codificador, una A100 40 GB o H100 son opciones seguras; una RTX 4090 de 24 GB podría ser suficiente en fp16 si el pipeline libera el codificador tras la codificación, extremo no confirmado.
- Cabe en GPU de consumo: incierto; probablemente ajustado en GPUs de 24 GB y no viable en 8-12 GB sin cuantización, que no está documentada.
- Opciones de despliegue: la vía soportada es la librería `ofoldx` (`pip install ofoldx`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast (esta ficha) | 746 M en safetensors; ~6.531 M con ESMC-6B | Sin MSA | Plegamiento all-atom con difusión + inversión para diseño | AGPL-3.0 | Hugging Face (implementación no oficial) |
| ESMFold2 Fast (`oteam/esmfold2-fast`) | ~6.534 M con ESMC-6B | Sin MSA | Plegamiento all-atom, 24 bloques | AGPL-3.0 | Hugging Face (no oficial) |
| ESMFold2 completo (`oteam/esmfold2`) | ~6.580 M con ESMC-6B | Con MSA opcional | Plegamiento all-atom, 48 bloques | AGPL-3.0 | Hugging Face (no oficial) |
| ESMFold2 oficial (Biohub/esm) | no disponible en la información | Con MSA | Implementación de referencia | no disponible en la información | Repositorio GitHub |

La comparación con AlphaFold2/3 u otros predictores no está disponible en la información proporcionada; no se aportan cifras de precisión (GDT, lDDT) para ninguno de los modelos.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que el equipo de ESMFold2 no escribió esta ficha y de que la implementación es de OFoldX; los resultados pueden diferir de los del repositorio de referencia.
- Licencia AGPL-3.0: el uso en servicios de red implica obligaciones de liberación del código; conviene revisar con asesoría legal antes de integrarlo en productos comerciales.
- Fecha de corte de datos en septiembre de 2021: no incorpora estructuras del PDB posteriores a esa fecha.
- Esta variante Fast no acepta MSA, lo que puede reducir la precisión en secuencias con pocos homólogos; para esos casos la variante completa es la adecuada.
- Riesgo de confianza sobreestimada: como cualquier predictor, las cabezas de confianza pueden ser optimistas en regiones desordenadas o de baja cobertura; conviene validar con datos experimentales.
- Sesgos de dataset: el PDB y AlphaFold DB están sesgados hacia familias proteicas sobrerrepresentadas y hacia organismos modelo.
- Dependencias externas para el diseño de anticuerpos: ANARCI y `hmmscan` (HMMER) deben estar instalados y accesibles en el PATH.
- El flujo de diseño requiere el repositorio experimental completo, incluso cuando los críticos de escalado están desactivados.
- Sin información publicada sobre cuantización, latencia ni benchmarks: no es posible estimar con rigor el rendimiento en producción a partir de los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step1000k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Codificador ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Código de la implementación: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Repositorio oficial: https://github.com/Biohub/esm
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Librería ofoldx: https://ofoldx.valtech.ai/
