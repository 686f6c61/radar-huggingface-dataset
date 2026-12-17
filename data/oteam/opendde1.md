# oteam/opendde1

## Resumen

OpenDDE v1 es un modelo preentrenado para la prediccion de estructura al-atom de proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos. Ha sido desarrollado por el OpenDDE Project de Aureka AI Research y esta distribuido en el Hub por el equipo de OFoldX (oteam), que mantiene una implementacion no oficial del modelo original. El objetivo es resolver el problema del plegado biomolecular y el diseno de farmacos asistido por computacion, un area donde hasta ahora dominaban modelos propietarios como AlphaFold 3.

El modelo combina embeddings de atomos y tokens con un trunk Pairformer condicionado por MSA y reciclado, expansion y refinamiento de tokens estructurales, difusion de coordenadas EDM y cabezas de distograma y confianza. Cuenta con 655,7 millones de parametros (655.955.858 segun los metadatos del Hub), 48 bloques Pairformer, 4 etapas MSA y un tamano de single y pair de 384. Se distribuye bajo licencia AGPL-3.0 en formato safetensors a traves de la libreria `ofoldx`.

Su relevancia actual radica en que ofrece una alternativa abierta a los modelos cerrados de prediccion estructural, con soporte para plantillas estructurales alineadas y prediccion de complejos multimoleculares, lo que facilita la investigacion reproducible en biologia estructural y descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con trunk MSA-conditioned reciclado, refinamiento de tokens estructurales y difusion de coordenadas EDM |
| Parametros totales | 655.955.858 (655,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biomolecular, no linguistico) |
| Licencia | AGPL-3.0-or-later (implementacion OFoldX); checkpoint original Apache 2.0 |
| Formato de pesos | safetensors |
| Bloques Pairformer | 48 |
| Etapas MSA | 4 |
| Single size / Pair size | 384 / 384 |
| Trunk passes | 10 |
| Tamano del repositorio | 2,6 GB |
| Libreria | ofoldx |
| Pipeline | other |

## Arquitectura y entrenamiento

OpenDDE v1 es un predictor de estructura biomolecular al-atom basado en Pairformer. El pipeline integra embeddings de atomos y tokens, un trunk Pairformer condicionado por MSA con reciclado (10 pasadas), expansion y refinamiento de tokens estructurales, difusion de coordenadas EDM y cabezas de distograma y confianza. Predice coordenadas a partir de moleculas de entrada fijas y puede utilizar plantillas estructurales alineadas como apoyo. La configuracion incluye 48 bloques Pairformer, 4 etapas MSA y dimensiones de single y pair de 384.

El entrenamiento se realizo sobre estructuras ponderadas del PDB, predicciones multimero de AlphaFold Database, estructuras Teddymer reproducidas, monomeros de MGnify, entradas de Swiss-Prot, motivos desordenados y estructuras de anticuerpos de SAbDab. Las estructuras ground-truth y las bases de datos de plantillas se filtraron con fecha de corte de septiembre de 2021. Se emplearon objetivos de denoising de coordenadas y de confianza, junto con perdidas smooth lDDT y de complementariedad de forma. El procedimiento consto de un warmup seguido de cuatro etapas que alternan entre datos experimentales, datos destilados y datos especificos de tarea, incrementando el tamano de crop; la etapa final incluyo una rama solo de confianza y una rama de modelo completo con crop mayor. El computo de entrenamiento fue de 400 GPU NVIDIA Ampere durante seis semanas y 64 GPU NVIDIA Hopper durante una semana adicional.

## Capacidades

