# oteam/odesign-protein-flex

## Resumen

ODesign es un modelo de difusion atomica completa (all-atom diffusion) disenado para el diseno de interacciones biomoleculares: genera coordenadas de proteinas, acidos nucleicos y ligandos en el contexto de un receptor, y despues asigna secuencias o elementos mediante modelos de inverse folding. Lo desarrolla el Valhalla Team en colaboracion con el Institute for AI Molecular Design, y se publica bajo el paraguas de la libreria `ofoldx`. La variante cubierta en esta ficha, `oteam/odesign-protein-flex`, genera esqueletos proteicos (protein backbones) con contexto de receptor flexible, es decir, el receptor puede moverse durante la generacion.

El modelo resuelve un problema central en biologia computacional: disenar moleculas que interactuen de forma especifica con un receptor dado, ya sea para ingenieria de proteinas, diseno de anticuerpos o diseno de acidos nucleicos. La arquitectura combina un denoiser de tokens con un encoder y decoder de atomos, y el pipeline completo empareja la generacion de coordenadas con el asignador de secuencias adecuado (ProteinMPNN sin contexto de ligando, LigandMPNN cuando hay ligando, OInvFold para DNA o gRNAde para RNA).

Es relevante ahora porque forma parte de una familia de modelos de "world model" para diseno biomolecular presentada en el paper arXiv:2510.22304, con variantes rigidas y flexibles para proteinas, DNA, RNA y ligandos, y porque separa explicitamente la generacion de estructura de la asignacion de secuencia, lo que permite reutilizar el componente de backbone de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion atomica completa (all-atom coordinate diffusion) con denoiser de tokens, encoder y decoder de atomos, Pairformer y stages de MSA |
| Parametros totales | 355,717 millones (355.717 M) para el modelo de generacion de coordenadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de texto; opera sobre estructuras biomoleculares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de biologia estructural, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Detalles adicionales de la arquitectura declarados en la model card: Single Size 384, Pair Size 128, 48 bloques Pairformer, 4 stages de MSA, 24 bloques de token denoiser, 3 bloques de atom encoder y 3 bloques de atom decoder.

## Arquitectura y entrenamiento

ODesign emplea un modelo de difusion atomica completa para el diseno de interacciones biomoleculares. La generacion de coordenadas se realiza mediante difusion sobre atomos, con un denoiser de tokens condicionado por un Pairformer y stages de MSA, mas un encoder y un decoder de atomos que proyectan entre la representacion de tokens y las coordenadas atomicas. El modelo se entrena con objetivos de denoising de coordenadas y objetivos auxiliares de reconstruccion de enlaces y distancias.

Tras la generacion de coordenadas, la asignacion de secuencia o elemento se delega a modelos de inverse folding: ProteinMPNN sin contexto de ligando para rutas proteicas sin ligando, LigandMPNN cuando hay ligando, OInvFold para DNA y RNA (la ruta RNA usa gRNAde), y OInvFold-ligando para la ruta provisional de ligandos. El entrenamiento se realizo sobre estructuras cristalinas del PDB publicadas antes del 30 de septiembre de 2021. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La innovacion destacable es la separacion entre generacion de estructura y asignacion de secuencia, junto con la distincion entre contexto de receptor rigido y flexible: en la variante `protein-flex` el receptor puede moverse, mientras que en las variantes `rigid` permanece fijo.

## Capacidades

- Generacion de esqueletos proteicos (protein backbone generation) con contexto de receptor flexible.
- Diseno condicionado a un complejo receptor-ligando o receptor-proteina, con seleccion de posiciones a disenar (`PositionSelection`).
- Generacion de novo mediante `PolymerSequence` con residuos desconocidos.
- Asignacion de secuencia mediante ProteinMPNN o LigandMPNN segun el contexto.
- Generacion de coordenadas de acidos nucleicos (variantes DNA y RNA con contexto rigido).
- Generacion provisional de ligandos con coordenadas ordenadas, elementos predichos, probabilidades por atomo y logits de enlace por pares.
- Salida de candidatos con `Structure` canonica y scores nombrados del inverse folder.
- Uso del componente de backbone de forma independiente para generacion de coordenadas.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni capacidades multilingues.

## Casos de uso

