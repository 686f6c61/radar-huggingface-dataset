# oteam/protenix-base

## Resumen

Protenix-base (publicado como `oteam/protenix-base`) es un modelo de prediccion de estructura biomolecular a nivel atomico, es decir, un equivalente open source de AlphaFold3 que abarca proteinas, acidos nucleicos (ADN y ARN), ligandos de pequena molecula y sus complejos. Lo desarrolla el equipo AML AI4Science de ByteDance, y esta ficha concreta la mantiene el equipo OFoldX como implementacion no oficial. El modelo resuelve el problema de predecir la conformacion tridimensional conjunta de biomoleculas heterogeneas a partir de su composicion atomica, tarea critica en descubrimiento de farmacos, biologia estructural y diseno de moleculas.

Tecnicamente es un predictor de estructura con arquitectura Pairformer (tronco condicionado por MSA y reciclado), difusion de coordenadas EDM y cabezas de distograma y confianza. Esta variante base v0.5 tiene 48 bloques Pairformer, 4 etapas de MSA, dimensiones single/pair de 384/128, 10 pasadas de tronco y 368,15 millones de parametros, con pesos en safetensors de 1,5 GB.

Su relevancia actual radica en que ofrece una reproduccion abierta y completa de AlphaFold3 con licencia AGPL-3.0, algo poco habitual en el ecosistema, y en que forma parte de una familia con variantes (v1.0, v2, mini, tiny, constraint y structure-condition) que permiten ajustar el equilibrio entre precision y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con tronco MSA reciclado, difusion de coordenadas EDM y cabezas de distograma y confianza |
| Parametros totales | 368.174.515 (368,15 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de estructura atomica, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other |
| Tamano del repositorio | 1,5 GB |
| Bloques Pairformer | 48 |
| Etapas MSA | 4 |
| Dimension single / pair | 384 / 128 |
| Pasadas de tronco (trunk passes) | 10 |

## Arquitectura y entrenamiento

El modelo combina embeddings de atomos y de tokens con un tronco Pairformer condicionado por MSA y con reciclado iterativo (10 pasadas de tronco). Sobre esa representacion opera un modulo de difusion de coordenadas EDM que genera las posiciones atomicas, junto con cabezas auxiliares de distograma y de confianza que estiman la calidad de la prediccion. Las variantes v1.0 y Protenix-v2 admiten ademas plantillas estructurales alineadas, y existen variantes condicionadas por estructura y por restricciones que incorporan evidencia estructural adicional.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card remite a la seccion de training details del repositorio original para mas informacion. Cabe senalar que esta publicacion es una implementacion no oficial: el equipo de ByteDance no escribio esta model card, sino el equipo OFoldX.

## Capacidades

- Prediccion de estructura tridimensional a nivel atomico de proteinas, ADN, ARN, ligandos de pequena molecula y complejos multimoleculares.
- Generacion de multiples muestras de estructura en orden de muestreo, cada una con sus valores de confianza asociados.
- Soporte de guiado quimico sin entrenamiento (training-free chemical guidance) durante el muestreo, desactivado por defecto y configurable mediante `ProtenixTfgGuidance`.
- Aceptacion de plantillas estructurales (`templates=`) en los checkpoints v1.0 y v2.
- Variantes condicionadas por estructura (`structure_condition=`) que aceptan una estructura en memoria.
- Variantes con restricciones que aceptan registros `ProtenixAtomContact` para contactos atomicos.
- Requiere que los atomos de entrada tengan elementos y cargas formales conocidos.
- No es un modelo linguistico: no genera texto, codigo ni mantiene conversaciones, y no dispone de tool calling ni capacidades de agente.

## Casos de uso

- Descubrimiento de farmacos: prediccion del complejo proteina-ligando para estimar el modo de union de candidatos antes de sintetizarlos, aprovechando la capacidad de modelar simultaneamente proteinas y moleculas pequenas.
- Biologia estructural de acidos nucleicos: modelado de estructuras de ARN y ADN y de sus complejos con proteinas, un area donde los predictores clasicos de proteinas no llegan.
- Validacion de hipotesis experimentales: generacion de modelos estructurales preliminares que guien el diseno de experimentos de cristalografia o crio-microscopia electronica.
- Ingenieria de proteinas: evaluacion de como mutaciones concretas alteran la conformacion predicha, usando las cabezas de confianza para priorizar variantes.
- Diseno de moleculas guiado: uso del guiado quimico sin entrenamiento para dirigir el muestreo hacia restricciones quimicas conocidas, como distancias o contactos esperados.
- Analisis de complejos multimoleculares: modelado de ensamblajes con varias cadenas y componentes heterogeneos en una sola pasada del pipeline.
- Integracion en pipelines bioinformaticos: uso via la libreria `ofoldx` con la API `ofoldx.pipeline("fold", ...)` para automatizar predicciones por lotes en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 368 M de parametros, el peso en precision completa ronda los 1,5 GB (tamano del repositorio en safetensors), aunque el consumo real depende del tamano del complejo de entrada, del numero de muestras de difusion y de las pasadas de reciclado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el peso del modelo en si es reducido, pero la memoria de activaciones para complejos grandes puede ser el factor limitante.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (instalable con `pip install ofoldx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Protenix-base (v0.5) | 368,15 M | no aplica | AGPL-3.0 | Hugging Face (`oteam/protenix-base`) | Esta ficha; 48 bloques Pairformer, 4 etapas MSA |
| Protenix Base v1.0 (`oteam/protenix`) | 368,58 M | no aplica | AGPL-3.0 | Hugging Face | Version posterior con plantillas estructurales |
| Protenix-v2 | 464,56 M | no aplica | AGPL-3.0 | Requiere repositorio OFoldX local | Pair size de 256, plantillas alineadas |
| Protenix Mini v0.5 | 134,13 M | no aplica | AGPL-3.0 | Hugging Face | 16 bloques Pairformer, 1 etapa MSA, 4 pasadas de tronco |
| Protenix Tiny v0.5 | 109,57 M | no aplica | AGPL-3.0 | Requiere repositorio OFoldX local | 8 bloques Pairformer, la variante mas ligera |
| AlphaFold3 | no disponible | no aplica | no disponible | no disponible | Referencia de la que Protenix es reproduccion; datos no incluidos en la informacion proporcionada |

## Limitaciones y advertencias

- Implementacion no oficial: la model card la escribe el equipo OFoldX, no ByteDance; para resultados de referencia debe consultarse el repositorio original `bytedance/Protenix`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados o servicios en red requiere revisar el cumplimiento legal con detalle.
- Requiere que todos los atomos de entrada tengan elementos y cargas formales conocidos; entradas mal formateadas o incompletas pueden producir fallos o predicciones invalidas.
- La calidad de la prediccion depende de la disponibilidad de MSA y, en las variantes que lo admiten, de plantillas estructurales; sin ellas el rendimiento puede degradarse.
- Riesgo de confianza mal calibrada: las cabezas de confianza son estimaciones del propio modelo y no deben tomarse como garantia absoluta de exactitud estructural.
- No se han publicado datos de sesgo, benchmarks ni evaluaciones independientes en la informacion disponible.
- Las variantes Protenix-v2, Mini, Tiny, Mini ESM y Mini ISM requieren un repositorio OFoldX local convertido desde el checkpoint original; las variantes Mini ESM y Mini ISM requieren ademas el checkpoint ESM2.
- Fecha de creacion del repositorio en Hugging Face: 2026-12-11, con 11 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion aun muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/protenix-base
- Variante por defecto v1.0: https://huggingface.co/oteam/protenix
- Variante con corte de datos posterior: https://huggingface.co/oteam/protenix-20250630
- Variante v0.5: https://huggingface.co/oteam/protenix-v0.5
- Variante con restricciones: https://huggingface.co/oteam/protenix-constraint
- Variante mini con condicionamiento estructural: https://huggingface.co/oteam/protenix-mini-tmpl
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Repositorio oficial de Protenix: https://github.com/bytedance/Protenix
- Paper Protenix (AlphaFold3 reproduction): https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