- Prediccion de estructura al-atom de proteinas.
- Prediccion de estructura de acidos nucleicos (RNA y DNA).
- Prediccion de estructura de moleculas pequenas y sus complejos multimoleculares.
- Uso de plantillas estructurales alineadas para mejorar la prediccion.
- Generacion de multiples muestras de estructura (el resultado contiene estructuras en orden de muestreo).
- Salida de valores de confianza asociados a la prediccion.
- Requiere que los atomos de entrada tengan elementos y cargas formales conocidos.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (modelo biomolecular).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prediccion de estructura de proteinas individuales: el pipeline `ofoldx.pipeline("fold", model="oteam/opendde1")` toma una estructura de entrada en formato CIF y devuelve coordenadas predichas con valores de confianza, util para caracterizar proteinas sin estructura experimental resuelta.
- Modelado de complejos proteina-ligando para descubrimiento de farmacos: al soportar moleculas pequenas y complejos, permite predecir la pose de union de candidatos terapeuticos sobre una diana, acelerando el cribado virtual previo a validacion experimental.
- Prediccion de estructuras de RNA y DNA: util en investigacion de acidos nucleicos, por ejemplo para estudiar riboswitch, aptameros o interacciones proteina-RNA en contextos de biologia molecular.
- Modelado de anticuerpos: el entrenamiento incluye estructuras de SAbDab, lo que lo hace adecuado para predecir estructuras de anticuerpos y complejos anticuerpo-antigeno en pipelines de ingenieria de proteinas.
- Uso de plantillas estructurales en modelado comparativo: cuando existe una estructura homologa conocida, el modelo puede emplear plantillas alineadas para mejorar la precision en regiones conservadas, util en anotacion funcional de proteinas.
- Analisis de motivos desordenados y regiones flexibles: el entrenamiento con motivos desordenados permite abordar regiones que no adoptan una conformacion unica, relevante en estudios de regulacion y senalizacion.
- Integracion en pipelines de investigacion reproducibles: al distribuirse como safetensors bajo AGPL-3.0 y con libreria `ofoldx`, puede incorporarse a flujos de trabajo de laboratorio computacional con control de versiones y resultados auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,6 GB en safetensors, por lo que la inferencia en precision nativa (probablemente fp16/bf16) requiere del orden de 2-4 GB de VRAM, aunque el coste real depende del tamano de la molecula de entrada y del pipeline de difusion.
- GPU recomendadas: no disponibles en la documentacion; por tamano del modelo, GPU consumer de gama alta (RTX 4090, RTX 3090) deberian ser suficientes para inferencia de moleculas de tamano moderado.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con al menos 8-12 GB de VRAM, aunque no hay confirmacion oficial.
- Opciones de despliegue: libreria `ofoldx` (instalable con `pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenDDE v1 | 655,7 M | no disponible | AGPL-3.0 / Apache 2.0 | Hugging Face (oteam/opendde1) | Prediccion al-atom de proteinas, RNA, DNA y moleculas pequenas |
| AlphaFold 3 | no disponible | no disponible | propietaria / restringida | no abierto | Referencia en prediccion de complejos biomoleculares |
| AlphaFold 2 | no disponible | no disponible | abierta con restricciones | GitHub DeepMind | Solo proteinas |
| ESMFold | no disponible | no disponible | MIT (modelo) | Hugging Face / GitHub | Solo proteinas, sin acidos nucleicos ni ligando |

No se dispone de datos comparativos de rendimiento publicados en la informacion proporcionada; la comparativa se limita a alcance y licencia.

## Limitaciones y advertencias

- Es una implementacion no oficial: el equipo de OFoldX escribio la model card, no el equipo autor de OpenDDE v1. Para dudas sobre el modelo o el paper, contactar con los autores originales.
- Corte de datos de septiembre de 2021: las estructuras y plantillas se filtraron a esa fecha, por lo que el modelo no incorpora informacion estructural posterior.
- Requiere elementos y cargas formales conocidos en los atomos de entrada; entradas incompletas o mal anotadas pueden producir resultados invalidos.
- Riesgo de alucinacion estructural: como todo predictor de estructura, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones flexibles o sin homologia.
- Licencia AGPL-3.0-or-later para la implementacion OFoldX: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de derivados; el checkpoint original esta bajo Apache 2.0, pero la implementacion distribuida es AGPL.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni razonamiento conversacional.
- No hay informacion sobre sesgos, idiomas ni cuantizaciones disponibles.
- El pipeline devuelve estructuras en orden de muestreo y valores de confianza; no se documenta un protocolo de seleccion de la mejor estructura.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/opendde1
- Paper: https://arxiv.org/abs/2607.03787
- Repositorio original OpenDDE: https://github.com/aurekaresearch/OpenDDE
- Codigo OFoldX del modelo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/opendde1
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Issues OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
- Licencia original OpenDDE: https://github.com/aurekaresearch/OpenDDE/blob/main/LICENSE
- PDB: https://www.rcsb.org/
