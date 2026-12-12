# oteam/oinvfold-ligand

## Resumen

OInvFold-ligand es un modelo de asignación provisional de elementos atómicos para ligandos, desarrollado por el equipo Valhalla (OTeam) como parte del proyecto OFoldX. A diferencia de los modelos de lenguaje convencionales, se trata de un modelo de grafos geométricos entrenado para predecir la identidad química de los átomos de un ligando a partir de sus coordenadas 3D fijas, sin resolver la topología de enlaces ni las cargas formales. Forma parte de una familia de cuatro variantes (proteína, ADN, ARN y ligando) descritas en el artículo "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304).

El modelo resuelve un problema concreto en el diseño computacional de biomoléculas: cuando se dispone de una nube de coordenadas atómicas sin anotación química, es necesario inferir qué elemento corresponde a cada posición para poder continuar con el pipeline de diseño. OInvFold-ligand aborda esta tarea mediante un codificador de grafos con paso de mensajes geométricos de 12 bloques, tamaño oculto 128 y 4 cabezas de atención, con 32 átomos virtuales y 37 clases de salida.

Con 6.429 millones de parámetros (6.444.630 según los pesos en safetensors), es un modelo compacto orientado a inferencia científica. Su relevancia radica en que forma parte de un marco más amplio (ODesign) que aspira a modelar interacciones biomoleculares de forma integral, y en que su liberación como pesos abiertos bajo licencia AGPL-3.0 permite integrarlo en flujos de diseño de fármacos y biología estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de grafo geométrico con paso de mensajes (geometric graph model), 12 bloques de encoder, tamaño oculto 128, 4 cabezas de atención, 32 átomos virtuales |
| Parametros totales | 6.429 M (6.444.630 según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada basada en coordenadas atómicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo científico, sin procesamiento de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Clases de salida | 37 (elementos atómicos de ligando) |
| Librería | ofoldx |
| Pipeline | other (asignación de elementos atómicos) |

## Arquitectura y entrenamiento

OInvFold-ligand es un modelo de grafos geométricos que opera sobre la estructura tridimensional de un ligando. El codificador consta de 12 bloques con tamaño oculto 128 y 4 cabezas de atención, e incorpora 32 átomos virtuales que actúan como nodos auxiliares en el grafo. La decodificación para ligandos es paralela: se predicen simultáneamente los tipos de átomo (37 clases de elementos) para cada posición, a diferencia de la decodificación autorregresiva que emplean las variantes de polímero (proteína, ADN, ARN).

El entrenamiento se enmarca en el marco ODesign descrito en el artículo arXiv:2510.22304. La model card indica que ODesign utiliza estructuras experimentales del PDB y estructuras predichas, pero no especifica por separado los conjuntos de datos empleados para entrenar OInvFold, ni reporta un calendario de entrenamiento independiente. No se documentan detalles sobre RLHF, DPO ni composición exacta del dataset para esta variante concreta. La innovación principal es el uso de paso de mensajes geométricos condicionado por coordenadas fijas para recuperar identidades químicas, un enfoque de "inverse folding" extendido a ligandos.

## Capacidades

- Asignación provisional de elementos atómicos a ligandos a partir de coordenadas 3D fijas, con 37 clases de elementos posibles.
- Predicción paralela de tipos de átomo (no autorregresiva) para ligandos.
- Conservación de identificadores de átomo y coordenadas originales en la salida, junto con las probabilidades predichas por elemento.
- Soporte para coordenadas provisionales y `slot_ids` definidos por el usuario cuando los átomos aún no pertenecen a un grafo molecular canónico.
- Salida con elementos predichos y probabilidades; la topología de enlaces, las cargas formales y la identidad de componente canónica quedan sin resolver (asignación provisional).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales.

## Casos de uso

- Anotación de ligandos en estructuras cristalográficas: dado un archivo CIF con coordenadas de un ligando sin anotación elemental, el modelo asigna los elementos a cada átomo, facilitando la interpretación de densidad electrónica en biología estructural.
- Preprocesamiento en pipelines de diseño de fármacos: cuando un módulo generativo produce coordenadas de ligando sin química asociada, OInvFold-ligand infiere los elementos antes de pasar a etapas de docking o scoring.
- Reconstrucción de química en estructuras predichas: en flujos que parten de estructuras generadas por modelos de plegamiento o difusión, el modelo recupera la identidad elemental de ligandos para su posterior validación.
- Curación de datasets de biología estructural: permite enriquecer conjuntos de coordenadas con etiquetas elementales provisionales antes de la anotación manual o de herramientas de percepción de enlaces.
- Diseño de ligandos guiado por estructura: en combinación con las variantes de polímero de OInvFold, permite abordar el diseño conjunto de proteína y ligando dentro del marco ODesign.
- Investigación en inverse folding extendido: sirve como componente para estudiar la relación entre geometría molecular e identidad química, y como línea base en experimentos académicos sobre asignación de elementos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 6.429 M de parámetros, los pesos en precisión completa (fp32) ocupan aproximadamente 26 MB; en fp16, unos 13 MB. La memoria adicional depende del tamaño del grafo de entrada y del número de átomos virtuales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se puede ejecutar en CPU para estructuras pequeñas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 o superior, e incluso en GPUs integradas para ligandos pequeños).
- Opciones de despliegue: la librería oficial `ofoldx` (pip install ofoldx) con su pipeline `design`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oinvfold-ligand (este) | 6.429 M | no aplica | Asignación de elementos de ligando | AGPL-3.0 | Hugging Face |
| oinvfold-protein | 8.374 M | no aplica | Inverse folding de proteína | AGPL-3.0 | Hugging Face |
| oinvfold-dna | no disponible | no aplica | Inverse folding de ADN | AGPL-3.0 | Hugging Face |
| oinvfold-rna | no disponible | no aplica | Inverse folding de ARN | AGPL-3.0 | Hugging Face |

No se dispone de información sobre modelos externos comparables de asignación de elementos de ligando en la documentación proporcionada.

## Limitaciones y advertencias

- La salida es una asignación provisional: no resuelve la topología de enlaces, las cargas formales ni la identidad de componente canónica, por lo que no sustituye a una percepción química completa.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-step, y no tiene capacidades multilingües.
- La model card no especifica los datos de entrenamiento de esta variante ni reporta métricas de rendimiento, lo que dificulta evaluar su precisión real.
- Riesgo de asignación errónea de elementos en geometrías ambiguas o poco representadas en el entrenamiento; se recomienda validación con herramientas de química computacional.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial que implique distribución o servicio en red del software derivado requiere liberar el código bajo la misma licencia.
- Dependencia de la librería `ofoldx` y de su API de pipelines; cambios en la librería pueden afectar a la reproducibilidad.
- Modelo con muy pocas descargas (16) y sin likes, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/oinvfold-ligand
- Variante proteína: https://huggingface.co/oteam/oinvfold-protein
- Variante ADN: https://huggingface.co/oteam/oinvfold-dna
- Variante ARN: https://huggingface.co/oteam/oinvfold-rna
- Paper: https://arxiv.org/abs/2510.22304
- Código del modelo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/oinvfold
- Repositorio original ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Librería ofoldx: https://ofoldx.valtech.ai/
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- Issues: https://github.com/OTeam-AI4S/OFoldX/issues
