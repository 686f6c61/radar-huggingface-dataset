# oteam/esmfold2-experimental-fast-base600m-step1500k

## Resumen

ESMFold2 es un modelo de predicción de estructura de proteínas de tipo all-atom desarrollado por el equipo de Biohub (Chan Zuckerberg Initiative), publicado en el artículo "Language Modeling Materializes a World Model of Protein Biology" (Candido et al., 2026). El modelo combina un codificador de lenguaje de proteínas congelado (ESMC-6B) con un tronco de plegamiento recurrente y una cabeza de difusión que genera coordenadas atómicas. Resuelve el problema de predecir la estructura tridimensional completa de una proteína a partir de su secuencia de aminoácidos, incluyendo todos los átomos pesados, y además permite el diseño de secuencias de binders mediante inversión diferenciable.

La variante aquí descrita, `esmfold2-experimental-fast-base600m-step1500k`, es una implementación no oficial publicada por el equipo OFoldX (oteam) en Hugging Face. Se trata de un checkpoint experimental del modelo rápido (24 bloques de plegamiento, sin condicionamiento MSA) con 746,3 millones de parámetros totales reportados en los safetensors, aunque la model card indica que el recuento completo de la variante (incluyendo el codificador ESMC-6B congelado) asciende a 6.531 millones. El checkpoint está pensado para la optimización de secuencias de binders mediante gradientes.

Es relevante ahora porque representa un paso hacia modelos de proteínas que integran representaciones de lenguaje a gran escala con generación de coordenadas 3D mediante difusión, y porque su naturaleza experimental y su licencia AGPL-3.0 lo hacen especialmente interesante para investigación y desarrollo de herramientas de diseño de proteínas, aunque con caveats importantes para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente all-atom condicionado por ESMC, con cabeza de difusión para generación de coordenadas y cabezas de distograma y confianza |
| Parámetros totales | 746.268.557 (safetensors del checkpoint); 6.531.003 M según la model card incluyendo el codificador ESMC-6B congelado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de secuencia de proteínas; no se especifica límite de residuos) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Librería | ofoldx |
| Pipeline | other |
| Bloques de plegamiento | 24 (variante Fast) |
| Condicionamiento MSA | No |
| Codificador ESMC | 6B (congelado) |
| Single Size | 384 |
| Pair Size | 256 |
| Atom Size | 128 |
| Token Size | 768 |
| Trunk Passes | 4 |
| Sampling Steps | 14 |
| Tamaño del repo | 3,0 GB |

## Arquitectura y entrenamiento

ESMFold2 emplea un codificador de lenguaje de proteínas congelado, ESMC-6B (checkpoint MultiMolecule ESMC-6B), que proporciona representaciones de secuencia a un tronco de plegamiento recurrente. Sobre este tronco, una cabeza de difusión genera las coordenadas atómicas, mientras que cabezas de distograma y de confianza puntúan la predicción. La variante Fast aquí descrita utiliza 24 bloques de plegamiento (frente a los 48 de la variante completa) y no acepta evidencia de MSA, lo que la hace más rápida y adecuada para secuencias individuales. Las variantes experimentales, como esta, exponen inversión diferenciable para el diseño de secuencias de binders.

El entrenamiento se realizó sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con un corte temporal de septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El proceso consta de tres etapas con tamaño de contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan las cabezas de difusión y confianza. Los objetivos de entrenamiento combinan difusión, distograma y confianza para la predicción de estructura all-atom. ESMC se preentrenó por separado, por lo que su corpus de secuencias se detalla en su propia model card.

## Capacidades

- Predicción de estructura de proteínas all-atom: genera coordenadas atómicas completas (átomos pesados) a partir de una secuencia de aminoácidos o de una estructura de entrada en formato CIF.
- Predicción de estructura single-sequence: la variante Fast no requiere MSA, lo que simplifica el flujo de trabajo para secuencias sin alineamientos disponibles.
- Diseño de binders de proteínas: las variantes experimentales permiten la optimización de secuencias de binders mediante gradientes, con ranking de candidatos basado en predicciones de plegamiento.
- Detección automática de anticuerpos: el pipeline de diseño detecta diseños de anticuerpos de forma automática salvo que se especifique `is_antibody`; la detección y puntuación de CDR utilizan ANARCI y requieren el ejecutable `hmmscan` de HMMER en el PATH.
- Puntuación de confianza: las cabezas de confianza proporcionan valores de confianza para las estructuras predichas, útiles para filtrar resultados.
- Generación de múltiples muestras: el resultado contiene estructuras predichas en orden de muestreo con sus valores de confianza disponibles.
- No soporta tool calling, function calling, agentes ni capacidades multilingües (no es un modelo de lenguaje general).

## Casos de uso