- Diseno de proteinas de union a un receptor terapeutico: dado un complejo en formato `.cif`, se seleccionan las posiciones del receptor y se generan varios backbones y secuencias candidatas con `num_backbones` y `num_sequences`, aprovechando que el contexto flexible permite acomodar la interfaz.
- Ingenieria de anticuerpos: se fija la region constante del receptor y se disena la region variable con contexto flexible para explorar conformaciones de la interfaz de union.
- Diseno de novo de proteinas: se parte de una `PolymerSequence` con residuos desconocidos y se generan esqueletos y secuencias sin estructura de partida.
- Diseno de acidos nucleicos (DNA o RNA) que interactuen con una proteina: usando las variantes `odesign-dna-rigid` o `odesign-rna-rigid` con contexto rigido y asignacion via OInvFold o gRNAde.
- Diseno provisional de ligandos en una cavidad: con `odesign-ligand-rigid` se generan coordenadas atomicas y elementos predichos en un bolsillo definido (`generated_atoms`), utiles como punto de partida para quimica posterior.
- Filtrado y priorizacion de candidatos: los scores del inverse folder y las probabilidades por atomo permiten ordenar candidatos antes de validacion experimental.
- Reutilizacion del backbone para otras tareas: el componente de generacion de coordenadas puede ejecutarse de forma independiente en pipelines de staged execution.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1.4 GB, lo que sugiere pesos en precision reducida o bf16/fp16; el modelo declara 355.717 M de parametros, por lo que la VRAM necesaria para inferencia en bf16 se situa en el orden de cientos de GB, no disponible con precision en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card; por tamano, el despliegue realista requeriria GPUs de centro de datos (A100/H100 de 80 GB o superiores, potencialmente en configuracion multi-GPU).
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en precision completa segun el recuento de parametros declarado.
- Opciones de despliegue: la libreria oficial `ofoldx` (`pip install ofoldx`), con pipelines `ofoldx.pipeline("design", model="oteam/odesign-protein-flex")` y componentes `ODesignOInvFoldProteinPipeline` / `ODesignOInvFoldRnaPipeline`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de modelos comparables en la informacion disponible. A nivel de familia, el propio autor publica variantes directamente comparables:

| Modelo | Tipo | Contexto de receptor | Asignacion de secuencia | Licencia |
|---|---|---|---|---|
| oteam/odesign-protein-flex | Backbone proteico | Flexible | ProteinMPNN / LigandMPNN | AGPL-3.0 |
| oteam/odesign-protein-rigid | Backbone proteico | Rigido | ProteinMPNN / LigandMPNN | AGPL-3.0 |
| oteam/odesign-dna-rigid | Acido nucleico DNA | Rigido | OInvFold | AGPL-3.0 |
| oteam/odesign-rna-rigid | Acido nucleico RNA | Rigido | gRNAde | AGPL-3.0 |
| oteam/odesign-ligand-rigid | Ligando (provisional) | Rigido | OInvFold-ligando | AGPL-3.0 |

No se dispone de comparacion cuantitativa con modelos externos de diseno de proteinas en la informacion proporcionada.

## Limitaciones y advertencias

- La ruta de ligandos es provisional: los candidatos tienen coordenadas y elementos predichos, pero los enlaces, cargas formales e identidades de componentes quimicos quedan sin determinar.
- La variante `protein-flex` permite movimiento del receptor, lo que puede complicar la interpretacion de la interfaz disenada frente a la variante rigida.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; para uso comercial en productos propietarios conviene revisar el cumplimiento o contactar con los autores.
- Riesgo de alucinacion estructural: como todo modelo generativo de estructuras, puede producir conformaciones fisicamente improbables; se recomienda validacion con scores del inverse folder y metodos de prediccion de estructura.
- El entrenamiento se limita a estructuras PDB anteriores al 30 de septiembre de 2021, lo que puede introducir sesgo hacia clases de proteinas bien representadas en el PDB.
- No se documentan sesgos especificos, limitaciones de idioma (no aplica) ni restricciones adicionales de uso en la informacion disponible.
- Dependencia de la libreria `ofoldx` y de modelos de inverse folding externos (ProteinMPNN, LigandMPNN, OInvFold, gRNAde) para completar el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/odesign-protein-flex
- Paper: https://arxiv.org/abs/2510.22304
- Repositorio oficial ODesign: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Guia de quimica: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Guia de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- Variantes: https://huggingface.co/oteam/odesign-protein-rigid, https://huggingface.co/oteam/odesign-dna-rigid, https://huggingface.co/oteam/odesign-rna-rigid, https://huggingface.co/oteam/odesign-ligand-rigid
