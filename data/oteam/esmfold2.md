# oteam/esmfold2

## Resumen

ESMFold2 es una implementación no oficial del modelo de predicción de estructura proteica ESMFold2 descrito en el artículo *Language Modeling Materializes a World Model of Protein Biology* (Candido, Hayes, Derry, Rao y Lin). El paquete, publicado en Hugging Face bajo el identificador `oteam/esmfold2` por el equipo OFoldX, reproduce tanto el modelo completo de plegamiento de 48 bloques recursivos con acondicionamiento opcional por MSA como una variante rápida de 24 bloques de secuencia única.

Resuelve la predicción de estructura al-atom de proteínas y la optimización de secuencias de binders mediante gradientes. La arquitectura es un modelo de plegamiento recurrente condicionado por el modelo de lenguaje ESMC-6B congelado (6.000 millones de parámetros, del que dependen todos los checkpoints), más una cabeza de difusión que genera coordenadas atómicas y cabezas de distograma y confianza. El número de parámetros de los pesos publicados en el Hub es de 234.713.111 (frente a 6.579,881 millones totales declarados en la ficha del autor, que incluyen el encoder congelado).

Es relevante porque combina un backbone de lenguaje proteico de gran escala con un tronco de plegamiento recurrente y un módulo de difusión: no se limita a predecir la estructura de una secuencia dada, sino que expone variantes experimentales con inversión diferenciable del plegador para diseñar secuencias de binder. El repositorio ocupa 0,9 GB y la librería de inferencia es `ofoldx`, no la pila estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente (48 bloques / 24 en la variante Fast) condicionado por el modelo de lenguaje ESMC-6B congelado, con cabeza de difusión para coordenadas atómicas y cabezas de distograma y confianza |
| Parametros totales | 234.713.111 (pesos publicados en el Hub); 6.579,881 M según la ficha del autor incluyendo el encoder ESMC-6B congelado (6.533,862 M en Fast) |
| Parametros activos | No es un MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (la entrada son secuencias de aminoácidos y estructuras CIF, no texto natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se compone de un encoder ESMC-6B congelado (`multimolecule/esmc-6b`) que proporciona representaciones de secuencia, acoplado a un tronco de plegamiento recurrente que ejecuta 4 pasadas (trunk passes) por defecto. Las dimensiones internas son 384 para la representación simple, 256 para la de pares, 128 para la de átomos y 768 para tokens. La generación de coordenadas atómicas se realiza con una cabeza de difusión con 14 pasos de muestreo, y la predicción se puntúa con cabezas de distograma y confianza.

La variante completa de 48 bloques acepta evidencia de perfiles MSA (alineamientos múltiples) como condicionamiento adicional, mientras que la variante Fast de 24 bloques trabaja solo con secuencia única. Los cuatro checkpoints listados comparten las dimensiones internas citadas y solo difieren en el número de bloques y en la disponibilidad de MSA. Los recuentos de FLOPs y MACs publicados (51,208 G y 25,591 G respectivamente para el modelo base) son estimaciones de una única pasada hacia delante sobre una entrada sintética pequeña, medidas con `multimolecule.utils`; no representan el coste de inferencia sobre proteínas reales.

El entrenamiento se describe en la ficha del autor como tres etapas progresivas con el stem ESMC-6B congelado y generación de coordenadas mediante difusión; el resto de detalles (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la información proporcionada. Las variantes experimentales añaden una inversión diferenciable del plegador para optimizar secuencias de binder, y se acompañan de críticos de escalado intermedios: `oteam/esmfold2-experimental-fast-base300m-step{250k,500k,750k,1000k,1500k}` y `oteam/esmfold2-experimental-fast-base600m-step{250k,500k,750k,1000k,1500k}`.

## Capacidades

- Predicción de estructura proteica al-atom a partir de secuencia o de estructura de entrada en formato CIF.
- Acondicionamiento opcional con evidencia MSA en la variante de 48 bloques.
- Generación de múltiples conformaciones ordenadas por muestreo (el resultado devuelve las estructuras en orden de muestreo con sus valores de confianza).
- Puntuación mediante cabezas de distograma y de confianza; no se publica un ranking explícito de errores por residuo en la información disponible.
- Diseño de secuencias de binder mediante optimización basada en gradientes y ordenación de candidatos con predicciones de plegamiento (variantes experimentales).
- Detección de anticuerpos y puntuación de CDR mediante ANARCI, con dependencia externa de `hmmscan` de HMMER en el `PATH`.
- No dispone de tool calling, capacidades de agente ni generación de texto en lenguaje natural.

## Casos de uso

- Predicción de estructura para triaje de alto rendimiento: el modelo Fast de 24 bloques y secuencia única evita el coste de construir MSA y resulta adecuado para descartar candidatos de una librería antes de pasar a pliegues completos con MSA.
- Caracterización estructural en investigación básica: con la variante de 48 bloques y perfiles MSA se obtienen coordenadas al-atom y valores de confianza útiles para comparar hipótesis estructurales frente a un modelo de referencia.
- Diseño de binders proteicos: las variantes experimentales optimizan secuencias con gradientes y ordenan los candidatos evaluando su plegamiento, generando una lista de secuencias priorizada para validación experimental.
- Ingeniería de anticuerpos: el pipeline de diseño combina ANARCI y `hmmscan` para detectar motivos de anticuerpo y puntuar CDR, integrando la puntuación estructural con la anotación de regiones.
- Análisis de variantes: al aceptar secuencia directamente, puede plegarse una serie de mutantes de una proteína y comparar sus distogramas y confianza para priorizar variantes que alteren el plegado.
- Generación de conjuntos de datos estructurales: como devuelve varias conformaciones en orden de muestreo, sirve para construir colecciones de muestra para análisis de ensembling o para alimentar modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor solo incluye estimaciones de coste computacional para una pasada hacia delante (FLOPs y MACs) y no reporta métricas como TM-score, lDDT, RMSD ni comparaciones cuantitativas con ESMFold o AlphaFold2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de magnitud, el repositorio pesa 0,9 GB en safetensors y los pesos están en el orden de centenas de millones de parámetros, pero el checkpoint completo debe ejecutarse junto con el encoder ESMC-6B congelado de 6.000 millones de parámetros, descargado aparte desde `multimolecule/esmc-6b`; el pico de memoria vendrá dominado por el encoder.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; la dependencia de un encoder de 6B hace improbable que la inferencia quepa en GPU de consumo sin cuantización o mecanismos de descarga de capas.
- Opciones de despliegue: librería `ofoldx` (`pip install ofoldx`), con pipelines `ofoldx.pipeline("fold", model=...)` y `ofoldx.pipeline("design", model=...)`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, lo que es coherente con un modelo de estructura proteica y no de texto.
- Latencia y throughput estimados: no disponibles. Las cifras de 51,208 GFLOPs y 25,591 GMACs corresponden a una entrada sintética pequeña en una única pasada, no a proteínas reales, y solo están publicadas para el modelo base.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. La ficha describe el ESMFold2 oficial (`Biohub/esm`) como implementación de referencia frente a la que se posiciona esta reproducción no oficial, pero no se incluyen datos de rendimiento ni de especificaciones de los otros modelos para elaborar una tabla comparativa.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/esmfold2 | Reproducción no oficial de ESMFold2 | 234,7 M en pesos publicados; 6.579,9 M incluyendo ESMC-6B | No disponible | AGPL-3.0 | Hugging Face (`oteam/esmfold2`) |
| ESMFold2 oficial (Biohub/esm) | Implementación de referencia | No disponible | No disponible | No disponible | GitHub `Biohub/esm` |
| oteam/esmfold2-fast | Variante de secuencia única, 24 bloques | 6.533,9 M incluyendo ESMC-6B | No disponible | AGPL-3.0 | Hugging Face |
| oteam/esmfold2-experimental | Workflow de diseño de binders | 6.577,5 M incluyendo ESMC-6B | No disponible | AGPL-3.0 | Hugging Face |

## Limitaciones y advertencias

- Implementación no oficial: la ficha advierte explícitamente de que el equipo que publicó ESMFold2 no redactó esta model card; el autor es el equipo de OFoldX, por lo que la paridad con el modelo oficial no está verificada.
- Métricas ausentes: no se publican resultados de precisión estructural (TM-score, lDDT, RMSD) ni comparaciones frente a ESMFold, AlphaFold2 o el ESMFold2 oficial, de modo que su calidad real no puede contrastarse con datos.
- Licencia AGPL-3.0: es copyleft de red; el uso comercial y la integración en servicios requiere evaluar las obligaciones de liberación del código derivado. No es una licencia permisiva tipo MIT o Apache.
- Dependencia de un encoder de 6B: el coste real de memoria y cómputo queda dominado por el ESMC-6B congelado, descargado aparte del repositorio de 0,9 GB.
- Dependencias externas frágiles: la detección de anticuerpos requiere ANARCI y el ejecutable `hmmscan` de HMMER en el `PATH`; sin estas herramientas el pipeline de diseño falla en esa parte.
- Sin datos de sesgo y alucinación: no hay información sobre sesgos ni sobre fiabilidad por tipos de proteína (desordenadas, complejos, secuencias sin homología).
- Modelo recién publicado: con fecha de creación del 11 de diciembre de 2026, 42 descargas y sin likes, la base de usuarios y la validación de la comunidad son mínimas.
- Idiomas y contexto: no aplica al tratarse de un modelo de estructura proteica, pero no se especifican límites de longitud de secuencia, que condicionarán el encaje en memoria.

## Enlaces

- [Modelo en Hugging Face: oteam/esmfold2](https://huggingface.co/oteam/esmfold2)
- [Variante Fast: oteam/esmfold2-fast](https://huggingface.co/oteam/esmfold2-fast)
- [Variante experimental: oteam/esmfold2-experimental](https://huggingface.co/oteam/esmfold2-experimental)
- [Variante experimental rápida: oteam/esmfold2-experimental-fast](https://huggingface.co/oteam/esmfold2-experimental-fast)
- [Checkpoint ESMC-6B congelado: multimolecule/esmc-6b](https://huggingface.co/multimolecule/esmc-6b)
- [Artículo: Language Modeling Materializes a World Model of Protein Biology](https://biohub.ai/papers/esm_protein.pdf)
- [Repositorio oficial de ESMFold2: Biohub/esm](https://github.com/Biohub/esm)
- [Código de la implementación en OFoldX](https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2)
- [Librería ofoldx](https://ofoldx.valtech.ai/)