- Predicción de estructura de proteínas en investigación académica: dado que el modelo acepta secuencias directamente y no requiere MSA en su variante Fast, se puede usar para predecir estructuras de proteínas recién secuenciadas donde no existen alineamientos, integrando el pipeline `ofoldx.pipeline("fold", ...)` en flujos de análisis estructural.
- Diseño de binders terapéuticos: el pipeline `design` optimiza secuencias de binders mediante gradientes y clasifica candidatos por predicción de plegamiento, lo que permite generar librerías de candidatos para validación experimental en laboratorio.
- Diseño de anticuerpos: la detección automática de anticuerpos y la puntuación de CDR mediante ANARCI permiten evaluar y optimizar regiones determinantes de complementariedad en el contexto de ingeniería de anticuerpos.
- Filtrado y priorización de variantes: las cabezas de confianza permiten puntuar estructuras predichas y descartar modelos de baja calidad antes de análisis posteriores, reduciendo el coste computacional de estudios estructurales a gran escala.
- Análisis de interacciones proteína-proteína: al predecir estructuras all-atom con coordenadas completas, el modelo puede emplearse para estudiar interfaces y evaluar el efecto de mutaciones en la superficie de contacto.
- Docencia y formación en biología estructural: la disponibilidad de un pipeline sencillo vía `ofoldx` y la posibilidad de ejecutar sobre secuencias individuales facilitan su uso en entornos educativos para ilustrar la relación secuencia-estructura.
- Integración en pipelines de diseño computacional de proteínas: la naturaleza diferenciable de las variantes experimentales permite incorporar el modelo como componente en bucles de optimización de secuencias, combinándolo con otras herramientas de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint en safetensors ocupa 3,0 GB, pero el modelo completo incluye el codificador ESMC-6B congelado, que se descarga por separado a través del caché de Hugging Face y eleva sustancialmente los requisitos de memoria.
- GPU recomendadas: no disponible. Dado el tamaño del codificador ESMC-6B (6B parámetros), se requiere una GPU con memoria suficiente para alojar dicho codificador además del tronco de plegamiento; no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible. El tamaño combinado del codificador de 6B parámetros hace improbable su ejecución en GPUs de consumo sin cuantización, pero no se proporcionan datos al respecto.
- Opciones de despliegue: la librería oficial es `ofoldx` (instalable vía `pip install ofoldx`), que expone pipelines `fold` y `design`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast (este) | 746,3 M (checkpoint) / 6.531 M (con ESMC-6B) | No disponible | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 6.533,862 M (con ESMC-6B) | No disponible | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 (completo) | 6.579,881 M (con ESMC-6B) | No disponible | Sí | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Experimental (completo) | 6.577,468 M (con ESMC-6B) | No disponible | Sí | AGPL-3.0 | Hugging Face (oteam) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento predictivo con alternativas como AlphaFold2, AlphaFold3 o ESMFold original. La comparativa se limita a las variantes de la propia familia ESMFold2 publicadas por OFoldX.

## Limitaciones y advertencias

- Implementación no oficial: este checkpoint ha sido publicado por el equipo OFoldX, no por el equipo original de Biohub que desarrolló ESMFold2; la model card lo indica explícitamente.
- Carácter experimental: la variante está etiquetada como experimental y está orientada a la optimización de secuencias de binders, no necesariamente a la predicción de estructura de propósito general.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de software derivado; es necesario revisar los términos antes de integrarlo en productos propietarios.
- Corte temporal de datos: el entrenamiento utiliza PDB y AFDB con corte de septiembre de 2021, por lo que estructuras y secuencias posteriores a esa fecha no están representadas en los datos de entrenamiento.
- Dependencia de ESMC-6B: el modelo requiere descargar el checkpoint MultiMolecule ESMC-6B, cuya revisión exacta se registra en la configuración; esto añade dependencias externas y consumo de memoria.
- Requisitos adicionales para diseño de anticuerpos: la detección y puntuación de CDR requieren ANARCI y el ejecutable `hmmscan` de HMMER en el PATH, lo que complica el despliegue.
- Sin datos de benchmarks: no se han publicado métricas de rendimiento en la información disponible, por lo que no es posible evaluar su precisión frente a alternativas.
- Sin soporte de MSA en esta variante: la variante Fast no acepta evidencia de MSA, lo que puede limitar la precisión en secuencias con homólogos conocidos.
- Riesgo de alucinación estructural: como todo modelo generativo de estructuras, puede producir coordenadas plausibles pero incorrectas; se recomienda usar las puntuaciones de confianza y validación experimental.
- Idiomas: no aplica; el modelo no procesa texto natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step1500k
- Variante completa ESMFold2: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Variante Experimental: https://huggingface.co/oteam/esmfold2-experimental
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Código OFoldX (esmfold2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Librería ofoldx: https://ofoldx.valtech.ai/
- Artículo: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial de Biohub: https://github.com/Biohub/esm
