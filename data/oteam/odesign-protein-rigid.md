# oteam/odesign-protein-rigid

## Resumen

ODesign es una familia de modelos de difusión de coordenadas "all-atom" para el diseño de interacciones biomoleculares, publicada por el equipo de Valhalla Technology (Odin Zhang, Xujun Zhang y colaboradores) y presentada en el artículo *ODesign: A World Model for Biomolecular Interaction Design* (arXiv:2510.22304). La variante `oteam/odesign-protein-rigid` genera esqueletos proteicos en un contexto de receptor rígido, es decir, mantiene fija la estructura del receptor y diseña la cadena polimérica interactuante; la asignación de secuencia se delega en modelos de *inverse folding* (ProteinMPNN cuando no hay átomos de ligando en el contexto, LigandMPNN en caso contrario).

El modelo combina un módulo de difusión de coordenadas con arquitectura de tipo Pairformer (48 bloques, 4 etapas de MSA) y un denoiser de tokens con 24 bloques, más un codificador y un decodificador de átomos de 3 bloques cada uno. El recuento de parámetros del modelo de generación de coordenadas es de 355,717 millones (355,717 M), con un coste aproximado de 1,034 GFLOPs y 0,516 GMACs por pasada hacia adelante sobre la entrada sintética de ejemplo.

Su relevancia actual radica en que unifica en una sola arquitectura el diseño de proteínas, ácidos nucleicos y ligandos (con variantes específicas publicadas), y en que la variante rígida reduce el espacio de búsqueda al fijar el receptor, lo que facilita el diseño guiado por bolsillo o interfaz. El repositorio ocupa 1,4 GB y requiere la librería `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de coordenadas all-atom con Pairformer (48 bloques), 4 etapas de MSA, denoiser de tokens (24 bloques), encoder y decoder de atomos (3 bloques cada uno) |
| Parametros totales | 355,717 M (modelo de generacion de coordenadas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales del articulo: tamano single 384, tamano pair 128, 1,034 GFLOPs y 0,516 GMACs por pasada hacia adelante estimada con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils` sobre la entrada sintetica pequena del ejemplo de la API.

## Arquitectura y entrenamiento

ODesign es un modelo de difusion de coordenadas all-atom disenado para generar interacciones biomoleculares. La red principal emplea un Pairformer de 48 bloques con 4 etapas de procesamiento de alineamiento multiple de secuencias (MSA), representaciones de pares de tamano 128 y representaciones simples de tamano 384. Sobre esa base, un denoiser de tokens de 24 bloques opera junto a un codificador de atomos y un decodificador de atomos de 3 bloques cada uno, produciendo coordenadas atomicas mediante difusion.

Tras la generacion de coordenadas, la asignacion de secuencia o de elemento se realiza con modelos de *inverse folding* independientes: la ruta de proteinas usa ProteinMPNN si el contexto no incluye atomos de ligando y LigandMPNN en caso contrario; la ruta de ADN usa OInvFold, la de ARN usa gRNAde y la ruta provisional de ligandos emplea OInvFold para ligandos. El flujo separa, por tanto, la generacion del esqueleto (coordenadas) de la asignacion de identidad quimica.

El modelo se publica en variantes con receptor rigido (donde el contexto permanece fijo) y flexible (donde el contexto puede moverse). No se detallan en la informacion disponible el numero de tokens o estructuras de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La innovacion principal declarada es el caracter de "world model" para el diseno de interacciones biomoleculares, con una unica arquitectura de difusion reutilizada en proteinas, acidos nucleicos y ligandos.

## Capacidades

- Generacion de esqueletos proteicos (backbone) condicionada por un receptor con contexto rigido, manteniendo fija la estructura del receptor.
- Diseno de interacciones biomoleculares a nivel all-atom mediante difusion de coordenadas.
- Asignacion de secuencia proteica mediante ProteinMPNN (sin atomos de ligando) o LigandMPNN (con atomos de ligando).
- Rutas para acidos nucleicos: ADN con OInvFold y ARN con gRNAde en las variantes correspondientes.
- Ruta provisional de diseno de ligandos con generacion de coordenadas, prediccion de elementos por atomo, probabilidades por atomo y logits de enlaces por pares.
- Generacion de novo mediante suministro de una `PolymerSequence` con residuos desconocidos.
- Seleccion de posiciones a disenar mediante `PositionSelection` (por ejemplo, una instancia o cadena concreta).
- Generacion de multiples candidatos por ejecucion (`num_backbones`, `num_sequences`) con control de semilla (`seed`).
- Integracion en pipelines de `ofoldx`, incluidos los pipelines `ODesignOInvFoldProteinPipeline` y `ODesignOInvFoldRnaPipeline`.
- No se describe soporte de tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: no aplica a este tipo de modelo.

## Casos de uso

