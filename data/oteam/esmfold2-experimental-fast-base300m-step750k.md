# oteam/esmfold2-experimental-fast-base300m-step750k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas a nivel atomico desarrollado por el equipo de Biohub (Chan Zuckerberg Initiative), con una implementacion no oficial publicada por el equipo OFoldX bajo el identificador `oteam/esmfold2-experimental-fast-base300m-step750k`. El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente y una cabeza de difusion que genera coordenadas atomicas, ademas de cabezas de distograma y confianza que puntuan la prediccion.

Esta variante concreta es la version "experimental fast": un modelo de 24 bloques de plegamiento, sin condicionamiento por MSA (alineamiento multiple de secuencias), pensado para la optimizacion de secuencias de binders proteicos mediante gradientes. El checkpoint incluye el encoder ESMC-6B congelado, lo que eleva el recuento de parametros hasta aproximadamente 504 millones en los pesos safetensors publicados, frente a los 6.531 millones que declara la model card del autor al contabilizar el encoder completo.

La relevancia del modelo radica en que expone inversion diferenciable para el diseno de secuencias de binders, una capacidad poco comun en modelos de plegamiento abiertos. Su licencia AGPL-3.0 y su naturaleza experimental lo sitúan como una herramienta de investigacion mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente condicionado por ESMC con generacion de coordenadas por difusion |
| Parametros totales | 504.189.575 (pesos safetensors publicados); 6.531.003.000 segun la model card incluyendo el encoder ESMC-6B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Otros parametros de la variante experimental fast segun la model card: 24 bloques de plegamiento, sin MSA, ESMC de 6B, tamano single 384, tamano pair 256, tamano atom 128, tamano token 768, 4 pasadas de tronco, 14 pasos de muestreo.

## Arquitectura y entrenamiento

ESMFold2 emplea un encoder de lenguaje de proteinas congelado (ESMC-6B, checkpoint MultiMolecule) que proporciona representaciones de secuencia a un tronco de plegamiento recurrente. Sobre ese tronco, una cabeza de difusion genera las coordenadas atomicas, mientras que una cabeza de distograma y una cabeza de confianza puntuan la prediccion resultante. La variante "fast" reduce el tronco a 24 bloques y elimina el condicionamiento por MSA, lo que la hace apta para plegamiento de secuencia unica. La variante "experimental" anade inversion diferenciable para el diseno de secuencias de binders.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El procedimiento combina objetivos de difusion, distograma y confianza, y se desarrolla en tres etapas con tamano de contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan unicamente las cabezas de difusion y confianza. ESMC se preentreno por separado.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico (all-atom) a partir de secuencia o de estructura de entrada.
- Generacion de coordenadas atomicas mediante muestreo por difusion, con multiples estructuras en orden de muestreo.
- Puntuacion de confianza de las predicciones mediante cabezas dedicadas de distograma y confianza.
- Plegamiento de secuencia unica sin necesidad de MSA en esta variante fast.
- Diseno de secuencias de binders proteicos mediante optimizacion basada en gradientes (inversion diferenciable).
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR mediante ANARCI y HMMER (`hmmscan`).
- Acepta tanto estructuras en formato CIF como secuencias de proteinas directamente.

## Casos de uso

- Prediccion rapida de estructura de proteinas de secuencia unica: al prescindir de MSA, la variante fast permite obtener estructuras en escenarios donde no hay alineamientos disponibles o donde se prioriza la velocidad sobre la precision.
- Diseno de binders proteicos: el pipeline `design` optimiza secuencias de binder con gradientes y clasifica candidatos mediante predicciones de plegamiento, util para generar bibliotecas de candidatos en investigacion de proteinas de union.
- Ingenieria de anticuerpos: la deteccion automatica de disenos de anticuerpos y la puntuacion de CDR con ANARCI permiten filtrar y priorizar candidatos terapeuticos en etapas tempranas.
- Analisis estructural de alto rendimiento: el muestreo por difusion con multiples estructuras de salida facilita la exploracion de conformaciones alternativas y la evaluacion de incertidumbre estructural.
- Filtrado en pipelines de diseno computacional: las cabezas de confianza y distograma permiten descartar candidatos poco plausibles antes de costosos experimentos de laboratorio.
- Investigacion en plegamiento de proteinas: la disponibilidad del codigo y los pesos permite reproducir y extender experimentos sobre modelos de lenguaje de proteinas como world models de biologia estructural.
- Integracion en flujos de diseno de proteinas de union: combinado con el resto de variantes del repositorio OFoldX, permite alternar entre plegamiento con y sin MSA segun la disponibilidad de evidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 2,0 GB en safetensors, aunque la model card declara 6.531 millones de parametros incluyendo el encoder ESMC-6B congelado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria oficial de inferencia es `ofoldx` (instalable via `pip install ofoldx`), que expone pipelines `fold` y `design`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast (este) | 504 M publicados / 6.531 M con ESMC-6B | No disponible | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 6.533,862 M (con ESMC-6B) | No disponible | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 (completo) | 6.579,881 M (con ESMC-6B) | No disponible | Si | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Experimental | 6.577,468 M (con ESMC-6B) | No disponible | Si | AGPL-3.0 | Hugging Face (oteam) |

No se dispone de datos de rendimiento comparativo entre variantes ni frente a otros modelos de plegamiento en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: esta variante esta pensada para optimizacion de secuencias de binders, no como checkpoint principal de prediccion de estructura.
- Implementacion no oficial: la model card la escribe el equipo OFoldX, no el equipo de Biohub que desarrollo ESMFold2; puede haber divergencias respecto al modelo original.
- Sin MSA: la variante fast no acepta evidencia de alineamiento multiple, lo que puede reducir la precision en proteinas con pocos homologos conocidos.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden condicionar el uso comercial y la distribucion de derivados; revisar antes de integrar en productos.
- Dependencia de la libreria `ofoldx` y, para diseno de anticuerpos, de ANARCI y del ejecutable `hmmscan` de HMMER en el PATH.
- Fecha de corte de datos de septiembre de 2021: el modelo no conoce estructuras ni secuencias posteriores.
- Riesgo de alucinacion estructural: como todo modelo generativo de estructuras, puede producir plegamientos plausibles pero incorrectos; las cabezas de confianza deben usarse como filtro, no como garantia.
- Sesgos conocidos: no documentados en la informacion disponible.
- El recuento de parametros de los safetensors (504 M) difiere del declarado en la model card (6.531 M con encoder), lo que conviene tener en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base300m-step750k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Repositorio oficial de ESMFold2: https://github.com/Biohub/esm
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Documentacion de la libreria ofoldx: https://ofoldx.valtech.ai/
