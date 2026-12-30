# oteam/esmfold2-experimental-fast-base600m-step250k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas a nivel atomico que combina un codificador de lenguaje de proteinas congelado (ESMC) con un tronco de plegado recurrente y una cabeza de difusion que genera coordenadas atomicas. La implementacion oficial corresponde al equipo de Biohub dentro del proyecto [Biohub/esm](https://github.com/Biohub/esm) y se describe en el articulo *Language Modeling Materializes a World Model of Protein Biology*. La variante documentada aqui, `oteam/esmfold2-experimental-fast-base600m-step250k`, es una implementacion **no oficial** publicada por el equipo OFoldX (OTeam-AI4S), que no ha contado con la participacion de los autores originales en la redaccion de la model card.

El checkpoint pertenece a la familia experimental "fast": la variante ligera pensada para optimizacion de secuencias de binders mediante gradientes, con 24 bloques de plegado, sin acondicionamiento por MSA (secuencia unica) y con el codificador ESMC de 6B parametros congelado compartido con el resto de variantes. La carga completa del checkpoint ronda los 6.531 millones de parametros, de los cuales 171.293.800 corresponden a los pesos almacenados en el repositorio del Hub; el resto provienen del ESMC-6B descargado desde la cache de Hugging Face. El repositorio ocupa 6,7 GB.

