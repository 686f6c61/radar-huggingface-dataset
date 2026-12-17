# oteam/odesign-protein-rigid

## Resumen

ODesign es un modelo de difusion atomica completa (all-atom) para el diseno de interacciones biomoleculares, desarrollado por el equipo Valhalla (Odin Zhang et al.) y publicado en el paper "ODesign: A World Model for Biomolecular Interaction Design" (arXiv:2510.22304). La variante `oteam/odesign-protein-rigid` genera esqueletos proteicos (backbones) condicionados por un receptor con contexto rigido, es decir, la estructura del receptor permanece fija durante la generacion, y asigna secuencias mediante modelos de inverse folding (ProteinMPNN o LigandMPNN segun haya o no atomos de ligando en el contexto).

El modelo resuelve el problema del diseno de moleculas que interactuen con una diana biomolecular dada: a partir de una estructura de complejo o de una cavidad, genera coordenadas atomicas candidatas y secuencias coherentes con ellas. Es relevante porque forma parte de una familia de variantes (protein-flex, protein-rigid, dna-rigid, rna-rigid, ligand-rigid) que comparten pesos de backbone y cubren diseno de proteinas, acidos nucleicos y ligandos con un unico marco de difusion.

La arquitectura combina un trunk tipo Pairformer con un denoiser de tokens y encoder/decoder de atomos, con 355,717 millones de parametros en el modelo de generacion de coordenadas (repo de 1,4 GB). Se distribuye bajo licencia AGPL-3.0 y requiere la libreria `ofoldx` para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de coordenadas all-atom con Pairformer trunk, token denoiser y atom encoder/decoder |
| Parametros totales | 355,717 M (modelo de generacion de coordenadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo estructural, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Especificaciones internas de la arquitectura (segun la model card):

| Componente | Valor |
|---|---|
| Single Size | 384 |
| Pair Size | 128 |
| Pairformer Blocks | 48 |
| MSA Stages | 4 |
| Token Denoiser Blocks | 24 |
| Atom Encoder Blocks | 3 |
| Atom Decoder Blocks | 3 |

## Arquitectura y entrenamiento

ODesign emplea un modelo de difusion de coordenadas all-atom para el diseno de interacciones biomoleculares. El trunk procesa representaciones de pares y tokens (estilo Pairformer, con 48 bloques y 4 etapas de MSA), mientras que un denoiser de tokens (24 bloques) y un encoder/decoder de atomos (3 bloques cada uno) operan sobre las coordenadas atomicas. La generacion de coordenadas se complementa con modelos de inverse folding que asignan secuencias o elementos: ProteinMPNN cuando no hay atomos de ligando en el contexto, LigandMPNN en caso contrario, OInvFold para la ruta de ADN, gRNAde para la ruta de ARN y ligand OInvFold para la ruta provisional de ligandos.

El entrenamiento se realizo con objetivos de denoising de coordenadas y reconstruccion auxiliar de enlaces y distancias, sobre estructuras cristalinas del PDB publicadas antes del 30 de septiembre de 2021. La variante `protein-rigid` mantiene fijo el contexto del receptor durante la generacion, a diferencia de `protein-flex`, donde el receptor puede moverse. El numero de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de esqueletos proteicos (backbones) condicionada por un receptor con contexto rigido.
- Asignacion de secuencia mediante inverse folding (ProteinMPNN o LigandMPNN segun el contexto).
- Diseno de novo: permite generar candidatos sin seleccion de posiciones, usando secuencias de polimero con residuos desconocidos.
- Diseno condicionado por seleccion de posiciones (`PositionSelection`) sobre cadenas concretas del complejo.
- Generacion de multiples candidatos por ejecucion (`num_backbones`, `num_sequences`) con control de semilla.
- Integracion en pipelines de `ofoldx` con componentes de backbone y de inverse folding ejecutables por separado.
- La familia ODesign cubre tambien acidos nucleicos (ADN, ARN) y ligandos provisionales en variantes hermanas.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni capacidades multilingues.

## Casos de uso

- Diseno de proteinas de union a una diana terapeutica: dado un complejo o una superficie de union, el modelo genera esqueletos candidatos con el receptor fijo y asigna secuencias con MPNN, lo que permite cribar binders disenados computacionalmente antes de su validacion experimental.
- Optimizacion de interfaces proteina-proteina: con `PositionSelection` sobre la cadena de la diana, se generan variantes del backbone del binder manteniendo la geometria del receptor, util para mejorar afinidad o especificidad.
- Diseno de novo de proteinas: partiendo de una `PolymerSequence` con residuos desconocidos, se generan estructuras y secuencias sin necesidad de una estructura de receptor, adecuado para explorar el espacio de plegamientos.
- Generacion de candidatos en pipelines de drug discovery: la salida incluye predicciones `Structure` canonicas y las puntuaciones del inverse folder, lo que facilita el ranking y filtrado automatico en un flujo de diseno computacional.
- Diseno de moleculas de union en contextos con ligando: cuando el contexto contiene atomos de ligando, la ruta de proteinas usa LigandMPNN, permitiendo disenar proteinas que reconozcan cofactores o ligandos concretos.
- Investigacion en modelos generativos estructurales: el modelo puede usarse como componente de backbone independiente para experimentos de generacion de coordenadas o para comparar estrategias de inverse folding (OInvFold, gRNAde, MPNN).
- Diseno de acidos nucleicos y ligandos (variantes hermanas): las rutas `dna-rigid`, `rna-rigid` y `ligand-rigid` permiten aplicar el mismo marco a aptameros, ARN funcionales y ligandos provisionales, aunque estos ultimos requieren validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos ocupa 1,4 GB y el modelo tiene 355,717 M de parametros, por lo que en precision completa (fp32) se requeririan del orden de 1,4 GB solo de pesos mas memoria para activaciones y el trunk Pairformer, lo que previsiblemente excede una GPU consumer de gama media.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo y la naturaleza de difusion all-atom, se espera que requiera GPU de datacenter (A100, H100) o GPUs de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no disponible; no se confirma compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: la libreria oficial es `ofoldx` (`pip install ofoldx`), con pipelines `ofoldx.pipeline("design", model=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODesign protein-rigid | 355,717 M | no aplica | Diseno de backbone proteico con receptor rigido | AGPL-3.0 | Hugging Face (oteam/odesign-protein-rigid) |
| ODesign protein-flex | no disponible | no aplica | Diseno de backbone proteico con receptor flexible | AGPL-3.0 | Hugging Face (oteam/odesign-protein-flex) |
| ODesign dna-rigid / rna-rigid | no disponible | no aplica | Diseno de acidos nucleicos con receptor rigido | AGPL-3.0 | Hugging Face |
| ODesign ligand-rigid | no disponible | no aplica | Generacion provisional de ligandos | AGPL-3.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de diseno estructural (por ejemplo, RFdiffusion o ProteinMPNN) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; es necesario revisar su compatibilidad con productos comerciales cerrados.
- La ruta de ligandos es provisional: los candidatos de ligando no determinan enlaces, cargas formales ni identidades de componentes quimicos, por lo que requieren validacion quimica posterior.
- El contexto rigido de esta variante impide que el receptor se adapte durante la generacion; para casos con flexibilidad inducida por la union conviene la variante `protein-flex`.
- Riesgo de alucinacion estructural: como modelo generativo de difusion, puede producir geometrias fisicamente plausibles pero no funcionales; se recomienda filtrado con inverse folding y validacion experimental.
- Sesgos derivados del entrenamiento: solo estructuras del PDB anteriores al 30 de septiembre de 2021, lo que puede limitar la cobertura de clases estructurales o dianas recientes.
- Dependencia de la libreria `ofoldx` y de su pipeline de diseno; no hay soporte documentado para otros runtimes.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingues; cualquier uso en esos ambitos queda fuera de su proposito.
- Numero de descargas y likes muy bajo (13 descargas, 0 likes) en el momento de la consulta, lo que sugiere poca validacion comunitaria todavia.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/odesign-protein-rigid
- Paper: https://arxiv.org/abs/2510.22304
- Repositorio oficial: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Guia de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- Guia de quimica: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Variante protein-flex: https://huggingface.co/oteam/odesign-protein-flex
- Variante dna-rigid: https://huggingface.co/oteam/odesign-dna-rigid
- Variante rna-rigid: https://huggingface.co/oteam/odesign-rna-rigid
- Variante ligand-rigid: https://huggingface.co/oteam/odesign-ligand-rigid
- PDB: https://www.rcsb.org/
