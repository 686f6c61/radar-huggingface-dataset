# oteam/esmfold2-experimental-fast

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas atomo a atomo desarrollado originalmente por el equipo de Biohub (antes EvolutionaryScale) y descrito en el articulo "Language Modeling Materializes a World Model of Protein Biology". Esta ficha corresponde a `oteam/esmfold2-experimental-fast`, una implementacion no oficial publicada por el equipo OFoldX (OTeam-AI4S) dentro de la libreria `ofoldx`.

El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente de 24 bloques y una cabeza de difusion que genera coordenadas atomicas. La variante experimental-fast expone inversion diferenciable para el diseno de secuencias de binders de proteinas mediante optimizacion por gradientes, lo que permite usar el propio modelo como funcion objetivo en pipelines de diseno computacional.

Es relevante ahora porque permite reproducir y experimentar con las capacidades de plegamiento y diseno de binders de ESMFold2 desde una implementacion abierta en Python, sin depender del repositorio oficial, aunque con la advertencia de que es un desarrollo de terceros y de que la licencia AGPL-3.0 impone obligaciones copyleft notables en uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente condicionado por ESMC con cabeza de difusion para generacion de coordenadas atomicas (24 bloques de plegamiento) |
| Parametros totales | 179.178.967 (pesos del checkpoint del Hub); 6.531,003 M segun la tabla del modelo, que incluye el codificador ESMC-6B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biologia estructural basado en secuencias de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Otros parametros de arquitectura de la variante Experimental Fast:

| Parametro | Valor |
|---|---|
| Bloques de plegamiento | 24 |
| Condicionamiento MSA | No |
| Codificador ESMC | 6B (congelado) |
| Single Size | 384 |
| Pair Size | 256 |
| Atom Size | 128 |
| Token Size | 768 |
| Trunk Passes | 4 |
| Sampling Steps | 14 |
| Tamano del repositorio | 0.7 GB |

## Arquitectura y entrenamiento

ESMFold2 utiliza un codificador ESMC-6B congelado para producir representaciones de secuencia que alimentan un tronco de plegamiento recurrente de 24 bloques en esta variante Fast (frente a 48 bloques en la version completa). Una cabeza de difusion genera las coordenadas atomicas y cabezas adicionales de distograma y confianza puntuan la prediccion. A diferencia de la variante completa `oteam/esmfold2`, esta version Fast no acepta evidencia de MSA; opera solo con secuencia unica.

Segun la model card, el entrenamiento se realiza en tres etapas progresivas con el tronco ESMC-6B congelado, generacion de coordenadas atomicas mediante difusion y cabezas de confianza supervisadas. El numero de tokens de entrenamiento y la composicion detallada del dataset no se especifican en la informacion disponible. Las variantes experimentales anaden inversion diferenciable para optimizar secuencias de binders, combinadas con criticos de escalado intermedios (`oteam/esmfold2-experimental-fast-base300m-step*` y `base600m-step*`).

## Capacidades

- Prediccion de estructura de proteinas atomo a atomo (all-atom) a partir de secuencia.
- Generacion de estructuras con muestreo por difusion: 14 pasos de muestreo por defecto, con resultados ordenados por orden de muestreo.
- Puntuacion de confianza de la prediccion y distograma asociado.
- Diseno de binders de proteinas mediante inversion diferenciable y optimizacion basada en gradientes.
- Deteccion de anticuerpos y puntuacion de regiones CDR mediante ANARCI (requiere el ejecutable `hmmscan` de HMMER en el `PATH`).
- Entrada directa de secuencias de proteinas o de estructuras en formato CIF mediante `ofoldx.io.read_structure`.
- No soporta tool calling, agentes, conversacion ni procesamiento de lenguaje natural generico: es un modelo especializado en biologia estructural.

## Casos de uso