Es relevante ahora porque expone, en una libreria Python (`ofoldx`), tanto la prediccion de estructura all-atom como un flujo de diseno de binders basado en inversion diferenciable, algo que los modelos de plegado de generaciones anteriores no ofrecian. El nombre del checkpoint (`base600m`, `step250k`) indica un punto de control intermedio de la escalera de criticos de escalado del flujo experimental, util para evaluar el comportamiento de la optimizacion de secuencias a distintos presupuestos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegado recurrente all-atom condicionado por ESMC, con cabeza de difusion para coordenadas atomicas; 24 bloques de plegado (variante Fast) |
| Parametros totales | 6.531,003 M segun la tabla del autor (incluye el codificador ESMC-6B congelado); 171.293.800 parametros de pesos en el repositorio del Hub |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de proteina; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (dominio biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tarea (pipeline) | other (prediccion de estructura de proteinas, diseno de binders) |
| Tamano del repo | 6,7 GB |
| Dimensiones internas | single 384, pair 256, atom 128, token 768 |
| Tokenizacion de proteinas | codificador ESMC-6B congelado (MultiMolecule) |
| Pases del tronco | 4 |
| Pasos de muestreo | 14 |
| Descargas / likes | 35 / 0 |
| Fechas | creado 2026-12-11, actualizado 2026-12-28 |

## Arquitectura y entrenamiento

El modelo sigue el esquema ESMC-conditioned recurrent all-atom folding model con generacion de coordenadas por difusion. Un codificador de lenguaje de proteinas congelado (ESMC-6B) produce representaciones de secuencia que alimentan un tronco de plegado recurrente de 24 bloques (frente a los 48 bloques de las variantes completas). A partir de las representaciones resultantes, una cabeza de difusion genera las coordenadas atomicas, mientras que una cabeza de distograma y una cabeza de confianza puntuan la prediccion. Las variantes `experimental` y `experimental-fast` exponen ademas inversion diferenciable para el diseno de secuencias de binders.

Segun la model card, ESMFold2 se entrena en tres fases progresivas: un tallo de lenguaje ESMC-6B congelado, generacion de coordenadas atomicas basada en difusion y cabezas de confianza supervisadas. En esta variante Fast no hay acondicionamiento por MSA, por lo que el plegado se apoya unicamente en la secuencia. El autor no detalla el numero de tokens de la fase de lenguaje ni la composicion del dataset de plegado; esos datos no estan disponibles en la informacion proporcionada. El sufijo `base600m-step250k` corresponde al hito de 250.000 pasos de la escalera de criticos de escalado de base 600M, dentro de la familia `oteam/esmfold2-experimental-fast-base300m-*` y `base600m-*` (pilares de 250k, 500k, 750k, 1000k y 1500k pasos).

Como referencia de coste, la variante completa ESMFold2 con 48 bloques y MSA registra 6.579,881 M de parametros y 51,208 GFLOPs / 25,591 GMACs en una pasada de inferencia sobre la entrada sintetica pequena del ejemplo de la API, medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`. Para las variantes Fast y experimental los valores de FLOPs y MACs no estan disponibles.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico (coordenadas de todos los atomos, no solo esqueleto).
- Generacion de estructuras mediante muestreo por difusion con multiples muestras ordenadas y valores de confianza asociados.
- Puntuacion de la propia prediccion mediante cabezas de distograma y confianza.
- Modo de secuencia unica: la variante Fast no requiere MSA, lo que simplifica el pipeline frente a las variantes con acondicionamiento MSA.
- Diseno de secuencias de binders mediante optimizacion basada en gradientes (variantes experimentales), con ranking de candidatos mediante predicciones de plegado.
- Deteccion de anticuerpos y puntuacion de CDR mediante ANARCI, que requiere el ejecutable `hmmscan` de HMMER en el `PATH`.
- Acepta directamente secuencias de proteinas o ficheros de estructura en formato `cif`.
- No se documentan capacidades linguisticas, de generacion de texto, vision, audio ni tool calling.

## Casos de uso

- Prediccion de estructura de proteina desde secuencia unica: el pipeline `fold` acepta directamente una secuencia de aminoacidos y devuelve estructuras all-atom con confianza, sin necesidad de construir un MSA, gracias al ESMC-6B congelado y al tronco de 24 bloques de la variante Fast. Es adecuado para cribar rapidamente miles de secuencias en un flujo de diseno.
- Diseno de binders por optimizacion diferencial: el pipeline `design` optimiza secuencias de binder mediante gradientes y ordena los candidatos con la propia prediccion de plegado. En una campana de diseno de fijadores, se puede generar un conjunto de candidatos de 80 residuos y priorizar experimentalmente solo los mejor clasificados.
- Cribado de variantes mutantes: plegar cada mutante con el modelo Fast y comparar la caida de confianza y la distorsion del distograma permite descartar mutaciones desestabilizantes antes de expresar las proteinas.
- Analisis estructural a escala de proteoma: con 24 bloques y sin MSA, cada plegado es mas barato que en la variante completa, lo que permite procesar lotes grandes de secuencias candidatas en una GPU consumer sin recurrir a un cluster.
- Puntuacion de candidatos en un pipeline de generacion de proteinas: integrar el modelo como critico para reordenar salidas de un generador y seleccionar las propuestas mas plausibles estructuralmente.
- Ingenieria de anticuerpos: con deteccion ANARCI y puntuacion de CDR, el flujo experimental permite localizar regiones determinantes de complementariedad y priorizar redisenos en esas regiones.
- Validacion de modelos generativos de proteinas: usar las estructuras predichas y su confianza como senal objetiva para evaluar disenos propuestos por otros sistemas, comparando el ranking asignado con resultados experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente datos de coste computacional (parametros, FLOPs y MACs de la variante completa), sin valores de TM-score, RMSD, pLDDT ni metricas equivalentes para esta variante experimental.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 6,7 GB y el checkpoint declara 6.531 M de parametros incluyendo el ESMC-6B congelado; en bf16 los pesos del codificador completo rondan los 13 GB antes de contar estados intermedios de la difusion, por lo que se espera una necesidad superior a los 16 GB, aunque el dato no esta documentado.
- El checkpoint del Hub tiene 171.293.800 parametros de pesos propios; el ESMC-6B se descarga en tiempo de ejecucion desde la cache de Hugging Face (`multimolecule/esmc-6b`).
- GPU recomendadas: no disponibles en la documentacion. Por tamano de pesos completos, caben con holgura en A100 40/80 GB, H100 80 GB y, con cuantizacion no documentada, podrian ajustarse en GPU consumer de 24 GB como RTX 4090; esta ultima afirmacion no esta respaldada por datos del autor.
- Despliegue: exclusivamente mediante la libreria `ofoldx` (`pip install ofoldx`), con pipelines `fold` y `design`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato GGUF no esta disponible.
- Latencia y throughput: no disponibles. Solo se conocen 4 pases del tronco y 14 pasos de muestreo por prediccion, y los 51,208 GFLOPs / 25,591 GMACs de la variante completa sobre la entrada sintetica de ejemplo.

## Comparativa con modelos similares

| Modelo | Bl. plegado | MSA | Parametros (M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/esmfold2-experimental-fast-base600m-step250k | 24 | no | 6.531,003 | AGPL-3.0 | Hub (OFoldX, no oficial) |
| oteam/esmfold2-fast | 24 | no | 6.533,862 | AGPL-3.0 | Hub (OFoldX, no oficial) |
| oteam/esmfold2 | 48 | si | 6.579,881 | AGPL-3.0 | Hub (OFoldX, no oficial) |
| oteam/esmfold2-experimental | 48 | si | 6.577,468 | AGPL-3.0 | Hub (OFoldX, no oficial) |
| ESMFold2 oficial (Biohub) | 48 / 24 | si / no | no disponible en la informacion | no disponible en la informacion | repositorio Biohub/esm |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; el unico eje de comparacion documentado entre variantes es el coste computacional de la variante completa (51,208 GFLOPs, 25,591 GMACs, 14 pasos de muestreo, 4 pases de tronco). El checkpoint descrito se distingue del resto por ser un hito intermedio de la escalera de criticos de escalado (paso 250k de base 600M), pensado para evaluar la evolucion durante el entrenamiento y no como checkpoint final.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo que desarrolla ESMFold2 (Biohub) no ha escrito esta model card ni avala esta variante. Cualquier resultado debe validarse frente a la implementacion oficial [Biohub/esm](https://github.com/Biohub/esm).
- Licencia AGPL-3.0: impone obligaciones de copyleft en red. El uso comercial y la integracion en servicios gestionados exigen revisar esas obligaciones, y cualquier redistribucion del modelo debe respetar la misma licencia.
- Checkpoint intermedio: el sufijo `step250k` indica un punto de control de una escala de entrenamiento, no un modelo convergido; la precision estructural puede ser inferior a la de los checkpoints de pasos superiores de la misma escalera (500k a 1500k).
- Sin MSA: la variante Fast no admite evidencia de alineamiento multiple, lo que limita la precision en proteinas sin homologos cercanos o con plegados poco representados en los datos de entrenamiento.
- Riesgo de alucinacion estructural: como cualquier predictor de plegado, puede producir estructuras plausibles pero incorrectas en regiones de baja confianza; los valores de confianza deben usarse como filtro.
- Datos de entrenamiento no documentados: la model card no detalla volumen de tokens, composicion del dataset ni sesgos derivados del mismo, por lo que no es posible auditar sesgos de dominio.
- Dependencias externas no triviales: el flujo de diseno de anticuerpos requiere ANARCI y el ejecutable `hmmscan` de HMMER en el `PATH`; la inferencia descarga el ESMC-6B de MultiMolecule desde la cache de Hugging Face.
- Sin cuantizacion documentada: no hay formatos GGUF ni variantes cuantizadas publicadas, lo que dificulta el despliegue en hardware de memoria limitada.
- Adopcion muy baja: 35 descargas y 0 likes en el momento de redactar esta ficha, lo que reduce la base de usuarios que han validado el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step250k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Variante experimental Fast: https://huggingface.co/oteam/esmfold2-experimental-fast
- Codigo del modelo (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Repositorio oficial de ESMFold2: https://github.com/Biohub/esm
- Articulo: https://biohub.ai/papers/esm_protein.pdf
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
