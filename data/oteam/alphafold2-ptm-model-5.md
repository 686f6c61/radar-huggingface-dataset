# oteam/alphafold2-ptm-model-5

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind y publicado en 2021 en *Nature*. Esta ficha corresponde a `oteam/alphafold2-ptm-model-5`, una implementacion **no oficial** distribuida por el equipo OFoldX bajo la libreria `ofoldx`, que reproduce la variante `model_1_ptm` del modelo original. El modelo predice coordenadas atomicas, angulos de cadena lateral, marcos de backbone y valores de confianza (pLDDT, PAE y pTM) a partir de secuencias de aminoacidos, alineamientos multiples de secuencias (MSA) y plantillas estructurales opcionales.

La arquitectura combina un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un modulo estructural de atencion invariante a puntos (invariant point attention) con 8 bloques. El checkpoint contiene 92.974.859 parametros (unos 93,3 M), con un tamano de repositorio de 0,4 GB. La variante pTM anade una cabeza de prediccion de pTM (predicted TM-score) para estimar la calidad global del modelo, ademas de PAE.

Es relevante ahora porque democratiza el acceso a AlphaFold 2 en formato `safetensors` y libreria Python moderna (`ofoldx`), facilitando su integracion en pipelines de biologia estructural sin depender del repositorio original de DeepMind. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + modulo estructural de atencion invariante a puntos (8 bloques) + bloques extra-MSA (4) |
| Parametros totales | 92.974.859 (~93,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de residuos y tamano de MSA; MSA Size 256, Pair Size 128, Single Size 384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AlphaFold 2 utiliza un tronco Evoformer que procesa conjuntamente la representacion de MSA (tamano 256) y la representacion de pares de residuos (tamano 128), con 48 bloques y 4 bloques extra-MSA. La representacion single tiene tamano 384. A continuacion, un modulo estructural basado en invariant point attention con 8 bloques predice marcos de backbone, angulos de cadena lateral y coordenadas atomicas. El modelo realiza 4 pasadas de tronco (trunk passes), incluyendo la inicial. La variante pTM incorpora cabezas de confianza que emiten pLDDT por residuo, PAE (predicted aligned error) y pTM global.

El entrenamiento original de AlphaFold 2 combina objetivos estructurales y de MSA enmascarado, usando datos del PDB y alineamientos generados con herramientas como HHblits y Jackhmmer. La model card de esta version no detalla el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplica en este dominio). La innovacion principal es el uso de atencion invariante a puntos, que garantiza equivarianza a rotaciones y traslaciones en la prediccion de coordenadas 3D, junto con el reciclado iterativo del tronco para refinar la estructura.

## Capacidades

- Prediccion de estructura 3D de proteinas monomero a partir de secuencia de aminoacidos.
- Prediccion de confianza por residuo (pLDDT), error alineado por pares (PAE) y score global pTM.
- Uso de alineamientos multiples de secuencias (MSA) y plantillas estructurales opcionales como condicionamiento.
- Prediccion de angulos de cadena lateral y coordenadas atomicas completas.
- Soporte de ensamblado de modelos (CASP14 ensemble de cinco modelos) para ranking por pLDDT medio.
- Relajacion de estructura con Amber/OpenMM/PDBFixer sobre monomeros lineales estandar.
- Evaluacion de complejos target-binder mediante initial guess usando coordenadas existentes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de LLM.
- Capacidades multilingues: no aplica (modelo biologico).

## Casos de uso

- Prediccion de estructura de proteinas monomero en investigacion academica: se introduce la secuencia y el MSA y se obtiene un modelo 3D con valores de pLDDT por residuo, util para priorizar dianas experimentales.
- Diseno y evaluacion de binders terapeuticos: la variante initial-guess permite evaluar complejos target-binder usando coordenadas existentes como punto de partida, acelerando el cribado in silico.
- Anotacion funcional de proteinas desconocidas: la estructura predicha con pTM alto sugiere plegamientos conocidos y permite inferir funcion por comparacion estructural.
- Prediccion de complejos proteicos: la variante multimer (misma familia) extiende el modelo a cadenas multiples con MSAs emparejados, util para estudiar interacciones proteina-proteina.
- Integracion en pipelines de biologa estructural: la libreria `ofoldx` permite llamar al pipeline `fold` desde Python y encadenar prediccion, ranking y relajacion en flujos automatizados.
- Docencia y validacion de metodos: al ser una implementacion no oficial en safetensors, sirve para reproducir resultados de AlphaFold 2 y comparar con otras implementaciones.
- Cribado de variantes: predecir estructuras de proteinas mutantes y comparar pLDDT/pTM para priorizar variantes de interes clinico o biotecnologico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de CASP14 para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con ~93 M de parametros en fp32 el peso ronda los 0,37 GB, pero el consumo real depende del tamano de la proteina, del MSA y de las pasadas de tronco.
- GPU recomendadas: no disponible de forma explicita; por tamano del modelo cabe en GPUs consumer modernas, aunque proteinas grandes y MSAs profundos incrementan la memoria.
- Cabe en GPU consumer: previsiblemente si (RTX 3060/4060 o superiores), aunque no confirmado por el autor.
- Opciones de despliegue: libreria `ofoldx` (pip install ofoldx), pipeline `fold`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-ptm-model-5 | ~93,3 M | MSA 256, Pair 128 | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/alphafold2 | ~93,3 M | MSA 256, Pair 128 | pLDDT | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/alphafold2-multimer | ~93,3 M | MSA 256, Pair 128, 21 trunk passes | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face (ofoldx) |
| AlphaFold 2 oficial (DeepMind) | ~93 M por modelo | MSA y plantillas | pLDDT, PAE, pTM | Licencia propia (no comercial en pesos originales) | GitHub google-deepmind/alphafold |

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente que el equipo de AlphaFold 2 no escribio esta ficha ni valida esta version.
- Licencia AGPL-3.0: impone obligaciones copyleft; el uso comercial en servicios en red requiere liberar el codigo derivado, lo que puede ser incompatible con productos propietarios.
- Dependencia de la libreria `ofoldx`: el modelo no funciona con transformers estandar; requiere el ecosistema OFoldX.
- Requiere MSA de calidad: la prediccion depende fuertemente de alineamientos profundos; proteinas huerfanas con pocos homlogos producen estructuras de baja confianza.
- No soporta plantillas en todos los checkpoints: el argumento `templates` solo funciona con checkpoints que incluyen modulo de plantillas.
- Relajacion Amber limitada a monomeros lineales estandar y requiere OpenMM y PDBFixer.
- Riesgo de alucinacion estructural: regiones desordenadas pueden recibir coordenadas con baja confianza (pLDDT bajo) que no deben interpretarse como estructura real.
- Sesgos del PDB: el entrenamiento original se basa en el Protein Data Bank, con sobrerrepresentacion de ciertas familias proteicas.
- No es un modelo linguistico: no procesa texto ni idiomas; la fila "Idiomas soportados" no aplica.
- Fecha de creacion inusualmente futura (2026-12-11) en los metadatos, lo que sugiere posible error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-ptm-model-5
- Variante monomer: https://huggingface.co/oteam/alphafold2
- Variante pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Documentacion OFoldX: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