- Diseno de proteinas de union a un receptor concreto: con `oteam/odesign-protein-rigid` se fija la estructura del receptor en un fichero `.cif` y se generan varios esqueletos candidatos para la cadena interactuante, lo que reduce el espacio de busqueda frente a un diseno sin condicionamiento estructural.
- Diseno guiado por interfaz o bolsillo: mediante `PositionSelection(instances=("B",))` se restringe la generacion a una cadena o region concreta, util para redisenar una interfaz protein-protein sin alterar el resto del complejo.
- Generacion de novo de proteinas: se suministra una `PolymerSequence` con residuos desconocidos y el modelo genera coordenadas all-atom que despues se secuencian con MPNN.
- Rediseno de sitios de union con ligando: cuando el contexto incluye atomos de ligando, la asignacion pasa a LigandMPNN, lo que permite disenar secuencias compatibles con la molecula presente en el bolsillo.
- Generacion de candidatos en lote para cribado computacional: la API permite `num_backbones` y `num_sequences` con semilla fija, de modo que se producen lotes reproducibles de candidatos para priorizacion posterior con otras herramientas de prediccion de estructura.
- Integracion en flujos de diseno macromolecular mas amplios: los pipelines `ODesignOInvFoldProteinPipeline` y `ODesignOInvFoldRnaPipeline` combinan la generacion de coordenadas con OInvFold, y el componente de backbone puede usarse de forma independiente para generacion de coordenadas.
- Diseno provisional de ligandos en bolsillos: la variante `oteam/odesign-ligand-rigid` genera coordenadas ordenadas de ligandos en un bolsillo (`.cif`) con `generated_atoms=range(8, 17)`, procesables como hipotesis iniciales antes de determinar enlaces, cargas formales e identidad quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de magnitud, el modelo de generacion de coordenadas tiene 355,717 M de parametros y el repositorio completo ocupa 1,4 GB, dato que no permite derivar la VRAM necesaria para ejecutar la difusion en precision completa.
- GPU recomendadas: no disponibles. No se indica ninguna GPU concreta en la documentacion encontrada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`) a traves de `ofoldx.pipeline("design", model=...)`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni servidores de inferencia equivalentes.
- Latencia y throughput: no disponibles. Solo se publican estimaciones de coste por pasada hacia adelante: 1,034 GFLOPs y 0,516 GMACs sobre la entrada sintetica de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/odesign-protein-rigid | 355,717 M (modelo de difusion) | no aplica | no disponible | AGPL-3.0 | Hugging Face, libreria `ofoldx` |
| oteam/odesign-protein-flex | no disponible (misma arquitectura declarada) | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| oteam/odesign-dna-rigid / odesign-rna-rigid | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face |
| oteam/odesign-ligand-rigid | no disponible | no aplica | no disponible | no disponible en la informacion | Hugging Face (etiquetado como provisional) |

Las alternativas comparables disponibles en la informacion son las otras variantes de la propia familia ODesign, que comparten pesos de backbone de receptor rigido en el caso de los acidos nucleicos y difieren en la ruta de asignacion (ProteinMPNN/LigandMPNN frente a OInvFold o gRNAde). No se proporcionan datos de otros modelos de diseno de proteinas de terceros para establecer una comparativa externa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte, con obligaciones de liberar el codigo derivado y de ofrecer el codigo fuente a usuarios de servicios en red; conviene revisar implicaciones antes de uso comercial o en productos propietarios.
- Los candidatos de ligando son provisionales: sus enlaces, cargas formales e identidades de componentes quimicos quedan sin determinar, segun la propia model card.
- La generacion de coordenadas no garantiza la validez fisico-quimica de las estructuras; los resultados requieren validacion posterior con herramientas de prediccion de estructura y evaluacion experimental.
- La ruta de ligandos se declara explicitamente como provisional, lo que desaconseja su uso en produccion sin validacion adicional.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni cobertura de tipos de biomoleculas, por lo que su generalizacion fuera de las rutas publicadas (proteinas, ADN, ARN y ligandos provisionales) no esta acreditada.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Dependencia estricta de la libreria `ofoldx` y de su modelo de datos (`Structure`, `PolymerSequence`, `PositionSelection`); no se documentan formatos alternativos de despliegue.
- El modelo no es linguistico: no soporta generacion de texto, tool calling ni agentes.
- La adopcion es muy baja en el momento de la ficha (33 descargas, 0 likes), lo que implica poca comunidad y escaso soporte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/odesign-protein-rigid
- Variante flexible: https://huggingface.co/oteam/odesign-protein-flex
- Variante de ADN: https://huggingface.co/oteam/odesign-dna-rigid
- Variante de ARN: https://huggingface.co/oteam/odesign-rna-rigid
- Variante de ligandos: https://huggingface.co/oteam/odesign-ligand-rigid
- Articulo: https://arxiv.org/abs/2510.22304
- Repositorio oficial: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Documentacion de `ofoldx`: https://ofoldx.valtech.ai/
- Guia de quimica de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
