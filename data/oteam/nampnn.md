# oteam/nampnn

## Resumen

NA-MPNN es un modelo de redes neuronales de paso de mensajes (message-passing neural network, MPNN) autoregresivo para el diseño inverso de secuencias de proteínas, ADN y ARN sobre esqueletos moleculares fijos. Lo desarrolla el laboratorio de David Baker (Andrew Kubaney, Andrew Favor, Raktim Mitra, Lilian McHugh, Robert J. Pecoraro, Justas Dauparas, Cameron Glasscock y David Baker) y la versión publicada en Hugging Face es un reimplementación no oficial mantenida por el equipo de OFoldX. Resuelve un problema concreto de biología computacional: dada una estructura tridimensional de un complejo proteína-ácido nucleico, generar o puntuar secuencias compatibles con ese esqueleto.

El modelo tiene 2.303.480 parámetros (2,303 M), una arquitectura mucho más pequeña que los LLM habituales, orientada a descodificación autoregresiva residuo a residuo sobre un grafo geométrico de vecinos. La relevancia actual radica en que cubre conjuntamente los tres tipos de polímero (proteína, ADN, ARN) en ensamblajes mixtos y, en su variante hermana `oteam/nampnn-specificity`, permite predecir la especificidad proteína-ADN mediante docking fijo. Se publica bajo licencia AGPL-3.0, con documentación y entrada en el Hub en diciembre de 2026.

