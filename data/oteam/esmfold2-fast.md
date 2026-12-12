# oteam/esmfold2-fast

## Resumen

ESMFold2-fast es un modelo de predicción de estructura de proteínas a nivel de atomo completo, desarrollado originalmente por el equipo de Biohub (Salvatore Candido et al.) y reimplementado de forma no oficial por el equipo OFoldX. Utiliza el modelo de lenguaje de proteínas ESMC-6B congelado como extractor de representaciones de secuencia, que alimenta un tronco de plegamiento recurrente de 24 bloques; una cabeza de difusión genera coordenadas atomicas y cabezas de distograma y confianza puntuan la predicción. Esta variante "fast" se distingue por operar en modo de secuencia unica, sin condicionamiento por MSA (alineamiento multiple de secuencias), lo que reduce el coste computacional frente a la variante completa de 48 bloques.

El modelo resuelve el problema de la predicción de estructura proteica tridimensional directamente a partir de la secuencia de aminoacidos, sin necesidad de evidencia evolutiva adicional. Su relevancia radica en que permite plegar proteínas de forma rapida cuando no se dispone de un MSA, un escenario habitual en diseno de proteinas de novo o en filtrado de alto rendimiento de candidatos.

La implementacion es no oficial y depende de la libreria `ofoldx`. El checkpoint reporta 188,7 millones de parametros en el fichero de pesos (excluyendo el encoder ESMC-6B congelado, que se descarga aparte). La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco de plegamiento recurrente condicionado por ESMC, con cabeza de difusion para coordenadas atomicas, distograma y confianza |
| Parametros totales | 188.694.167 (pesos del checkpoint, sin el encoder ESMC-6B congelado); la model card indica 6.533,862 M incluyendo ESMC |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de proteínas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2-fast emplea un encoder de lenguaje de proteínas congelado (ESMC-6B, checkpoint MultiMolecule) que produce representaciones de secuencia. Estas alimentan un tronco de plegamiento recurrente de 24 bloques con cuatro pasadas de tronco (trunk passes). Sobre las representaciones resultantes, una cabeza de difusion genera las coordenadas atomicas en 14 pasos de muestreo, mientras que cabezas auxiliares de distograma y confianza puntuan la prediccion. Las dimensiones internas son: single size 384, pair size 256, atom size 128 y token size 768. A diferencia de la variante completa, esta version no acepta condicionamiento por MSA.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con fecha de corte en septiembre de 2021. El proceso consta de tres etapas con contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan unicamente las cabezas de difusion y confianza. Los objetivos de entrenamiento combinan difusion, distograma y confianza. ESMC se preentreno por separado (consultar su model card para el corpus de secuencias).

## Capacidades

- Prediccion de estructura proteica a nivel de atomo completo a partir de secuencia de aminoacidos o de una estructura de entrada en formato CIF.
- Generacion de coordenadas atomicas mediante muestreo por difusion (14 pasos), devolviendo estructuras en orden de muestreo con sus valores de confianza.
- Puntuacion de confianza de la prediccion mediante cabezas dedicadas.
- Modo de secuencia unica: no requiere MSA, lo que agiliza el plegado cuando no hay evidencia evolutiva disponible.
- Acepta secuencias de proteínas directamente, ademas de estructuras.
- La familia ESMFold2 incluye variantes experimentales con inversion diferenciable para diseno de secuencias de binders (la variante `esmfold2-experimental-fast`), aunque esta ficha corresponde al checkpoint `esmfold2-fast`.
- No soporta tool calling, agentes ni capacidades multilingues: es un modelo especializado en biologia estructural.

## Casos de uso

- Plegado rapido de proteinas sin MSA: cuando no se dispone de alineamiento multiple, el modelo predice la estructura tridimensional directamente desde la secuencia, aprovechando su modo de secuencia unica.
- Filtrado de alto rendimiento en diseno de proteinas: al ser la variante ligera de 24 bloques, permite plegar y puntuar grandes lotes de candidatos generados por metodos de diseno de novo antes de pasar a validacion experimental.
- Anotacion estructural en pipelines bioinformaticos: integrable mediante la libreria `ofoldx` para obtener estructuras y valores de confianza en flujos automatizados de analisis de secuencias.
- Priorizacion de dianas en investigacion: prediccion de la estructura de proteinas de interes para guiar experimentos de biologia estructural cuando la determinacion experimental es costosa.
- Analisis de variantes: plegado de secuencias mutantes para comparar confianza estructural y detectar posibles efectos de mutaciones sobre el plegamiento.
- Docencia y prototipado en biologia computacional: al tener un coste menor que la variante completa, sirve para explorar el comportamiento del plegado en entornos con recursos limitados.
- Base para diseno de binders: aunque el diseno requiere la variante experimental, esta version puede emplearse para rankear candidatos mediante predicciones de plegamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,8 GB en safetensors, pero debe sumarse el encoder ESMC-6B congelado, que se descarga por separado y domina el consumo de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del encoder ESMC-6B, se requiere una GPU con memoria suficiente para un modelo de 6B parametros.
- Cabe en GPU de consumo: no confirmado; depende de la VRAM necesaria para ESMC-6B y del modo de ejecucion.
- Opciones de despliegue: la libreria `ofoldx` (pip install ofoldx), con pipelines `fold` y `design`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Bloques de plegamiento | MSA | Encoder | Parametros (M) | Licencia |
|---|---|---|---|---|---|
| ESMFold2-fast (este) | 24 | No | ESMC-6B | 6.533,862 (con ESMC) | AGPL-3.0 |
| ESMFold2 | 48 | Si | ESMC-6B | 6.579,881 (con ESMC) | AGPL-3.0 |
| ESMFold2-experimental-fast | 24 | No | ESMC-6B | 6.531,003 (con ESMC) | AGPL-3.0 |

Las tres variantes comparten encoder ESMC-6B congelado y difieren en numero de bloques, uso de MSA y proposito (prediccion estandar frente a optimizacion de binders). No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card la declara explicitamente como no oficial y escrita por el equipo OFoldX, no por los autores originales de ESMFold2.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden impedir su integracion en productos propietarios sin liberar el codigo; revisar antes de uso comercial.
- Sin MSA: el modo de secuencia unica puede reducir la precision frente a la variante completa en proteinas que se benefician de evidencia evolutiva.
- Fecha de corte de entrenamiento en septiembre de 2021: estructuras posteriores no estan cubiertas.
- Dependencia de la libreria `ofoldx` y del checkpoint externo ESMC-6B, que debe descargarse por separado.
- Riesgo de predicciones de baja confianza en regiones desordenadas o sin homologia conocida; conviene consultar los valores de confianza devueltos.
- No es un modelo de lenguaje: no genera texto ni soporta conversacion, tool calling ni tareas generales.
- El diseno de binders requiere la variante experimental y dependencias adicionales (ANARCI, HMMER `hmmscan` en el PATH).

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-fast
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante experimental fast: https://huggingface.co/oteam/esmfold2-experimental-fast
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Codigo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio original: https://github.com/Biohub/esm
- Libreria ofoldx: https://ofoldx.valtech.ai/
