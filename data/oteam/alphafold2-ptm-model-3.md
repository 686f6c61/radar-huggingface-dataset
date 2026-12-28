# oteam/alphafold2-ptm-model-3

## Resumen

`oteam/alphafold2-ptm-model-3` es una implementación no oficial de AlphaFold 2 con cabeza de predicción de confianza pTM (predicted Template Modelling score) y PAE, publicada por el equipo OFoldX (OTeam AI4S) en Hugging Face y distribuida con la librería `ofoldx`. Se trata de la variante "Monomer pTM" descrita en la propia model card, orientada a predecir la estructura tridimensional de proteínas monoméricas a partir de su secuencia de aminoácidos, un alineamiento múltiple de secuencias (MSA) y plantillas estructurales opcionales.

El modelo consta de unos 93,3 millones de parámetros (92.974.859 según los metadatos del Hub; 93.323 millones en la tabla de especificación de la model card) y sigue la arquitectura original del artículo de Jumper et al. (2021): un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un módulo estructural de atención de puntos invariante que predice marcos de esqueleto, ángulos de cadenas laterales, coordenadas atómicas y confianza.

Su relevancia radica en que ofrece una reimplementación abierta y autocontenida del modelo de predicción de estructuras más citado de la última década, con pesos en `safetensors`, pipeline listo para usar (`AlphaFold2Pipeline`) y soporte de evaluación por pases múltiples del tronco (4 pasadas en el monómero). El repositorio ocupa 0,4 GB y registra 17 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + bloques extra-MSA (4) + módulo estructural de atención de puntos invariante (8 bloques) |
| Parametros totales | 92.974.859 (metadatos del Hub); 93,323 M en la tabla de la model card para "Monomer pTM" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la limitación viene impuesta por la longitud de la MSA y el número de residuos, no publicada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no de lenguaje); la model card indica "no disponibles" |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors |

