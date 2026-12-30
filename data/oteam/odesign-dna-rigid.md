# oteam/odesign-dna-rigid

## Resumen

ODesign es un modelo de difusion atomica completa (all-atom) para el diseno de interacciones biomoleculares, desarrollado por Valhalla Technology y liberado de forma oficial bajo el identificador oteam/odesign-dna-rigid en Hugging Face. Su proposito es generar coordenadas de moleculeas (proteinas, acidos nucleicos o ligandos) en el contexto de un receptor, y posteriormente asignar secuencias o elementos quimicos mediante modelos de inverse folding. En esta variante concreta, el modelo genera acidos nucleicos (ADN) manteniendo el receptor en una conformacion rigida.

La relevancia de esta publicacion radica en que se trata de la release oficial de un sistema descrito en el paper "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304), que propone un enfoque unificado de diseno biomolecular mediante difusion de coordenadas seguida de asignacion de secuencia o elemento. El modelo cuenta con 355,717 millones de parametros en su modulo de generacion de coordenadas, con una arquitectura que combina bloques Pairformer, etapas de MSA y bloques denoiser de tokens y atomos.

Esta variante concreta (dna-rigid) comparte los pesos del backbone de generacion con las variantes de acidos nucleicos, y utiliza el modelo OInvFold para la asignacion de secuencias de ADN, a diferencia de la ruta de ARN que emplea gRNAde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de coordenadas all-atom con Pairformer, MSA stages, token denoiser y atom encoder/decoder |
| Parametros totales | 355,717 M (solo modulo de generacion de coordenadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Single Size | 384 |
| Pair Size | 128 |
| Pairformer Blocks | 48 |
| MSA Stages | 4 |
| Token Denoiser Blocks | 24 |
| Atom Encoder Blocks | 3 |
| Atom Decoder Blocks | 3 |
| FLOPs (G) | 1.034 (estimacion single-forward, input sintetico) |
| MACs (G) | 0.516 |

## Arquitectura y entrenamiento

ODesign emplea un modelo de difusion all-atom para el diseno de interacciones biomoleculares. La arquitectura combina bloques Pairformer (48 bloques), etapas de procesamiento de MSA (4 etapas), un token denoiser de 24 bloques y un encoder/decoder de atomos de 3 bloques cada uno. El modelo genera coordenadas atomicas mediante difusion y, posteriormente, asigna secuencias o elementos quimicos mediante modelos de inverse folding especializados segun la ruta: ProteinMPNN (sin contexto de ligando) o LigandMPNN (con contexto de ligando) para proteinas, OInvFold para ADN, gRNAde para ARN y OInvFold para ligandos en la ruta provisional.

El entrenamiento se describe en el paper arXiv:2510.22304, aunque la model card no proporciona detalles especificos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es el enfoque de "world model" unificado para diseno biomolecular, que permite generar estructuras en el contexto de un receptor rigido o flexible segun la variante. Los pesos de generacion de coordenadas son compartidos entre las variantes de acidos nucleicos (ADN y ARN), diferenciandose unicamente en el pipeline de asignacion de secuencia.

## Capacidades

- Generacion de coordenadas atomicas para estructuras de acidos nucleicos (ADN) en el contexto de un receptor.
- Diseno de interacciones biomoleculares mediante difusion seguida de asignacion de secuencia.
- Asignacion de secuencias de ADN mediante el modelo OInvFold.
- Soporte de contexto de receptor rigido (conformacion fija durante la generacion).
- Diseno de novo: generacion de estructuras sin seleccion previa de posiciones (se generan todas las posiciones del tipo de monomero de la ruta).
- Diseno dirigido: seleccion de posiciones especificas mediante PositionSelection.
- Generacion de multiples backbones y secuencias por ejecucion (parametros num_backbones y num_sequences).
- Integracion con el ecosistema ofoldx para pipelines de diseno biomolecular.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Diseno de aptameros de ADN: el modelo puede generar estructuras de acidos nucleicos en el contexto de una proteina diana, manteniendo el receptor rigido, para posteriormente asignar secuencias mediante OInvFold. Es adecuado porque permite explorar el espacio conformacional de interacciones proteina-ADN de forma controlada y reproducible (con semilla).
- Diseno de sondas de ADN para biosensores: en un pipeline de diseno, se puede fijar la estructura del receptor (por ejemplo, una enzima o nanoporo) y generar candidatos de ADN que se unan a el, aprovechando la capacidad de generar multiples backbones y secuencias por ejecucion para cribar variantes.
- Ingenieria de interfaces de acidos nucleicos: el modelo permite disenar regiones de ADN que se integren en complejos proteina-ADN existentes, con el receptor fijo para preservar la funcionalidad biologica del complejo.
- Generacion de candidatos para terapia genica basada en ADN: se pueden disenar estructuras de ADN que interactuen con factores de transcripcion o proteinas reguladoras, usando la seleccion de posiciones para delimitar la region de diseno.
- Validacion de hipotesis de unio proteina-ADN: el modelo permite generar estructuras candidatas de ADN en el contexto de un receptor rigido, que luego pueden evaluarse mediante metodos de docking o simulacion molecular para priorizar experimentos.
- Diseno de ADN en el contexto de complejos multimoleculares: al soportar contexto rigido, se puede mantener la conformacion de un receptor complejo (por ejemplo, una proteina con cofactor) y disenar el acido nucleico que se une a una region especifica.
- Pipeline de diseno de novo de ADN: mediante el suministro de una PolymerSequence con residuos desconocidos, se pueden generar estructuras de ADN sin necesidad de una plantilla estructural previa, adecuado para exploracion de nuevo espacio conformacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo tiene 355,717 M de parametros en el modulo de generacion de coordenadas. En precision FP16, la estimacion teorica es de aproximadamente 711 GB solo para los pesos, lo que excede la capacidad de cualquier GPU individual; se requiere ejecucion distribuida o cuantizacion agresiva.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano del modelo, se necesitarian configuraciones multi-GPU de alta gama (por ejemplo, multiples A100 o H100), aunque no se especifican requisitos exactos.
- Cabe en consumer GPU: no, el tamano del modelo (355,717 M de parametros) impide su ejecucion en GPUs de consumo como RTX 4090 (24 GB) sin cuantizacion extrema o offloading.
- Opciones de despliegue: la libreria ofoldx (instalable via pip). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros frameworks de inferencia estandar.
- Latencia y throughput estimados: no disponible. Solo se proporcionan estimaciones de FLOPs (1.034 G) y MACs (0.516 G) para un forward single sobre un input sintetico, sin datos de latencia real.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (diseno de acidos nucleicos con difusion all-atom en contexto de receptor rigido) ni datos de rendimiento para establecer una comparacion.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial del modelo esta sujeto a las condiciones de esta licencia copyleft, que exige la redistribucion del codigo fuente de las obras derivadas bajo la misma licencia. Esto puede ser restrictivo para integracion en productos propietarios.
- Sesgos conocidos: no se documentan sesgos especificos en la model card, pero al tratarse de un modelo entrenado con datos estructurales, puede heredar sesgos de las bases de datos PDB utilizadas.
- Riesgo de alucinacion: en el contexto de estructuras biomoleculares, el modelo puede generar conformaciones fisicamente plausibles pero no validas biologicamente o energeticamente inestables; se recomienda validacion experimental o mediante simulacion.
- Limitaciones de contexto o idioma: no aplica (modelo biologico). La ventana de contexto estructural no se especifica.
- Restricciones de licencia para uso comercial: AGPL-3.0 implica obligaciones de copyleft; verificar compatibilidad con el caso de uso previsto.
- Caveat importante para produccion: esta variante concreta (dna-rigid) comparte pesos de backbone con la variante de ARN y utiliza OInvFold para la asignacion de secuencia; la calidad de las secuencias generadas depende del modelo de inverse folding. Ademas, el modelo se encuentra en fase de release oficial pero con pocas descargas (28) y sin likes, lo que sugiere que su validacion por la comunidad es limitada.
- El pipeline de diseno de ligandos (variante provisional) tiene limitaciones adicionales: los enlaces, cargas formales e identidades de componentes quimicos no estan determinados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/odesign-dna-rigid
- Paper: https://arxiv.org/abs/2510.22304
- Repositorio oficial: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Codigo ofoldx: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Guia de quimica: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Variante protein-flex: https://huggingface.co/oteam/odesign-protein-flex
- Variante protein-rigid: https://huggingface.co/oteam/odesign-protein-rigid
- Variante rna-rigid: https://huggingface.co/oteam/odesign-rna-rigid
- Variante ligand-rigid: https://huggingface.co/oteam/odesign-ligand-rigid
