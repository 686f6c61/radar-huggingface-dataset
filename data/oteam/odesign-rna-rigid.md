# oteam/odesign-rna-rigid

## Resumen

ODesign es un modelo de difusión de coordenadas atomísticas completas para el diseño de interacciones biomoleculares, desarrollado por el equipo Valhalla (The Institute for AI Molecular Design) y publicado por el autor Odin Zhang junto a un amplio equipo académico. El modelo genera estructuras tridimensionales de proteínas, ácidos nucleicos y ligandos en el contexto de un receptor, y posteriormente asigna secuencias o elementos químicos mediante modelos de plegamiento inverso (ProteinMPNN, LigandMPNN, OInvFold y gRNAde según la ruta). La variante `odesign-rna-rigid` que nos ocupa emplea los mismos pesos de generación de esqueleto con contexto de receptor rígido y utiliza gRNAde para la asignación de secuencia de ARN.

El modelo aborda el problema del diseño de moléculas que se unen o interactúan con una diana biológica dada, un paso central en el descubrimiento de fármacos y en biología sintética. Frente a enfoques específicos por modalidad, ODesign se plantea como un "modelo del mundo" unificado que cubre proteínas, ADN, ARN y ligandos con una arquitectura compartida de difusión sobre coordenadas y un conjunto de cabezas de asignación intercambiables.

