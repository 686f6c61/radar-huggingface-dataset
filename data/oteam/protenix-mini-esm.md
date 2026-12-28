# oteam/protenix-mini-esm

## Resumen

Protenix-mini-esm es una variante compacta del modelo Protenix de prediccion de estructura biomolecular a nivel atomico, desarrollada originalmente por el equipo ByteDance AML AI4Science y reimplementada de forma no oficial por el proyecto OFoldX (oteam). Predice la estructura tridimensional de proteinas, acidos nucleicos (ADN y ARN), moleculas pequenas y sus complejos, siguiendo el enfoque de AlphaFold3.

Esta variante concreta combina la arquitectura mini v0.5 (16 bloques Pairformer, 1 etapa de MSA, 4 pasadas de trunk) con un codificador ESM2 congelado, lo que eleva el total a 2.968 millones de parametros, de los cuales la mayor parte corresponden al codificador ESM2. El modelo esta disenado para reducir coste computacional manteniendo capacidad de prediccion estructural, y es relevante porque ofrece una alternativa abierta (licencia AGPL-3.0) a AlphaFold3 para investigacion en biologia estructural.

El repositorio ocupa 6,2 GB y los pesos se distribuyen en formato safetensors bajo la libreria ofoldx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con trunk condicionado por MSA, difusion de coordenadas EDM y cabezas de distograma y confianza; codificador ESM2 congelado |
| Parametros totales | 2.968.029.323 (2.968 M, incluye el codificador ESM2 congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de estructura, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Bloques Pairformer | 16 |
| Etapas MSA | 1 |
| Single size / Pair size | 384 / 128 |
| Trunk passes | 4 |
| Pipeline | other |
| Libreria | ofoldx |
| Tamano del repo | 6,2 GB |

## Arquitectura y entrenamiento

Protenix combina embeddings de atomos y tokens con un trunk Pairformer condicionado por MSA y reciclado, difusion de coordenadas EDM y cabezas de distograma y confianza. La variante mini reduce el numero de bloques Pairformer de 48 a 16, las etapas de MSA de 4 a 1 y las pasadas de trunk de 10 a 4 respecto al modelo base v0.5. La variante mini-esm anade un codificador ESM2 congelado, lo que incrementa el numero de parametros de 134 M (mini v0.5) a 2.968 M sin aumentar los bloques del trunk.

El modelo original se describe en el articulo de Protenix (ByteDance AML AI4Science Team), que reproduce AlphaFold3 de forma abierta. La variante mini se detalla en el articulo Protenix-Mini (arXiv:2507.11839), que introduce arquitectura compacta, difusion de pocos pasos y pLM conmutable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que no es un modelo de lenguaje. Esta implementacion es no oficial y ha sido empaquetada por el equipo OFoldX.

## Capacidades

- Prediccion de estructura tridimensional a nivel atomico de proteinas.
- Prediccion de estructura de acidos nucleicos (ADN y ARN).
- Prediccion de estructura de moleculas pequenas.
- Prediccion de complejos biomoleculares (proteinas con ligandos, acidos nucleicos y moleculas pequenas).
- Cabezas de distograma y de confianza para estimar la calidad de la prediccion.
- Soporte de plantillas estructurales alineadas en las versiones v1.0 y v2 (no confirmado para la variante mini-esm).
- Condicionamiento por codificador ESM2 congelado para aprovechar representaciones de lenguaje de proteinas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes conversacionales.

## Casos de uso

- Prediccion de estructura de proteinas individuales: el modelo genera coordenadas atomicas a partir de la secuencia, util para analisis estructural en investigacion basica cuando no se dispone de estructura experimental.
- Modelado de complejos proteina-ligando: permite predecir la pose de moleculas pequenas en el bolsillo de union, relevante en cribado virtual y diseno de farmacos.
- Prediccion de estructuras de ARN y ADN: aplicable al estudio de interacciones acido nucleico-proteina y a la caracterizacion de motivos estructurales.
- Analisis de variantes y mutagenesis: al incorporar el codificador ESM2, puede emplearse para evaluar el impacto estructural de mutaciones comparando predicciones.
- Priorizacion en pipelines de biologia estructural: su tamano reducido frente al modelo base (16 bloques Pairformer, 4 pasadas de trunk) lo hace adecuado para ejecuciones de alto rendimiento en entornos con recursos limitados.
- Generacion de estructuras candidatas para diseno de proteinas: las predicciones pueden alimentar pipelines de diseno computacional como filtro inicial de plausibilidad estructural.
- Docencia y prototipado en bioinformatica: al ser codigo abierto bajo AGPL-3.0, permite reproducir el flujo de AlphaFold3 en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,2 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria mas el espacio de trabajo para el trunk Pairformer y la difusion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del modelo se espera que requiera GPU con al menos 16-24 GB de VRAM, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: libreria ofoldx (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El modelo base v0.5 reporta 2.615 GFLOPs y 1.304 GMACs por pasada en una entrada sintetica pequena; no hay datos equivalentes para la variante mini-esm.

## Comparativa con modelos similares

| Modelo | Parametros | Bloques Pairformer | Licencia | Disponibilidad |
|---|---|---|---|---|
| Protenix-mini-esm (este) | 2.968 M (incluye ESM2) | 16 | AGPL-3.0 | Hugging Face (oteam) |
| Protenix-mini v0.5 | 134 M | 16 | AGPL-3.0 | Hugging Face (oteam) |
| Protenix base v0.5 | 368 M | 48 | AGPL-3.0 | Hugging Face (oteam) |
| Protenix-v2 | 465 M | 48 | Propietaria (pesos no abiertos) | No redistribuido por OFoldX |

La variante mini-esm multiplica por aproximadamente 22 los parametros de mini v0.5 debido al codificador ESM2 congelado, pero mantiene la misma arquitectura de trunk compacta. Frente al modelo base v0.5 reduce bloques Pairformer de 48 a 16 y pasadas de trunk de 10 a 4. No se dispone de comparativas de rendimiento (precision estructural) en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de ByteDance no escribio esta ficha y que se trata de una reimplementacion de OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de obras derivadas; conviene revisar su compatibilidad con el caso de uso previsto.
- Los pesos de Protenix-v2 son propietarios y no se redistribuyen; esta variante mini-esm no esta afectada por esa restriccion, pero las variantes v2 si.
- Riesgo de predicciones imprecisas en regiones desordenadas, complejos grandes o interacciones transitorias, comun en modelos de prediccion estructural; no hay datos de calibracion publicados para esta variante.
- La variante mini reduce capacidad respecto al modelo base (menos bloques y pasadas), por lo que se espera menor precision en casos dificiles; no hay benchmarks que cuantifiquen la diferencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, traduccion ni tareas conversacionales.
- La documentacion no detalla requisitos de hardware ni cuantizaciones soportadas, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/protenix-mini-esm
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Repositorio oficial Protenix: https://github.com/bytedance/Protenix
- Articulo Protenix: https://doi.org/10.1101/2025.01.08.631967
- Articulo Protenix-Mini: https://arxiv.org/abs/2507.11839
- Articulo Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Articulo Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
- Variante base: https://huggingface.co/oteam/protenix
- Variante mini: https://huggingface.co/oteam/protenix-mini
- Variante tiny: https://huggingface.co/oteam/protenix-tiny