Datos adicionales de arquitectura (tabla "Model Specification" de la model card, variante Monomer pTM): MSA size 256, pair size 128, single size 384 y 4 pasadas del tronco (trunk passes, incluida la pasada inicial). FLOPs estimados: 1,654 G; MACs: 0,823 G, medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils` sobre la pequeña entrada sintética del ejemplo de la API.

## Arquitectura y entrenamiento

El modelo sigue el diseño de AlphaFold 2 descrito en el artículo original: un tronco Evoformer con 48 bloques que actualiza de forma conjunta las representaciones de MSA (tamaño 256) y de pares de residuos (tamaño 128) mediante atención con sesgo bidireccional y operaciones de "triangle updates" y "triangle attention". La representación de residuo individual tiene dimensión 384. A continuación, un módulo estructural de 8 bloques con atención de puntos invariante predice marcos de esqueleto, ángulos de cadenas laterales, coordenadas atómicas y las puntuaciones de confianza pLDDT, PAE y pTM. Esta variante incorpora además 4 bloques extra-MSA y 4 pasadas del tronco (la primera más tres de reciclado), lo que permite refinar la predicción iterativamente.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO (no aplica en este dominio). Sí menciona que existe una pérdida de entrenamiento con MSA enmascarada (`AlphaFold2MaskedMsaLoss`) y que las variantes de la familia son tres: `oteam/alphafold2` (monómero con pLDDT), `oteam/alphafold2-ptm` (monómero con PAE y pTM, a la que pertenece esta ficha) y `oteam/alphafold2-multimer` (complejos multi-cadena, con 21 pasadas de tronco). Hay que subrayar que se trata de una implementación **no oficial**: el equipo de DeepMind que publicó AlphaFold 2 no escribió esta model card ni avala estos pesos.

## Capacidades

- Predicción de estructura tridimensional de proteínas monoméricas a partir de secuencia, MSA y plantillas estructurales opcionales.
- Predicción de confianza por residuo (pLDDT), por pares (PAE) y global (pTM), lo que permite decidir qué regiones son fiables y cuáles probablemente son intrínsecamente desordenadas.
- Predicción de marcos de esqueleto (N, Cα, C), ángulos de cadenas laterales (chi) y coordenadas atómicas completas.
- Refinamiento iterativo mediante 4 pasadas del tronco (recycling), lo que mejora la consistencia de la predicción.
- Entrada basada en tensores crudos (`AlphaFold2Input`) y salida estructurada (`AlphaFold2Output`), integrable en pipelines propios.
- Evaluación de "initial guess" mediante las clases `AlphaFold2InitialGuessModel`, `AlphaFold2InitialGuessProcessor` y `AlphaFold2InitialGuessPipeline`, orientadas a la evaluación de diseños de binders.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo biológico de dominio específico.

## Casos de uso

- **Anotación de proteomas a escala genómica**: el modelo predice la estructura de cada ORF de un genoma bacteriano o fúngico a partir de su MSA, y la confianza pTM/PAE permite filtrar automáticamente las predicciones fiables para cultivar un catálogo estructural.
- **Priorización de dianas terapéuticas**: antes de iniciar una campaña de drug discovery, se modela la estructura del dominio funcional de la diana y se evalúan bolsillos de unión sobre la superficie predicha, usando la PAE para descartar dominios mal plegados.
- **Diseño de binders y proteínas de novo**: combinando la variante *initial guess* con herramientas de diseño (RFdiffusion, ProteinMPNN), el modelo sirve como evaluador rápido de si un diseño candidato se pliega con la topología esperada.
- **Predicción de efectos de mutaciones**: para una variante missense, se predice la estructura de la proteína nativa y la mutante y se compara la estabilidad local (ángulos chi, contactos, PAE), lo que ayuda a clasificar variantes de significado incierto.
- **Análisis de regiones intrínsecamente desordenadas**: los valores bajos de pLDDT por residuo permiten identificar RIDs y diseñar constructos truncados para expresión y cristalografía.
- **Pipeline docente para bioinformática estructural**: al estar disponible vía `ofoldx`, el modelo permite montar un aula o un taller de plegado computacional con un repositorio de 0,4 GB y una API Python clara (processor, model, pipeline), sin depender del binario oficial.
- **Validación de modelos generativos de proteínas**: se usa como oráculo de plegado para puntuar secuencias generadas por modelos de lenguaje de proteínas, descartando las que no convergen a una estructura plausible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta FLOPs (1,654 G) y MACs (0,823 G) para una entrada sintética pequeña usada en el ejemplo de la API, pero no incluye valores de TM-score, RMSD ni comparativas con AlphaFold 2 oficial sobre CAMEO, CASP14 o PDB. No se inventan cifras.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita en la model card. Con ~93 M de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 370 MB, y la memoria real vendrá dominada por las activaciones del Evoformer (MSA de 256 × longitud de secuencia × dimensión), que crecen cuadráticamente con la longitud. Para secuencias de hasta ~300 residuos, una GPU de 16-24 GB debería ser suficiente; para secuencias de 1000+ residuos hará falta una GPU de 40-80 GB o recortar el MSA.
- **GPU recomendadas**: A100 40/80 GB o H100 80 GB para proteínas de gran tamaño y uso en producción; RTX 4090 (24 GB) como opción de gama alta para secuencias medianas; A10/A6000 para inferencia por lotes.
- **Cabe en GPU de consumo**: sí, en RTX 4090 (24 GB) y RTX 4080/3090 (16-24 GB) para secuencias cortas y medianas. En GPUs con 8-12 GB cabe si se reduce el tamaño de la MSA y la longitud de la secuencia.
- **Opciones de despliegue**: la librería nativa `ofoldx` (pipeline `AlphaFold2Pipeline`); al estar en formato `safetensors`, se puede servir con frameworks genéricos de PyTorch, aunque no se documenta soporte de vLLM, TGI ni Ollama, que no están pensados para este modelo. Se recomienda usar el repositorio oficial `OTeam-AI4S/OFoldX` y sus scripts.
- **Latencia y throughput estimados**: no disponibles. La model card solo indica que las pasadas del tronco son 4 (la inicial más tres de reciclado).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `oteam/alphafold2-ptm` (esta ficha) | Evoformer + módulo estructural | ~93 M | Secuencia + MSA (256) + plantillas | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face (repo de 0,4 GB) |
| `oteam/alphafold2` | Evoformer + módulo estructural | ~93,3 M | Secuencia + MSA | pLDDT | AGPL-3.0 | Hugging Face |
| `oteam/alphafold2-multimer` | Evoformer + módulo estructural multi-cadena | ~93,3 M | Secuencia + MSA emparejada | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (DeepMind) | Evoformer + módulo estructural | ~93 M por modelo (5 modelos) | Secuencia + MSA + plantillas | pLDDT, PAE, pTM | Licencia AlphaFold (uso no comercial en pesos; código Apache 2.0) | GitHub `google-deepmind/alphafold` |
| ESMFold (Meta) | ESM-2 + módulo estructural | ~650 M (ESMFold) | Secuencia única (sin MSA) | pLDDT | MIT (pesos y código) | Hugging Face `facebook/esmfold_v1` |

No se dispone de datos comparativos de rendimiento (TM-score, RMSD) entre estas variantes en la información proporcionada. La principal diferencia práctica es que AlphaFold 2 depende de MSA y plantillas, mientras que ESMFold es un modelo de secuencia única, más rápido pero habitualmente menos preciso en proteínas sin homólogos conocidos.

## Limitaciones y advertencias

- **Implementación no oficial**: el equipo de DeepMind no redactó esta model card ni avala estos pesos. Para uso crítico, verificar el repositorio OFoldX frente al `google-deepmind/alphafold` oficial.
- **Licencia AGPL-3.0**: impone obligaciones de copyleft sobre la obra derivada, incluido el código que la enlace (si se distribuye). Para uso comercial cerrado hay que revisar el cumplimiento de la AGPL, y además tener en cuenta que el modelo original de DeepMind tiene restricciones adicionales de uso no comercial sobre los pesos; esta ficha no puede garantizar la compatibilidad.
- **Dependencia de MSA**: sin MSA o con MSA de baja calidad, la precisión cae de forma notable; no es un modelo "secuencia única" como ESMFold.
- **Límite de longitud**: la memoria crece con la longitud de la secuencia y el tamaño de la MSA; proteínas muy largas pueden requerir técnicas de segmentación o MSA reducida, con la consiguiente pérdida de precisión en el ensamblaje global.
- **Regiones desordenadas**: los valores bajos de pLDDT no implican necesariamente error, sino desorden intrínseco; no interpretar esos residuos como "fallo" del modelo.
- **Modelo monomérico**: esta variante no predice complejos; para eso está `oteam/alphafold2-multimer`. Tampoco modela ligandos, iones, ADN/ARN ni modificaciones postraduccionales.
- **Riesgo de alucinación estructural**: en dominios sin homólogos o con MSA pobre el modelo puede producir plegamientos topológicamente plausibles pero biológicamente incorrectos; la PAE y el pTM deben usarse como cribado, no como verdad absoluta.
- **Sesgos del dataset de entrenamiento**: los pesos originales de AlphaFold 2 están entrenados sobre el PDB, sesgado hacia proteínas bien cristalizadas y hacia organismos modelo; proteínas de organismos extremófilos o poco representados en el PDB pueden recibir predicciones peores.
- **Sin datos de benchmarks publicados**: al no haber resultados medidos en la model card, no se puede garantizar que la reimplementación reproduzca el rendimiento del AlphaFold 2 oficial.
- **Repo pequeño y poco validado**: 17 descargas y 0 likes; el proyecto está en una fase temprana y la API de `ofoldx` puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/alphafold2-ptm-model-3
- Variante sin pTM: https://huggingface.co/oteam/alphafold2
- Variante con pTM (familia): https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper principal: https://doi.org/10.1038/s41586-021-03819-2
- Paper de AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper de initial-guess: https://doi.org/10.1038/s41467-023-38328-5
