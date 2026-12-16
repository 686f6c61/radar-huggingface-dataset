# oteam/esmfold2-experimental-fast-base600m-step250k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas a nivel atomico desarrollado originalmente por Biohub (antiguo EvolutionaryScale) y reimplementado de forma no oficial por el equipo OFoldX. Utiliza un encoder de lenguaje de proteinas congelado (ESMC-6B) que alimenta un tronco de plegado recurrente, del que un cabezal de difusion genera coordenadas atomicas y cabezales auxiliares de distograma y confianza puntuan la prediccion. Esta variante concreta, `esmfold2-experimental-fast-base600m-step250k`, corresponde al modelo experimental rapido de 24 bloques de plegado, sin condicionamiento por MSA, destinado a la optimizacion de secuencias de binders mediante gradientes.

El modelo resuelve el problema de predecir la estructura tridimensional de una proteina a partir de su secuencia (y opcionalmente evidencia MSA) y, en su variante experimental, permite ademas disenar secuencias de binder mediante inversion diferenciable. Es relevante porque combina un encoder de lenguaje de 6B parametros con un tronco de plegado ligero, lo que reduce el coste de inferencia frente a modelos de prediccion estructural de mayor tamano, manteniendo la capacidad de generar coordenadas atomicas completas.

El checkpoint publicado ocupa 3,0 GB en el Hub y declara 746.268.557 parametros en los metadatos de pesos, aunque la model card indica que los recuentos de parametros de la familia incluyen el encoder ESMC-6B congelado (6531,003 M para la variante Experimental Fast). Esta discrepancia sugiere que el archivo publicado contiene solo los pesos del tronco y cabezales, mientras que el encoder se descarga por separado desde el checkpoint de MultiMolecule.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegado recurrente todo-atomo condicionado por ESMC, con cabezal de difusion para generacion de coordenadas |
| Parametros totales | 746.268.557 (metadatos del Hub); 6531,003 M segun la model card incluyendo el encoder ESMC-6B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de biologia estructural, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 emplea un encoder de lenguaje de proteinas congelado (ESMC-6B) que proporciona representaciones de secuencia a un tronco de plegado recurrente de 24 bloques (en la variante Fast). Un cabezal de difusion genera las coordenadas atomicas, mientras que cabezales de distograma y confianza evaluan la prediccion. La variante Experimental Fast no acepta condicionamiento por MSA y expone inversion diferenciable para el diseno de secuencias de binder. Los hiperparametros de la variante son: Single Size 384, Pair Size 256, Atom Size 128, Token Size 768, 4 pasos de tronco y 14 pasos de muestreo.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB) con fecha de corte de septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El modelo se entrena con objetivos de difusion, distograma y confianza en tres etapas con tamano de contexto creciente; en la etapa final se congelan las capas principales de plegado y se entrenan los cabezales de difusion y confianza. ESMC se preentreno por separado y su corpus de secuencias se documenta en su propia model card.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico a partir de secuencia o estructura de entrada.
- Generacion de coordenadas atomicas mediante cabezal de difusion con multiples pasos de muestreo.
- Puntuacion de confianza y distograma de la prediccion.
- Diseno de binders de proteinas mediante optimizacion de secuencias con gradientes (variante experimental).
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR mediante ANARCI y HMMER (`hmmscan`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.

## Casos de uso

- Prediccion estructural en pipelines de biologia computacional: el modelo genera estructuras todo-atomo a partir de secuencias de proteinas, adecuado para analisis de fold y cribado de candidatos donde no se dispone de estructura experimental.
- Diseno de binders terapeuticos: la variante experimental optimiza secuencias de binder con gradientes y clasifica candidatos mediante predicciones de plegado, util en descubrimiento de anticuerpos y peptidos de union.
- Ingenieria de anticuerpos: la deteccion automatica de disenos de anticuerpos y la puntuacion de CDR con ANARCI/HMMER permiten evaluar regiones determinantes de complementariedad en pipelines de desarrollo.
- Cribado de variantes: al ser una variante Fast sin MSA, permite evaluar rapidamente el impacto estructural de mutaciones en librerias de secuencias.
- Validacion de modelos generativos de proteinas: las predicciones de confianza y distograma sirven para puntuar y filtrar secuencias generadas por otros modelos.
- Investigacion en biologia estructural: analisis de conformaciones y comparacion de predicciones con estructuras experimentales del PDB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa 3,0 GB en safetensors; el encoder ESMC-6B congelado se descarga por separado y, junto con el tronco y cabezales, eleva el requisito total por encima de los 3 GB del archivo, sin dato exacto disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el tamano del checkpoint (3,0 GB) sugiere que podria caber en GPUs con 8-16 GB, pero no se confirma en la documentacion.
- Opciones de despliegue: libreria `ofoldx` (pip install ofoldx), con pipelines `fold` y `design`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast (este) | 746 M publicados (6531 M con ESMC-6B) | No disponible | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 (completo) | 6579,881 M con ESMC-6B | No disponible | Si | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 6533,862 M con ESMC-6B | No disponible | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Experimental | 6577,468 M con ESMC-6B | No disponible | Si | AGPL-3.0 | Hugging Face (oteam) |

No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo OFoldX no es el autor original de ESMFold2; la implementacion oficial esta en Biohub/esm.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de software derivado; revisar antes de integrar en productos propietarios.
- Variante experimental: el checkpoint esta marcado como experimental y destinado a optimizacion de binders, no a prediccion estructural de produccion.
- Sin condicionamiento por MSA: la variante Fast no acepta evidencia MSA, lo que puede reducir la precision en proteinas con homologia informativa.
- Fecha de corte de datos: el entrenamiento usa PDB y AFDB con corte de septiembre de 2021, por lo que estructuras posteriores no estan representadas.
- Dependencias externas: el flujo de diseno de binders requiere el repositorio experimental completo, ANARCI y el ejecutable `hmmscan` de HMMER en el PATH.
- Riesgo de alucinacion estructural: como todo modelo de prediccion, puede generar coordenadas plausibles pero incorrectas; deben validarse con metricas de confianza y, cuando sea posible, experimentalmente.
- Discrepancia de parametros: los metadatos del Hub (746 M) no coinciden con el recuento de la model card (6531 M con encoder); verificar que el encoder ESMC-6B se descarga correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step250k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Variante Experimental: https://huggingface.co/oteam/esmfold2-experimental
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial: https://github.com/Biohub/esm
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Encoder ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