El punto de entrada es la librería `ofoldx`, que expone pipelines de diseño (`design`), puntuación (`score`) y perfil de especificidad (`specificity_profile`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (MPNN) autoregresiva; 3 bloques de codificador y 3 de descodificador, 32 vecinos, 16 atom slots por residuo |
| Parametros totales | 2.303.480 (2,303 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (contexto definido por el grafo de 32 vecinos por residuo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje; el vocabulario de 72 tokens cubre residuos de proteína y ácidos nucleicos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Vocabulario | 72 tokens |
| Hidden size | 128 |
| FLOPs (por forward) | 0,192 G |
| MACs (por forward) | 0,096 G |
| Librería | ofoldx |
| Pipeline (Hub) | other |

## Arquitectura y entrenamiento

NA-MPNN es un modelo de diseño inverso para esqueletos fijos. Representa las cadenas poliméricas como un grafo geométrico de residuos y aplica bloques de paso de mensajes (encoder y decoder de 3 bloques cada uno con dimensión oculta de 128, 32 vecinos por residuo y 16 slots de átomos por residuo). La generación es autoregresiva y en cada paso restringe las identidades posibles al tipo de polímero del residuo correspondiente, lo que permite diseñar proteínas, ADN, ARN y ensamblajes mixtos de forma conjunta.

El conjunto de entrenamiento se construyó a partir de entradas del PDB disponibles a 21 de enero de 2025 que contuvieran al menos una cadena de ADN, ARN o híbrido ADN-ARN, con al menos 100 átomos pesados, como máximo 6.000 residuos poliméricos, cobertura de secuencia ≥0,9, ocupación >0,8 en al menos un residuo de ácido nucleico y resolución ≤3,5 Å (o sin resolución reportada en caso de NMR). Esto produjo 15.657 ejemplos preprocesados y un conjunto de diseño de 15.633 entradas dividido por clústeres de cadenas de ácido nucleico en 4.864 clústeres de entrenamiento, 609 de validación y 619 de test. Se reservó un conjunto de evaluación de pseudoknots con los PDB IDs 1DRZ, 2M8K, 2MIY, 3Q3Z, 4OQU y 4PLX (la model card referencia esta lista, aunque el texto disponible está truncado).

La variante `oteam/nampnn-specificity` está entrenada para predicción de especificidad proteína-ADN con docking fijo. La model card no detalla el uso de RLHF, DPO ni otras fases de ajuste adicionales.

## Capacidades

- Diseño inverso (inverse folding) de secuencias de proteínas sobre esqueletos 3D dados.
- Diseño de secuencias de ADN y ARN, incluidos ensamblajes mixtos con proteínas.
- Diseño conjunto (joint design) proteína-ácido nucleico en un mismo complejo.
- Puntuación de secuencias existentes sobre un esqueleto, devolviendo NLL global y por residuo en nats por residuo.
- Predicción del perfil de especificidad proteína-ADN: probabilidad por base a cada posición de nucleótido.
- Control de identidades mediante tokens excluidos (`global_omit_tokens`), con tokens de ADN compartidos por defecto; en este modo los nombres de ARN son rechazados.
- Decodificación con múltiples órdenes y semillas (`num_decoding_orders`, `seed`) para muestrear candidatos.
- Integración de posprocesamiento con un MPNN Packer separado para generar coordenadas de cadenas laterales tras el diseño.

## Casos de uso

- Diseño de sitios de enlace de proteína-ADN: dado un esqueleto de complejo, generar de forma conjunta secuencias de proteína y ADN coherentes entre sí, aprovechando la restricción por tipo de polímero en cada residuo.
- Diseño de proteína-ARN específico: modelar híbridos ADN-ARN y ARN de una sola cadena sobre el grafo de residuos, útil en ingeniería de ribonucleoproteínas.
- Puntuación de candidatos de diseño: usar el pipeline `score` con varios órdenes de decodificación y semillas para obtener NLL por residuo y filtrar variantes estructuralmente compatibles antes de pasar a fases experimentales.
- Priorización de dianas de unión en programas de biosensing: con `nampnn-specificity`, obtener probabilidades por base en cada posición del ADN para estimar la afinidad de una proteína por un motivo de secuencia concreto.
- Diseño de nucleasas programables guiadas por ADN: predecir la especificidad de una proteína por una secuencia de ADN dada y descartar candidatos con motivos fuera de objetivo.
- Filtrado computacional en pipelines de diseño de proteínas: sustituir el cuello de botella del diseño por MPNN conjunta y encadenar la salida con un MPNN Packer para coordenadas de cadenas laterales.
- Explotación en entornos de investigación con GPUs de gama baja: con apenas 0,192 G de FLOPs por forward, el modelo es viable en una sola consumer GPU para barrer miles de esqueletos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye valores de parámetros (2,303 M), FLOPs (0,192 G) y MACs (0,096 G) medidos con utilidades de `multimolecule.utils`, pero no reporta métricas de recuperación de secuencia, especificidad u otras comparativas numéricas en el texto extraído.

## Requisitos de hardware

- Con 2,303 M parámetros, la inferencia sobre un esqueleto cabe en tarjetas consumer de gama media, aunque la model card no publica valores de VRAM.
- El tamaño del checkpoints como safetensors de ~2,3 M implica un fichero Excel de pocos megabytes; el repositorio en el Hub aparece con tamaño 0,0 GB, es decir, muy pequeño.
- Un forward de referencia son 0,192 G de FLOPs y 0,096 G de MACs, lo que sitúa la demanda computacional por esqueleto varias órdenes de magnitud por debajo de modelos tipo ESMFold o AlphaFold.
- Despliegue vía la librería `ofoldx` (no se documentan conversiones a GGUF, TensorRT-LLM, vLLM ni Ollama).
- No se reportan latencias ni throughputs.
- Como referencia práctica, cualquier GPU con algunos GB de VRAM puede ejecutar el modelo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la documentación disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Interfaz | Licencia | Estado en el Hub |
|---|---|---|---|---|---|
| NA-MPNN (este) | 2,303 M | Diseño inverso conjunto proteína/ADN/ARN + especificidad | `ofoldx` (pipelines design y score) | AGPL-3.0 | Disponible (`oteam/nampnn`, `oteam/nampnn-specificity`) |
| Especificidad (variante hermana) | no disponible en detalle | Predicción de especificidad proteína-ADN | `ofoldx` (pipeline `design` con `specificity_profile`) | AGPL-3.0 | Disponible (`oteam/nampnn-specificity`) |
| MPNN Packer (OFoldX) | no disponible | Side-chain packing sobre secuencia diseñada | `ofoldx` | no disponible en el texto | Disponible dentro de `ofoldx` |
| ProteinMPNN (referencia general) | no disponible en la información | Diseño inverso de proteínas | Varias | MIT (referencial) | Otros repos, no comparados por el autor |

La model card no incluye tabla comparativa con ProteinMPNN, LigandMPNN ni otros modelos publicados; no hay, por tanto, métricas directas que respalden la comparación.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que este paquete no lo mantiene el equipo Baker; los posibles errores de reimplementación son responsabilidad del equipo OFoldX.
- Licencia AGPL-3.0: obliga a distribuir con código fuente abierto en caso de uso en red; puede ser un obstáculo para uso comercial cerrado. No es una licencia permisiva.
- Dependencia de la librería `ofoldx`: sin ella no hay API de inferencia documentada; la portabilidad frente a otros stacks es limitada.
- Tokens de ácido nucleico compartidos: en el modo por defecto los tokens de ARN usan clases de ADN durante la predicción; los nombres `RNA_*` se rechazan en `global_omit_tokens`. Esta peculiaridad debe tenerse en cuenta al construir pipelines.
- Diseño restringido a esqueletos fijos: el modelo no genera coordenadas tridimensionales; la calidad del diseño depende por completo del esqueleto aportado y, para las cadenas laterales, de un MPNN Packer independiente.
- Riesgo de alucinación estructural: como MPNN autoregresivo sobre 32 vecinos y 16 slot de átomos, puede producir secuencias plausibles pero no empíricamente viables; debe acompañarse de validación experimental.
- No es un modelo de lenguaje: no admite prompts de texto, ni tool calling, ni agentes; el uso esperado es la API de `ofoldx` con ficheros CIF.
- La model card disponible está truncada en la sección de Training Data (lista de PDB IDs de pseudoknots); detalles de preprocesado y entrenamiento pueden faltar.
- No hay información de cuantización ni de benchmarks que ayuden a priorizar candidatos sin una evaluación experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/nampnn
- Variante de especificidad: https://huggingface.co/oteam/nampnn-specificity
- Artículo en Nature Methods: https://doi.org/10.1038/s41592-026-03313-5
- Preprint bioRxiv: https://www.biorxiv.org/content/10.1101/2025.10.03.679414v2
- Repositorio oficial (baker-laboratory/NA-MPNN): https://github.com/baker-laboratory/NA-MPNN
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/nampnn
- Guía de pipelines de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- MPNN Packer en OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Librería ofoldx: https://ofoldx.valtech.ai/
- RCSB PDB: https://www.rcsb.org/
