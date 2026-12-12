# oteam/esmfold2-experimental-fast-base600m-step500k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas "all-atom" desarrollado originalmente por el equipo de Biohub (Chan Zuckerberg Initiative), descrito en el articulo "Language Modeling Materializes a World Model of Protein Biology". Esta ficha concreta, `oteam/esmfold2-experimental-fast-base600m-step500k`, es una implementacion no oficial publicada por el equipo OFoldX, que adapta la arquitectura original para su uso con la libreria `ofoldx`.

El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente de 24 bloques y una cabeza de difusion que genera coordenadas atomicas. La variante "experimental fast" esta orientada a la optimizacion de secuencias de binders proteicos mediante gradientes, prescindiendo de evidencia MSA para ganar velocidad.

Con 746 millones de parametros reportados en el checkpoint (el conteo completo de la variante incluye el encoder ESMC-6B congelado, ascendiendo a unos 6.531 millones), el modelo es relevante para investigadores que necesitan predecir estructuras proteicas o disenar binders sin depender de la infraestructura oficial de Biohub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESMC-conditioned recurrent all-atom folding model con cabeza de difusion |
| Parametros totales | 746.268.557 (checkpoint); ~6.531 M incluyendo encoder ESMC-6B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de secuencia; sin limite documentado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 utiliza un encoder de lenguaje de proteinas congelado (ESMC-6B) que proporciona representaciones de secuencia a un tronco de plegamiento recurrente. En esta variante "fast", el tronco consta de 24 bloques de plegamiento (frente a los 48 de la version completa), con tamanos de single 384, pair 256, atom 128 y token 768, cuatro pasadas de tronco y 14 pasos de muestreo. Una cabeza de difusion genera las coordenadas atomicas, mientras que cabezas de distograma y confianza puntuan la prediccion. Esta variante no acepta evidencia MSA.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El proceso consta de tres etapas con contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan unicamente las cabezas de difusion y confianza. Los objetivos de entrenamiento combinan difusion, distograma y confianza. ESMC se preentreno por separado.

## Capacidades

- Prediccion de estructura proteica all-atom (coordenadas atomicas completas, no solo backbone).
- Generacion de multiples muestras de estructura con valores de confianza asociados (orden de muestreo y scores).
- Acepta tanto estructuras de entrada (formato CIF) como secuencias de proteinas directamente.
- Optimizacion de secuencias de binders proteicos mediante gradientes (variante experimental).
- Ranking de candidatos de binder basado en predicciones de plegamiento.
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR (requiere ANARCI y HMMER `hmmscan`).
- No soporta tool calling, agentes, vision, audio ni capacidades de lenguaje natural: es un modelo especifico de biologia estructural.

## Casos de uso

- Prediccion de estructura de proteinas desconocidas: dada una secuencia, el modelo genera coordenadas atomicas con scores de confianza, util para anotar proteinas sin estructura experimental resuelta.
- Diseno de binders proteicos: la variante experimental permite optimizar secuencias de union mediante gradientes y rankear candidatos por calidad de plegamiento predicha.
- Ingenieria de anticuerpos: con deteccion automatica de anticuerpos y puntuacion de CDR, se puede evaluar y optimizar regiones determinantes de complementariedad.
- Filtrado en pipelines de proteinas: usar las predicciones y scores de confianza como criterio para descartar disenos inestables antes de sintesis o validacion experimental.
- Analisis estructural comparativo: generar estructuras alternativas (multiples muestras) para estudiar flexibilidad conformacional de una misma secuencia.
- Investigacion en plegamiento: al ser una implementacion abierta de ESMFold2, sirve para reproducir y extender experimentos del articulo original sin depender del repositorio oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 3,0 GB y el encoder ESMC-6B congelado anade varios GB adicionales (el conteo completo ronda los 6.531 M de parametros).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el encoder de 6B congelado sugiere requisitos elevados de memoria.
- Opciones de despliegue: exclusivamente mediante la libreria `ofoldx` (`pip install ofoldx`), con pipelines `fold` y `design`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Bloques de plegamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 (completo) | ~6.579,9 M (con ESMC) | Si | 48 | AGPL-3.0 (via OFoldX) | Hugging Face (oteam/esmfold2) |
| ESMFold2 Fast | ~6.533,9 M (con ESMC) | No | 24 | AGPL-3.0 (via OFoldX) | Hugging Face (oteam/esmfold2-fast) |
| Experimental Fast (este) | ~6.531,0 M (con ESMC) | No | 24 | AGPL-3.0 | Hugging Face (este repo) |
| AlphaFold2 / AlphaFold3 | no disponible | Si | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar entre variantes de la propia familia ESMFold2; no se proporcionan datos de rendimiento frente a AlphaFold u otros predictores.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo de Biohub no escribio esta model card ni valida esta version; puede diferir del comportamiento del modelo original.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con el uso comercial propietario; revisar antes de integrar en productos.
- Variante "experimental": orientada a optimizacion de binders, no necesariamente al mejor rendimiento en prediccion general de estructura.
- Sin evidencia MSA en esta variante: puede reducir la precision en secuencias donde la informacion de homologos es critica.
- Fecha de corte de datos (septiembre de 2021): proteinas descubiertas o depositadas despues no estan representadas en el entrenamiento.
- Dependencia de herramientas externas para anticuerpos: requiere ANARCI y HMMER (`hmmscan`) en el PATH.
- Riesgo de alucinacion estructural: como todo predictor, puede generar estructuras plausibles pero incorrectas; los scores de confianza deben interpretarse con cautela.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step500k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial: https://github.com/Biohub/esm
