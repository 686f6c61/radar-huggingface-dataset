# oteam/esmfold

## Resumen

ESMFold v1 es un modelo de prediccion de estructura tridimensional de proteinas a partir de una unica secuencia de aminoacidos. La implementacion oficial procede de Meta AI (publicada en *Science* en 2023), y la ficha que nos ocupa, `oteam/esmfold`, es una reimplementacion no oficial distribuida por el equipo OFoldX dentro de su libreria `ofoldx`. El modelo combina un tallo de lenguaje de proteinas ESM-2 de 3B parametros con un tronco de plegado con reciclado, un modulo estructural de atencion por puntos invariantes (IPA) y cabezas de distograma, pTM, LM y pLDDT por atomo.

El modelo suma 3.525.238 millones de parametros en total (3525,238 M segun la model card), con 36 capas en el tallo ESM-2 de anchura 2560 y 40 cabezas de atencion, 48 bloques de plegado, 8 bloques de modulo estructural, 12 cabezas IPA y 4 pasadas de reciclado. Su relevancia actual radica en que permite predecir estructuras atomicas sin alineamiento multiple de secuencias (MSA), reduciendo drasticamente el coste computacional frente a AlphaFold2 en escenarios de secuencia unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de proteinas ESM-2 (36 capas, anchura 2560, 40 cabezas) con tronco de plegado reciclado (48 bloques), modulo estructural IPA (8 bloques, 12 cabezas IPA, 4 pasadas de reciclado) y cabezas distograma, pTM, LM y pLDDT por atomo |
| Parametros totales | 3.525.238 millones (3525,238 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con recortes de 256 residuos y ajuste fino con recortes de 384 residuos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni int8) |
| Idiomas soportados | No aplica (entrada: secuencia de aminoacidos) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors (tamano del repo: 8,4 GB) |

## Arquitectura y entrenamiento

ESMFold parte de un tallo ESM-2 de 3B parametros congelado durante el entrenamiento del modulo de plegado. Las representaciones del modelo de lenguaje se agregan mediante pesos de capa aprendidos y alimentan 48 bloques de plegado reciclados; sobre ellos actua un modulo estructural basado en atencion por puntos invariantes (IPA) con 8 bloques y 12 cabezas IPA. Las cabezas finales producen distograma, pTM, LM y pLDDT por atomo. El entrenamiento usa las perdidas FAPE y de distograma de AlphaFold2 junto con las cabezas pLDDT y pTM.

El tallo ESM-2 se preentreno sobre UniRef50 (version de septiembre de 2021). ESMFold se entreno con cadenas del PDB publicadas hasta el 1 de mayo de 2020, con resolucion de 9 Å o mejor y longitud mayor de 20 residuos, agrupadas al 40 % de identidad de secuencia (25.450 clusters que cubren 325.498 cadenas individuales), junto con 13.477.259 estructuras predichas por AlphaFold2 filtradas a pLDDT medio > 70. El procedimiento consta de 125.000 pasos con recortes de 256 residuos y 25.000 pasos de ajuste fino con recortes de 384 residuos y perdida de violacion estructural.

## Capacidades

- Prediccion de estructura 3D de proteinas a partir de una secuencia unica de aminoacidos, sin MSA.
- Salida de estructura decodificada junto con valores de confianza: `mean_plddt`, `ptm`, `plddt`, `plddt_per_atom`, `pae` y `distogram`.
- Modulo de plegado con reciclado (4 pasadas) que refina la estructura iterativamente.
- Confianza por atomo (pLDDT por atomo), util para filtrar regiones desordenadas o de baja fiabilidad.
- Integracion via pipeline `ofoldx.pipeline("fold", model="oteam/esmfold")`.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, tool calling ni agentes.

## Casos de uso

