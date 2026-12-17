# oteam/alphafold2-model-5

## Resumen

`oteam/alphafold2-model-5` es un checkpoint de inferencia de AlphaFold 2 publicado por el equipo OFoldX (OTeam-AI4S) en Hugging Face. No es un modelo de lenguaje: es un predictor de estructura de proteinas que, a partir de una secuencia de aminoacidos, un alineamiento multiple de secuencias (MSA) y plantillas estructurales opcionales, devuelve coordenadas atomicas, marcos de backbone, angulos de cadena lateral y valores de confianza. Se trata de una implementacion no oficial del AlphaFold 2 original de Google DeepMind (Jumper et al., Nature 2021).

El checkpoint contiene 92.966.603 parametros (aproximadamente 93 M) en formato safetensors, con un tamano de repositorio de 0,4 GB. La model card describe la arquitectura: un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un modulo estructural de atencion invariante a puntos con 8 bloques. El modelo se distribuye bajo licencia AGPL-3.0 y depende de la libreria `ofoldx` para su ejecucion.

Su relevancia es acotada: no es un lanzamiento nuevo del modelo original, sino un artefacto derivado con muy poca traccion en el Hub (14 descargas, 0 likes en el momento de la consulta). Resulta util para quien quiera reproducir inferencia de AlphaFold 2 dentro del ecosistema OFoldX sin usar el repositorio oficial de DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + modulo estructural de atencion invariante a puntos (8 bloques); 4 bloques extra-MSA |
| Parametros totales | 92.966.603 (segun metadatos del Hub); la model card indica 93,315 M para la variante Monomer |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el limite practico lo fija el tamano de MSA y el numero de residuos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (la entrada es una secuencia de aminoacidos, no texto natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: tamano de MSA 256, tamano de representacion de pares 128, tamano de representacion single 384, 4 pasadas de tronco (incluida la inicial) en la variante Monomer. La variante Multimer usa 21 pasadas de tronco y puede detenerse antes si la estructura converge.

## Arquitectura y entrenamiento

AlphaFold 2 combina dos componentes principales. El primero es el Evoformer, un tronco de 48 bloques que procesa de forma conjunta la representacion del alineamiento multiple de secuencias y la representacion de pares de residuos, intercambiando informacion entre ambas mediante atencion y operaciones sobre triangulos de pares. El segundo es el modulo estructural, con 8 bloques de atencion invariante a puntos (IPA), que predice marcos de backbone, angulos de cadena lateral, coordenadas atomicas y estimaciones de confianza. La model card anade 4 bloques extra-MSA y 4 pasadas de tronco para la variante Monomer.

El modelo esta condicionado por MSA y, opcionalmente, por plantillas estructurales. AlphaFold-Multimer extiende el diseno con MSAs emparejados y caracteristicas relativas entre cadenas para predecir complejos proteicos. La model card indica que el entrenamiento emplea objetivos estructurales y de MSA enmascarado, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste por preferencias; esa informacion figura como no disponible en la documentacion proporcionada.

## Capacidades

- Prediccion de estructura de proteinas monoméricas a partir de secuencia y MSA.
- Prediccion de complejos multi-cadena en la variante Multimer (MSAs emparejados y caracteristicas relativas entre cadenas).
- Prediccion de marcos de backbone, angulos de cadena lateral y coordenadas atomicas.
- Estimacion de confianza mediante pLDDT en la variante Monomer.
- Estimacion de PAE y pTM en la variante `alphafold2-ptm`.
- Uso de plantillas estructurales opcionales cuando el checkpoint incluye modulo de plantillas.
- Evaluacion con coordenadas iniciales (initial guess) para complejos target-binder.
- Relajacion de Amber sobre la mejor estructura mediante OpenMM y PDBFixer (requiere monomer lineal estandar).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de estructura de proteinas monoméricas en pipelines de biologia estructural: se carga el CIF de entrada con `ofoldx.io.read_structure` y se ejecuta `ofoldx.pipeline("fold", model="oteam/alphafold2")`, obteniendo estructuras en orden de muestreo con sus valores de confianza pLDDT.
- Priorizacion de candidatos en cribados de diseno de proteinas: la variante Monomer devuelve varias muestras por ejecucion, lo que permite ordenar candidatos por pLDDT antes de validacion experimental.
- Prediccion de complejos proteicos: la variante `alphafold2-multimer` procesa MSAs emparejados y caracteristicas entre cadenas, adecuada para estudiar interfaces de union entre dos o mas cadenas.
- Evaluacion de disenos target-binder: la variante `alphafold2-initial-guess` utiliza las coordenadas existentes del complejo como punto de partida en la primera pasada de reciclado, util para re-puntuar disenos ya generados.
- Ensemble CASP14 con relajacion: el pipeline `alphafold2-casp14` ejecuta cinco modelos, ordena por pLDDT medio y relaja la mejor estructura con Amber, lo que reduce artefactos estericos en la geometria final.
- Analisis de confianza para seleccion de regiones: la variante `alphafold2-ptm` anade PAE y pTM, utiles para decidir que dominios o interfaces tienen suficiente fiabilidad antes de invertir en caracterizacion experimental.
- Integracion en flujos de investigacion reproducibles: al estar empaquetado como safetensors y consumirse via `ofoldx`, encaja en entornos Python con control de versiones del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de GDT-TS, RMSD ni comparativas numericas frente a otros predictores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 92,97 M de parametros en safetensors (0,4 GB de repositorio), los pesos caben holgadamente en cualquier GPU consumer; el consumo real dependera del tamano de la MSA y de la longitud de la proteina, no solo del checkpoint.
- GPU recomendadas: no disponibles en la documentacion. El ejemplo de la model card para el ensemble CASP14 usa `platform="CPU"`, lo que indica que la inferencia puede ejecutarse sin GPU, aunque sin datos de latencia.
- Cabe en GPU consumer: si, por tamano de pesos; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: libreria `ofoldx` (instalable con `pip install ofoldx`); la relajacion de Amber requiere OpenMM y PDBFixer. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/alphafold2-model-5 | 92,97 M (metadatos Hub) | Secuencia + MSA + plantillas opcionales | AGPL-3.0 | Hugging Face (14 descargas) |
| oteam/alphafold2 (Monomer) | 93,315 M | Secuencia + MSA, salida con pLDDT | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-ptm | 93,323 M | Secuencia + MSA, salida con PAE y pTM | AGPL-3.0 | Hugging Face |
| oteam/alphafold2-multimer | 93,310 M | Complejos multi-cadena, 21 pasadas de tronco | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (google-deepmind/alphafold) | No disponible en la informacion | Secuencia + MSA + plantillas | No disponible en la informacion | Repositorio GitHub oficial |

Las variantes del propio equipo OFoldX son los comparables mas directos; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellas.

## Limitaciones y advertencias

- Es una implementacion no oficial: el equipo de AlphaFold 2 no escribio la model card ni valido este checkpoint. Cualquier resultado debe contrastarse con el repositorio oficial `google-deepmind/alphafold`.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- Dependencia de la libreria `ofoldx`: el modelo no se carga con transformers ni con runtimes genericos; el codigo de inferencia vive en el repositorio OFoldX.
- La calidad de la prediccion depende criticamente de la MSA de entrada y de las plantillas; no se documentan umbrales de fiabilidad ni comportamiento con MSA pobres.
- La relajacion de Amber solo admite monomeros proteicos lineales estandar y requiere OpenMM y PDBFixer.
- La variante initial-guess exige que la entrada contenga la instancia de binder nombrada.
- Traccion muy baja en el Hub (14 descargas, 0 likes) y ausencia de benchmarks publicados en la informacion disponible: no hay evidencia de validacion independiente de este checkpoint concreto.
- No se documentan sesgos, comportamiento fuera de distribucion ni limites de longitud de secuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/alphafold2-model-5
- Variante Monomer: https://huggingface.co/oteam/alphafold2
- Variante con pTM y PAE: https://huggingface.co/oteam/alphafold2-ptm
- Variante Multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX para AlphaFold 2: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper de initial guess para diseno de binders: https://doi.org/10.1038/s41467-023-38328-5
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
