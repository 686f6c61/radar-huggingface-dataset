# oteam/oinvfold-ligand

## Resumen

OInvFold-ligand es un modelo de grafos geométricos publicado por oteam (Valhalla Technology) que forma parte del marco ODesign, presentado en el informe técnico "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304). Su tarea concreta es la asignación provisional de elementos atómicos a ligandos a partir de coordenadas fijas: dado un conjunto de coordenadas de ligandos (por ejemplo, un CIF con átomos posicionados pero sin identidad química resuelta), el modelo predice el elemento químico de cada átomo junto con su probabilidad.

A diferencia de las variantes de polymer (proteína, ADN y ARN), que son decodificadores autorregresivos de secuencia, la variante de ligando realiza una predicción no autorregresiva y paralela de elementos y propiedades químicas. El modelo tiene 6.429 millones de parámetros (6,444,630 según los metadatos del Hub) con tamaño oculto de 128, 12 bloques de encoder, 4 cabezas de atención, 32 átomos virtuales y 37 clases de salida. Con tan solo 0,201 GFLOPs y 0,100 GMACs por forward en la arquitectura por defecto, es un modelo muy ligero pensado para integrarse en pipelines de diseño biomolecular, no para generación de texto.

Su relevancia actual radica en que cubre una etapa poco atendida del flujo de diseño de fármacos asistido por IA: la asignación de identidad química a densidades o coordenadas sin resolver completamente el grafo molecular. La licencia AGPL-3.0 y su publicación reciente (diciembre de 2026) lo hacen relevante para investigadores que necesiten una pieza abierta y reproducible dentro de un pipeline de diseño de ligandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo geométrico SE(3)-equivariante con message passing, 12 bloques de encoder, 4 cabezas de atención, 32 átomos virtuales, tamaño oculto 128 |
| Parametros totales | 6,429 M (6.444.630 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplicable (modelo biológico, no de lenguaje); el campo de idiomas del Hub figura como no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

OInvFold convierte coordenadas cartesianas globales en marcos de coordenadas locales específicos de cada modalidad y los procesa con una red neuronal de grafos SE(3)-equivariante compartida, combinada con marcos globales virtuales derivados de PCA. Para polímeros la decodificación es autorregresiva (secuencia de proteína, ADN o ARN); para ligandos la predicción de elementos y propiedades químicas es no autorregresiva y paralela, con 37 clases de salida liberadas. Las variantes de polymer y ligando usan grafos separados con message passing geométrico.

El informe técnico de ODesign describe el corpus de entrenamiento general del marco (estructuras cristalinas del PDB determinadas experimentalmente y estructuras destiladas de AlphaFold2/OpenFold), pero no detalla por separado los conjuntos de datos usados para entrenar OInvFold. El modelo card indica explícitamente que el procedimiento de entrenamiento (incluyendo si hubo RLHF, DPO o alguna técnica de refinamiento posterior) no se reporta en el paper. Tampoco se publican datos de benchmarks en la información disponible.

## Capacidades

- Asignación provisional de elementos atómicos a ligandos desde coordenadas fijas, con probabilidades por átomo.
- Predicción paralela no autorregresiva de propiedades químicas asociadas a los elementos predichos.
- Conservación de identificadores de átomo y coordenadas originales en la salida, lo que permite reconstruir la asignación sobre la estructura de entrada.
- Soporte para coordenadas provisionales mediante `slot_ids` definidos por el usuario cuando los átomos aún no pertenecen a un grafo molecular canónico.
- El componente polymer del marco OInvFold (variantes separadas) cubre diseño inverso de proteínas, ADN y ARN con decodificación greedy o beam search; la variante de ligando, en cambio, no usa beam search.
- No dispone de capacidades de lenguaje natural, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Etapa de asignación en pipelines de diseño de fármacos: tras generar o refinar coordenadas de un ligando candidato, OInvFold-ligand asigna elementos atómicos y devuelve probabilidades, permitiendo al pipeline filtrar asignaciones con baja confianza antes de calcular propiedades o pasar a docking.
- Reconstrucción provisional de ligandos a partir de mapas de densidad o coordenadas sin identidad química: el modelo recibe un CIF con átomos posicionados y produce una anotación provisional de elementos, útil en modelos preliminares donde aún no se ha resuelto el grafo completo.
- Integración en el marco ODesign: al ser el módulo de inverse-folding de ligandos del world model ODesign, se usa junto a las variantes polymer (protein, dna, rna) para diseñar interacciones biomoleculares de forma conjunta.
- Investigación en métodos de inverse folding: por su tamaño reducido (6,429 M parámetros, 0,201 GFLOPs por forward), es adecuado como baseline o componente en experimentos académicos comparables con modelos de grafos geométricos.
- Prototipado rápido en entornos con recursos limitados: la huella de cómputo es lo bastante pequeña para ejecutar cientos de asignaciones en una GPU de consumo, lo que facilita iteraciones de búsqueda y benchmarking internos.
- Anotación de conjuntos de datos estructurales: aplicar el modelo sobre lotes de estructuras con coordenadas pero sin etiquetas de elemento puede servir para preetiquetar ligandos en datasets biomoleculares, siempre tratando la salida como provisional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente, pero con 6,429 M parámetros en safetensors fp32 el peso ronda los 26 MB, y el forward es de 0,201 GFLOPs / 0,100 GMACs en la arquitectura por defecto, por lo que cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: no se especifican; por tamaño y cómputo, cualquier GPU consumer (RTX 3060 o superior) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; no requiere cuantización.
- Opciones de despliegue: la librería oficial `ofoldx` (`pip install ofoldx`), que expone `ofoldx.pipeline("design", model="oteam/oinvfold-ligand")`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; los FLOPs/MACs publicados corresponden a una única pasada forward sobre la entrada sintética pequeña del ejemplo de API, medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con modelos comparables (otras herramientas de asignación provisional de ligandos o inverse folding de ligandos). A nivel estructural, las alternativas dentro del mismo marco son las otras variantes de OInvFold:

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/oinvfold-ligand | 6,429 M | Grafo SE(3), 12 bloques, 37 clases | no aplicable | AGPL-3.0 | Hugging Face (oteam/oinvfold-ligand) |
| oteam/oinvfold-protein | 8,374 M | Grafo SE(3), 12 bloques, 25 clases | no aplicable | no disponible en esta ficha | Hugging Face (oteam/oinvfold-protein) |
| oteam/oinvfold-dna | no disponible | Grafo SE(3) | no aplicable | no disponible en esta ficha | Hugging Face (oteam/oinvfold-dna) |
| oteam/oinvfold-rna | no disponible | Grafo SE(3) | no aplicable | no disponible en esta ficha | Hugging Face (oteam/oinvfold-rna) |

Comparación con modelos externos de la misma tarea: no disponible.

## Limitaciones y advertencias

- La salida es una asignación provisional: la topología de enlaces, la carga formal y la identidad de componente canónica quedan sin resolver, por lo que no debe tratarse como un ligando químicamente completo.
- Sesgos conocidos: el modelo card no documenta sesgos; los datos de entrenamiento del marco provienen de estructuras PDB y destilaciones AlphaFold2/OpenFold, lo que puede sesgar la cobertura hacia ligandos bien representados en esas fuentes.
- Riesgo de alucinación: las predicciones de elementos y propiedades pueden ser incorrectas o incompletas; el modelo devuelve probabilidades por átomo que deberían usarse para filtrar resultados de baja confianza.
- Limitaciones de contexto o idioma: no aplican en el sentido lingüístico; el parámetro de contexto no está definido en el modelo card. El alcance está acotado a ligandos y coordenadas moleculares.
- Restricciones de licencia: AGPL-3.0, una licencia copyleft fuerte; el uso comercial está permitido, pero si se integra en un servicio en red hay que cumplir con las obligaciones de liberación del código fuente derivado. Verificar el cumplimiento antes de llevarlo a producción propietaria.
- Caveat importante para producción: el modelo depende de la librería `ofoldx` para funcionar; la model card no detalla los datasets específicos de entrenamiento ni el procedimiento (RLHF/DPO), y no se publican benchmarks que permitan fijar expectativas de precisión. El número de descargas (31) y de likes (0) en el Hub indica una adopción muy temprana.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/oteam/oinvfold-ligand
- Variantes relacionadas: https://huggingface.co/oteam/oinvfold-protein , https://huggingface.co/oteam/oinvfold-dna , https://huggingface.co/oteam/oinvfold-rna
- Papel (arXiv 2510.22304): https://arxiv.org/abs/2510.22304
- Repositorio oficial ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/oinvfold
- Librería ofoldx: https://ofoldx.valtech.ai/