- Prediccion de estructura de proteinas en investigacion academica: a partir de una secuencia se obtiene una estructura atomica con puntuaciones de confianza, util para priorizar candidatos antes de validacion experimental por crio-EM o cristalografia.
- Diseno computacional de binders: la inversion diferenciable permite optimizar secuencias de binders de 60 a 120 residuos contra una diana dada y clasificar los candidatos con las propias predicciones de plegamiento.
- Deteccion y anotacion de anticuerpos en bases de datos: el flujo utiliza ANARCI y HMMER para identificar regiones CDR y puntuarlas, integrable en pipelines de bioinformatica.
- Filtrado de modelos generativos de proteinas: usar el modelo como critico para evaluar la plausibilidad estructural de secuencias producidas por modelos generativos, aprovechando las cabezas de confianza.
- Analisis de variantes y mutaciones: predecir el efecto de mutaciones sobre la conformacion local comparando estructuras generadas con distintas secuencias en la misma diana.
- Prototipado rapido en entornos de investigacion con recursos limitados: al descartar MSA y usar 24 bloques, la variante Fast reduce el coste de inferencia frente a la version completa de 48 bloques, adecuada para exploracion iterativa.
- Integracion en pipelines de diseno de proteinas con `ofoldx`: el modelo se invoca mediante `ofoldx.pipeline("design", ...)` y devuelve candidatos ordenados, facilitando bucles de optimizacion automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta estimaciones de coste computacional para la arquitectura completa ESMFold2 (variante de 48 bloques): 51,208 GFLOPs y 25,591 GMACs en un forward simple sobre la entrada sintetica pequena de ejemplo. Para la variante Experimental Fast no se reportan cifras de FLOPs ni de MACs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB en safetensors, pero el flujo en tiempo de ejecucion descarga el codificador ESMC-6B congelado (referencia `multimolecule/esmc-6b`), cuyo peso domina el consumo de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del codificador de 6B, se requiere una GPU con memoria suficiente para cargar un modelo de miles de millones de parametros; no se especifican modelos concretos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`), con las APIs `ofoldx.pipeline("fold", ...)` y `ofoldx.pipeline("design", ...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/esmfold2-experimental-fast | 179 M en checkpoint; 6.531 M con ESMC-6B | No disponible | No | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| oteam/esmfold2 | 6.579,881 M (incluye ESMC-6B) | No disponible | Si | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| oteam/esmfold2-fast | 6.533,862 M (incluye ESMC-6B) | No disponible | No | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| ESMFold2 oficial (Biohub/esm) | No disponible en la informacion | No disponible | No disponible | No disponible | Repositorio oficial Biohub/esm |

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo autor de ESMFold2 no escribio la ficha; cualquier resultado debe validarse frente al repositorio oficial `Biohub/esm`.
- Licencia AGPL-3.0: impone obligaciones copyleft sobre obras derivadas y sobre el uso en red; es una restriccion relevante para productos comerciales cerrados.
- Variante Fast sin MSA: la ausencia de condicionamiento por alineamientos multiples puede reducir la precision en dianas dificiles respecto a la variante completa de 48 bloques.
- Estado experimental: la inversion diferenciable para diseno de binders, el flujo de deteccion de anticuerpos y los criticos de escalado se presentan como experimentales y en evolucion.
- Dependencias externas fragiles: la deteccion de anticuerpos requiere `hmmscan` de HMMER en el `PATH`; la inferencia depende del codificador ESMC-6B descargado a traves de la cache de Hugging Face.
- Riesgo de alucinacion estructural: como todo modelo de prediccion estructural, puede producir conformaciones plausibles pero incorrectas, especialmente en regiones desordenadas; conviene apoyarse en las puntuaciones de confianza.
- Adopcion muy reducida: 35 descargas y 0 likes en el momento de la consulta, y actualizacion reciente (2026-12-28), lo que sugiere poca validacion comunitaria.
- Uso no lingueistico: no procesa texto ni idiomas naturales; los campos de idiomas y contexto conversacional no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast
- Codigo OFoldX (esmfold2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Articulo de referencia: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial Biohub/esm: https://github.com/Biohub/esm
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Codificador ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante rapida: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
