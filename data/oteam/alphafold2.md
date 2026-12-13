# oteam/alphafold2

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind (John Jumper et al.) y publicado en Nature en 2021. Esta ficha corresponde a `oteam/alphafold2`, una implementacion **no oficial** publicada por el equipo OFoldX (OTeam-AI4S) que empaqueta los pesos en formato safetensors para su uso con la libreria `ofoldx`. El modelo predice coordenadas atomicas, angulos de cadena lateral, marcos de backbone y valores de confianza (pLDDT) a partir de la secuencia de aminoacidos, un MSA (multiple sequence alignment) y, opcionalmente, plantillas estructurales.

Arquitectonicamente es un transformer especializado con un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un modulo estructural de atencion invariante a puntos (IPA) de 8 bloques. La variante monomerica aqui publicada tiene 93.315.211 parametros (93,3 M) y un tamano de repo de 0,4 GB. No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones, sino que opera sobre representaciones biologicas estructuradas.

Su relevancia es historica y practica: AlphaFold 2 supuso un salto cualitativo en prediccion de estructura proteica (CASP14) y sigue siendo la referencia para plegado de monomeros y complejos. Esta implementacion concreta interesa a quien quiera ejecutar el modelo desde Python sin depender del repositorio original de DeepMind, aunque con la advertencia de que es un port no oficial y con muy baja adopcion (10 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer especializado: tronco Evoformer (48 bloques) + modulo estructural con invariant point attention (8 bloques) + 4 bloques extra-MSA |
| Parametros totales | 93.315.211 (93,315 M) en la variante monomerica |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre MSA de tamano 256 y representacion de pares de 128; no hay ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano de representaciones | MSA size 256, pair size 128, single size 384 |
| Pasadas de tronco (trunk passes) | 4 (monomero), 21 (multimero) |
| Libreria requerida | ofoldx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura descrita en el paper original de AlphaFold 2. El tronco Evoformer procesa en paralelo una representacion de MSA (dimension 256) y una representacion de pares de residuos (dimension 128), intercambiando informacion entre ambas mediante atencion y actualizaciones triangulares. La representacion de residuo individual (single, dimension 384) alimenta el modulo estructural, que emplea invariant point attention para predecir marcos de backbone y angulos de cadena lateral de forma equivariante a rotaciones y traslaciones. La variante multimer anade MSAs emparejados y caracteristicas relativas entre cadenas para complejos proteicos, y puede detener el reciclado antes de tiempo si la estructura converge.

El entrenamiento, segun la model card, combina objetivos estructurales y de MSA enmascarado. No se detalla en la informacion disponible el numero exacto de tokens, la composicion del dataset (PDB, UniRef, MGnify, etc.) ni si hubo etapas de refinamiento tipo RLHF/DPO (no aplicables en este dominio). Tampoco se especifican innovaciones adicionales mas alla de las propias del paper original. La variante `-ptm` anade prediccion de PAE y pTM; la variante `-multimer` extiende a cadenas multiples; la variante `-initial-guess` permite usar coordenadas existentes como punto de partida en la primera pasada de reciclado.

## Capacidades

- Prediccion de estructura 3D de proteinas monomericas a partir de secuencia, MSA y plantillas opcionales.
- Prediccion de complejos proteicos multi-cadena (variante multimer) con MSAs emparejados.
- Estimacion de confianza por residuo mediante pLDDT (variante base) y pTM/PAE (variante `-ptm`).
- Uso de plantillas estructurales cuando el checkpoint incluye modulo de plantillas.
- Evaluacion con initial guess: reutiliza coordenadas del complejo objetivo-binder en la primera pasada de reciclado.
- Ensemble CASP14 de cinco modelos con ranking por pLDDT medio y relajacion Amber opcional.
- Generacion de coordenadas atomicas, angulos de cadena lateral y marcos de backbone.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Prediccion de estructura de proteinas monomericas en pipelines de biologia estructural: dado un FASTA con MSA precalculado, el modelo devuelve coordenadas y pLDDT para priorizar dianas experimentales.
- Modelado de complejos proteina-proteina: la variante multimer permite predecir interfaces en complejos binarios o de mayor orden, util en diseno de farmacos y estudios de interaccion.
- Evaluacion de diseno de binders: la variante initial-guess permite reutilizar coordenadas de un complejo target-binder ya modelado y refinar la prediccion con `num_recycles=4`.
- Ranking de candidatos en cribado virtual: ejecutar el ensemble CASP14 y ordenar predicciones por pLDDT medio para seleccionar las hipotesis mas fiables antes de validacion experimental.
- Anotacion de genomas y proteomas: predecir estructura para proteinas sin homologia estructural conocida y detectar posibles dominios o funciones por analogia estructural.
- Integracion en cuadernos de investigacion reproducibles: la API `ofoldx.pipeline("fold", ...)` con semilla fija (`seed=1016`) facilita la reproducibilidad en estudios computacionales.
- Docencia y prototipado: al ser un paquete pip (`pip install ofoldx`), permite montar demos de plegado en entornos academicos con recursos limitados, dado el tamano moderado del checkpoint (0,4 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de GDT_TS, lDDT, RMSD ni comparaciones numericas con otros predictores; solo se referencia el rendimiento del paper original de AlphaFold 2 en CASP14 sin cifras concretas en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 93,3 M de parametros, los pesos en FP32 ocupan aproximadamente 0,37 GB; en FP16 unos 0,19 GB. Sin embargo, las representaciones intermedias (MSA 256 x pair 128 x single 384) y el coste cuadratico de la atencion sobre la longitud de secuencia dominan el consumo, por lo que la VRAM real depende fuertemente de la longitud de la proteina.
- GPU recomendadas: no especificadas en la informacion disponible. Por el perfil del modelo, GPU con memoria suficiente para la longitud objetivo; A100/H100 para proteinas largas y lotes grandes.
- Cabe en GPU de consumo: probablemente si para proteinas cortas y medias en GPU con 8-16 GB, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la libreria `ofoldx` es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo). La relajacion Amber requiere OpenMM y PDBFixer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2 (esta ficha) | 93,3 M | Prediccion de estructura monomerica | pLDDT | AGPL-3.0 | Hugging Face, via ofoldx |
| oteam/alphafold2-ptm | 93,323 M | Monomero con PAE y pTM | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face, via ofoldx |
| oteam/alphafold2-multimer | 93,310 M | Complejos multi-cadena | pLDDT (y PAE/pTM segun variante) | AGPL-3.0 | Hugging Face, via ofoldx |
| AlphaFold 2 oficial (DeepMind) | ~93 M (equivalente) | Prediccion de estructura | pLDDT, PAE, pTM | Licencia propia de DeepMind | GitHub google-deepmind/alphafold |

No se dispone de datos de benchmarks que permitan comparar rendimiento predictivo entre estas variantes ni con alternativas como ESMFold o RoseTTAFold, por lo que la comparacion se limita a parametros, variantes y licencia.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo de DeepMind no escribio esta model card ni valida este port; los resultados pueden diferir del repositorio original.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el codigo derivado. Revisar compatibilidad antes de integrar en productos propietarios.
- Adopcion muy baja (10 descargas, 0 likes): no hay evidencia de uso en produccion ni comunidad que reporte incidencias.
- Dependencia de la libreria `ofoldx` y de su ecosistema; no hay soporte documentado para otros runners.
- Requiere MSA de calidad y, opcionalmente, plantillas; la prediccion se degrada sin ellas.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni razonamiento textual; el uso indebido como chatbot no es posible.
- La relajacion Amber solo funciona con monomeros lineales estandar y requiere OpenMM y PDBFixer.
- Riesgo de sobreconfianza en regiones desordenadas: pLDDT bajo debe interpretarse con cautela, como en el modelo original.
- No hay informacion sobre sesgos del dataset ni sobre el numero de tokens de entrenamiento en esta ficha.
- Idiomas: no aplica; cualquier intento de uso linguistico queda fuera de su dominio.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2
- Variante pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Documentacion ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (binder design): https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial DeepMind: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