- Anotacion estructural a gran escala de proteomas: el modelo predice estructuras atomo a atomo desde secuencia unica, lo que permite procesar miles de proteinas sin construir MSA, donde AlphaFold2 seria prohibitivo por coste y tiempo.
- Filtrado previo en pipelines de diseno de proteinas: usar `mean_plddt` y `ptm` para descartar candidatos generados con baja confianza estructural antes de pasar a validacion experimental.
- Prediccion de regiones desordenadas: el `plddt_per_atom` permite identificar residuos con baja confianza que probablemente correspondan a segmentos intrinsecamente desordenados.
- Analisis de mutaciones puntuales: plegar secuencias wild-type y variantes para comparar distogramas y pLDDT y detectar cambios estructurales locales.
- Integracion en servidores de bioinformatica como servicio de inferencia por lotes usando el pipeline `fold` de `ofoldx`.
- Investigacion comparativa de representaciones: reutilizar el tallo ESM-2 congelado y los pesos de capa aprendidos para analisis de secuencias y embeddings estructurales.
- Construccion de bases de datos estructurales para busqueda de dominios: usando `pae` y distograma para inferir interacciones entre dominios en cadenas largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas tipo TM-score o RMSD frente a AlphaFold2 u otros predictores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3.525 M de parametros en safetensors y un repo de 8,4 GB, una inferencia en fp32 superaria los 14 GB, mientras que en bf16/fp16 rondaria los 7-8 GB (estimacion basada en el numero de parametros, no documentada por el autor).
- GPU recomendadas: no disponible en la documentacion.
- Compatibilidad con GPU de consumo: no disponible; no se documenta cuantizacion GGUF ni int8/4-bit que facilite su ejecucion en tarjetas de gama de consumo.
- Opciones de despliegue: exclusivamente via la libreria `ofoldx` con el pipeline `ofoldx.pipeline("fold", model="oteam/esmfold")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card reporta FLOPs y MACs por forward sobre una entrada sintetica pequena: 131,659 GFLOPs y 65,763 GMACs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/esmfold (ESMFold v1 reimplementado) | 3525,238 M | No disponible | Secuencia unica, tallo ESM-2 + tronco de plegado | AGPL-3.0-or-later | Hugging Face (repo de 8,4 GB) |
| ESMFold v1 oficial (Biohub/esm-archive) | 3525,238 M (misma arquitectura) | No disponible | Igual | No disponible en la informacion | Repositorio oficial en GitHub |
| AlphaFold2 | No disponible | No disponible | MSA + tronco de plegado | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de benchmarks ni metricas comparativas entre estas opciones en la informacion proporcionada, por lo que no se puede comparar rendimiento numerico.

## Limitaciones y advertencias

- Reimplementacion NO oficial: la model card indica explicitamente que este modelo es una implementacion no oficial de ESMFold v1 y que el equipo original no ha escrito esta ficha.
- Licencia AGPL-3.0-or-later: es una licencia copyleft fuerte que afecta a servicios en red; su uso comercial en productos o servicios distribuidos requiere revision legal y cumplimiento de obligaciones de codigo fuente. La mayoria de usos comerciales cerrados no son compatibles sin cumplimiento de la AGPL.
- Ausencia de benchmarks: no hay metricas publicadas en la ficha para validar la calidad de las predicciones de esta reimplementacion concreta frente al modelo oficial.
- Contexto limitado por entrenamiento: el modelo se entreno con recortes de 256 y 384 residuos; no se documenta su comportamiento en cadenas muy largas.
- Riesgo de alucinacion estructural: en regiones sin homologia clara o en secuencias fuera de la distribucion de entrenamiento, el modelo puede producir estructuras con falsa confianza; es imprescindible usar `mean_plddt`, `plddt_per_atom` y `pae` como filtros.
- Sesgos: no se documenta analisis de sesgos sobre composicion de PDB o UniRef50; el sesgo del dataset de entrenamiento hacia proteinas bien estudiadas y de mayor resolucion puede afectar a proteinas poco representadas.
- Dependencia de la libreria `ofoldx`: no existe una via de inferencia documentada fuera de esa libreria, lo que limita la portabilidad.
- Descargas y likes: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica que la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold
- Articulo original (Science, 2023): https://www.science.org/doi/10.1126/science.ade2574
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Repositorio oficial original: https://github.com/Biohub/esm-archive
- Documentacion de la libreria `ofoldx`: https://ofoldx.valtech.ai/
- Licencia AGPL-3.0-or-later: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