La arquitectura combina un trunk tipo Pairformer con 48 bloques, un denoiser de tokens de 24 bloques y codificador/decodificador de átomos de 3 bloques cada uno, sumando 355,717 millones de parámetros en el modelo de generación de coordenadas. El repositorio ocupa 1,4 GB y los pesos se distribuyen en formato safetensors bajo licencia AGPL-3.0, con dependencia de la librería `ofoldx`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de coordenadas all-atom con trunk Pairformer y asignación de secuencia/elemento mediante plegamiento inverso |
| Parametros totales | 355,717 M (modelo de generación de coordenadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Parámetros arquitectónicos adicionales: Single Size 384, Pair Size 128, 48 bloques Pairformer, 4 etapas MSA, 24 bloques en el denoiser de tokens, 3 bloques en el codificador de átomos y 3 en el decodificador de átomos.

## Arquitectura y entrenamiento

ODesign es un modelo de difusión sobre coordenadas atómicas que genera estructuras biomoleculares condicionadas por un contexto de receptor. El trunk principal es un Pairformer de 48 bloques que procesa representaciones de pares y simples, alimentado por 4 etapas de procesamiento de MSA. Sobre esa representación opera un denoiser de tokens de 24 bloques y un codificador/decodificador de átomos de 3 bloques cada uno, que produce las coordenadas finales. Tras la generación del esqueleto, un modelo de plegamiento inverso asigna la secuencia o los elementos químicos: ProteinMPNN sin contexto de ligando, LigandMPNN cuando hay átomos de ligando, OInvFold para la ruta de ADN y gRNAde para la ruta de ARN. En esta variante concreta (`odesign-rna-rigid`), el receptor permanece fijo durante la difusión.

El entrenamiento combina un objetivo de denoising de coordenadas con objetivos auxiliares de reconstrucción de enlaces y distancias. El corpus de entrenamiento son estructuras cristalográficas del PDB publicadas antes del 30 de septiembre de 2021. No se detalla en la información disponible el número total de tokens ni la composición exacta del dataset más allá de esa fuente, ni si se aplicaron etapas de RLHF o DPO (poco habituales en este dominio).

## Capacidades

- Generación de estructuras de ARN en el contexto de un receptor rígido, con asignación de secuencia mediante gRNAde.
- Diseño de esqueletos proteicos (variantes `protein-flex` y `protein-rigid`) con asignación de secuencia vía MPNN.
- Generación de ADN con asignación de secuencia mediante OInvFold (variante `dna-rigid`).
- Diseño provisional de ligandos con predicción de elementos por átomo y logits de enlace (variante `ligand-rigid`).
- Condicionamiento por contexto de receptor: rígido (posiciones fijas) o flexible (posiciones móviles).
- Selección de posiciones a diseñar mediante `PositionSelection`, permitiendo diseñar solo ciertas cadenas o instancias.
- Generación de novo a partir de una `PolymerSequence` con residuos desconocidos.
- Producción de múltiples candidatos por ejecución (`num_backbones`, `num_sequences`) con control de semilla.
- Salidas con puntuaciones nombradas del plegador inverso para filtrar candidatos.
- No soporta tool calling, agentes ni razonamiento multi-step en el sentido de los LLM; es un modelo generativo estructural.

## Casos de uso

- Diseño de aptámeros de ARN: el modelo puede generar esqueletos de ARN que encajen en una cavidad o interfaz de una proteína diana con el receptor fijado, y gRNAde asigna la secuencia; útil para desarrollar sensores o agentes terapéuticos basados en ARN.
- Descubrimiento de fármacos basados en ARN: generación de motivos de ARN que interactúen con una diana concreta, aprovechando el contexto rígido para mantener la geometría del receptor y reducir el espacio de búsqueda.
- Biología sintética: diseño de elementos de ARN reguladores (riboswitches, motivos de unión) condicionados por la estructura de la proteína o complejo con la que deben interactuar.
- Ingeniería de interfaces proteína-ARN: dado un complejo parcial, fijar la proteína y generar candidatos de ARN compatibles con la interfaz, con puntuaciones del plegador inverso para priorizar.
- Validación computacional previa a experimentos: generar lotes de candidatos con `num_backbones` y `num_sequences`, filtrar por las puntuaciones de gRNAde y seleccionar un subconjunto para síntesis y ensayo.
- Diseño combinado multi-modalidad: usar las variantes de proteína, ADN y ligando del mismo ecosistema para abordar un complejo que incluya varias modalidades, manteniendo coherencia en la representación estructural.
- Integración en pipelines de diseño in silico: cargar el modelo mediante `ofoldx.pipeline("design", ...)` y encadenarlo con etapas posteriores de scoring, docking o dinámica molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 355,717 M de parámetros en el modelo de generación de coordenadas, los pesos en precisión completa rondan 1,4 GB, por lo que el consumo de memoria vendrá dominado por las representaciones de pares y MSA y por el tamaño del complejo de entrada, no solo por los pesos.
- GPU recomendadas: no especificadas por el autor. Por el perfil de memoria de los modelos de estructura biomolecular con trunk Pairformer, se espera que requiera GPU de datacenter (A100, H100) para complejos grandes, aunque no hay confirmación oficial.
- ¿Cabe en GPU de consumo? No disponible; no se confirma soporte en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: la vía oficial es la librería `ofoldx` (`pip install ofoldx`) mediante `ofoldx.pipeline("design", model="oteam/odesign-rna-rigid")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ODesign RNA rigid (este) | Difusión all-atom + plegamiento inverso (gRNAde) | 355,717 M (generación) | No aplica | AGPL-3.0 | Hugging Face + `ofoldx` |
| ODesign protein-flex / protein-rigid | Difusión all-atom + MPNN | 355,717 M (generación) | No aplica | AGPL-3.0 | Hugging Face + `ofoldx` |
| ODesign dna-rigid | Difusión all-atom + OInvFold | 355,717 M (generación) | No aplica | AGPL-3.0 | Hugging Face + `ofoldx` |
| ODesign ligand-rigid | Difusión all-atom + asignación de elementos | 355,717 M (generación) | No aplica | AGPL-3.0 | Hugging Face + `ofoldx` |

No se dispone en la información proporcionada de datos de rendimiento frente a alternativas externas (por ejemplo, otros generadores de ARN o modelos de diseño de ácidos nucleicos), por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La ruta de ARN depende de gRNAde para la asignación de secuencia; la calidad del diseño final está acotada por ese componente, no solo por la difusión.
- El contexto rígido impide que el receptor se reorganice durante el diseño, lo que puede producir candidatos poco realistas si la diana presenta flexibilidad conformacional relevante.
- Los diseños de ligando son explícitamente provisionales: los enlaces, cargas formales e identidades de componentes químicos quedan indeterminados.
- Riesgo de alucinación estructural: como todo modelo generativo, puede producir geometrías plausibles pero no físicamente realizables; se recomienda validación con métodos físicos o experimentales.
- Sesgos derivados del PDB: el entrenamiento se limita a estructuras cristalográficas anteriores al 30 de septiembre de 2021, lo que infrarrepresenta clases de moléculas poco cristalizadas y puede sesgar hacia motivos sobrerrepresentados.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado y puede ser incompatible con productos propietarios; revisar antes de uso comercial.
- No se documentan idiomas ni capacidades lingüísticas; no es un modelo de texto.
- No se han publicado benchmarks en la información disponible, por lo que no es posible evaluar su rendimiento relativo de forma objetiva.
- Dependencia de la librería `ofoldx` y de su ecosistema para su ejecución; no hay soporte documentado en otros frameworks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/odesign-rna-rigid
- Paper: https://arxiv.org/abs/2510.22304
- Repositorio oficial: https://github.com/The-Institute-for-AI-Molecular-Design/ODesign
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/odesign
- Librería ofoldx: https://ofoldx.valtech.ai/
- Guía de pipelines: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- Guía de química: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/chemistry/README.md
- Variante proteína flexible: https://huggingface.co/oteam/odesign-protein-flex
- Variante proteína rígida: https://huggingface.co/oteam/odesign-protein-rigid
- Variante ADN rígida: https://huggingface.co/oteam/odesign-dna-rigid
- Variante ligando rígida: https://huggingface.co/oteam/odesign-ligand-rigid
- PDB: https://www.rcsb.org/
