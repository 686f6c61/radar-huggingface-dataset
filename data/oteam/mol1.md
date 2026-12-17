# oteam/mol1

## Resumen

Mol-1 es un modelo de prediccion de estructura biomolecular a nivel de todos los atomos (all-atom) para proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos. El modelo original fue desarrollado por Molence Bio, y la version publicada en este repositorio es una implementacion no oficial distribuida por el equipo OFoldX bajo la libreria `ofoldx`. Combina embeddings de atomos y tokens con un tronco PairMixer y Pairformer condicionado por MSA, difusion de coordenadas EDM y cabezas de distograma y confianza.

Con 576,97 millones de parametros, el checkpoint ocupa 2,3 GB en formato safetensors y esta pensado para ejecutar pipelines de plegado estructural. Su relevancia radica en que cubre simultaneamente proteinas y acidos nucleicos con soporte de plantillas estructurales alineadas, algo poco comun en modelos abiertos de esta categoria. La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PairMixer + Pairformer con difusion de coordenadas EDM |
| Parametros totales | 576.970.113 (576,949 M segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre estructuras y alineaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal biologico, no linguistico) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors |

Especificaciones adicionales de la arquitectura:

| Componente | Valor |
|---|---|
| Bloques PairMixer | 8 |
| Bloques Pairformer | 40 |
| Etapas MSA | 4 |
| Bloques de plantilla | 2 |
| Bloques de confianza | 4 |
| Tamano single | 384 |
| Tamano pair | 448, 320 |
| Pasadas de tronco | 20 |
| Pasos de muestreo | 200 |

## Arquitectura y entrenamiento

Mol-1 combina embeddings de atomos y tokens con un tronco PairMixer y Pairformer condicionado por MSA, seguido de difusion de coordenadas EDM y cabezas de distograma y confianza. Los primeros ocho bloques del tronco actualizan la representacion de pares con anchura 448; los 40 bloques restantes operan con anchura 320, con proyecciones aprendidas entre ambas anchuras. El checkpoint publicado admite plantillas estructurales alineadas.

El entrenamiento se realizo sobre estructuras del PDB liberadas antes del 30 de septiembre de 2021, junto con datos sinteticos curados, con filtrado por calidad y cobertura molecular. Los objetivos de entrenamiento son denoising de coordenadas, distograma y confianza. Durante el entrenamiento se incremento conjuntamente el tamano de recorte estructural y se desplazo la distribucion de iteraciones de reciclado hacia trayectorias mas profundas, lo que permite al modelo aprender de contextos estructurales mayores y de un refinamiento iterativo mas intenso.

## Capacidades

- Prediccion de estructura a nivel de todos los atomos para proteinas, RNA, DNA y moleculas pequenas.
- Prediccion de complejos biomoleculares (proteinas con ligandos, acidos nucleicos, etc.).
- Soporte de alineaciones MSA preparadas para proteinas y RNA mediante el parametro `msa=`.
- Soporte de plantillas estructurales alineadas para proteinas mediante el parametro `templates=`.
- Salida de estructuras predichas en orden de muestreo junto con sus valores de confianza disponibles.
- Generacion de distogramas y estimaciones de confianza como parte del pipeline.
- Requiere que los atomos tengan elementos y cargas formales conocidos.

## Casos de uso

- Prediccion de estructuras de proteinas individuales: el pipeline `ofoldx.pipeline("fold", model="oteam/mol1")` devuelve estructuras plegadas con confianza asociada, util para caracterizar proteinas sin estructura experimental.
- Modelado de complejos proteina-ligando: al aceptar moleculas pequenas con elementos y cargas formales conocidos, permite predecir poses de union en contextos de descubrimiento de farmacos.
- Prediccion de estructuras de RNA y DNA: cubre acidos nucleicos, lo que lo hace adecuado para estudios de plegado de RNA no codificante o estructuras de DNA.
- Refinamiento asistido por plantillas: el soporte de plantillas alineadas permite incorporar estructuras homologas conocidas para mejorar la prediccion en regiones conservadas.
- Analisis de interacciones en complejos biomoleculares: la salida con distogramas y valores de confianza facilita evaluar contactos y regiones de baja certeza.
- Investigacion estructural a gran escala: con 576,97 M de parametros y 2,3 GB de pesos, es viable ejecutar cribados sobre conjuntos de biomoleculas en entornos con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan 2,3 GB en safetensors, por lo que se necesita al menos esa cantidad mas el overhead de activaciones y del proceso de difusion (200 pasos de muestreo).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de pesos (2,3 GB) sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: la unica ruta documentada es la libreria `ofoldx` (`pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/mol1 (Mol-1) | 576,97 M | no disponible | AGPL-3.0-or-later | Hugging Face (implementacion no oficial OFoldX) |
| AlphaFold2 | no disponible | no disponible | no disponible | no disponible |
| ESMFold | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados en la informacion proporcionada; la comparativa se limita a senalar alternativas conocidas de la categoria de prediccion estructural, sin cifras verificables en esta ficha.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que Molence Bio no escribio esta model card y que el repositorio oficial es `molence/Mol-1`.
- Licencia AGPL-3.0-or-later: es una licencia copyleft fuerte que impone obligaciones de distribucion del codigo fuente en caso de uso en red, lo que puede restringir el uso comercial en productos propietarios.
- Datos de entrenamiento limitados al PDB anterior al 30 de septiembre de 2021: estructuras mas recientes no estan cubiertas.
- Requisito de elementos y cargas formales conocidos en los atomos de entrada.
- No hay benchmarks publicados en la informacion disponible, por lo que el rendimiento real no esta verificado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion estructural ni limites de tamano de entrada.
- El modelo no es linguistico; no soporta generacion de texto, codigo ni conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/mol1
- Codigo OFoldX (modelo mol1): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/mol1
- Paper Mol-1: https://github.com/molence/Mol-1/blob/main/assets/report.pdf
- Repositorio oficial Mol-1: https://github.com/molence/Mol-1
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
- PDB: https://www.rcsb.org/
- Issues OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
