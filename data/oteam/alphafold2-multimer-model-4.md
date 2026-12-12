# oteam/alphafold2-multimer-model-4

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind (John Jumper et al.) y publicado en *Nature* en 2021. Esta ficha concreta, `oteam/alphafold2-multimer-model-4`, es una implementacion **no oficial** mantenida por el equipo OFoldX, empaquetada para la libreria `ofoldx`. Resuelve el problema de predecir la estructura tridimensional de complejos proteicos multi-cadena a partir de secuencias de aminoacidos, alineamientos multiples (MSA) y plantillas estructurales opcionales.

La variante *multimer* (equivalente a `model_1_multimer_v3` del repositorio oficial) incorpora MSAs emparejados y caracteristicas relativas entre cadenas para modelar interacciones proteina-proteina. El modelo cuenta con 93,31 millones de parametros, un tronco Evoformer de 48 bloques mas 4 bloques extra-MSA, y un modulo estructural de atencion invariante a puntos con 8 bloques. El checkpoint pesa 0,4 GB en formato safetensors.

Su relevancia actual radica en que permite reproducir predicciones de estructura de complejos proteicos con una implementacion abierta y ligera (93 M de parametros), integrable en pipelines de investigacion mediante la libreria `ofoldx`, sin depender del stack original de DeepMind. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques + 4 extra-MSA) + modulo estructural de atencion invariante a puntos (8 bloques) |
| Parametros totales | 93.310.091 (~93,31 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MSA de 256 secuencias, representacion de pares 128, representacion single 384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura original de AlphaFold 2: un tronco Evoformer que actualiza conjuntamente las representaciones de MSA (tamano 256) y de pares de residuos (tamano 128), seguido de un modulo estructural basado en atencion invariante a puntos que predice marcos de backbone, angulos de cadena lateral, coordenadas atomicas y valores de confianza. La variante multimer anade MSAs emparejados y caracteristicas relativas entre cadenas para modelar complejos. El checkpoint corresponde a `model_1_multimer_v3` con 21 pasadas de tronco (recycling), incluyendo la pasada inicial, con parada temprana cuando la estructura converge.

El entrenamiento original descrito por DeepMind combina objetivos estructurales y de MSA enmascarado, pero la model card de esta implementacion no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF/DPO (no aplicables a este dominio). Esta ficha no dispone de informacion adicional sobre el proceso de entrenamiento especifico de OFoldX. La innovacion tecnica clave es el uso de atencion invariante a puntos y el refinamiento iterativo mediante recycling, que permite mejorar progresivamente la prediccion.

## Capacidades

- Prediccion de estructura tridimensional de complejos proteicos multi-cadena a partir de secuencias y MSAs.
- Prediccion de marcos de backbone, angulos de cadena lateral y coordenadas atomicas.
- Estimacion de confianza mediante pLDDT (y, en variantes emparejadas, PAE y pTM).
- Uso opcional de plantillas estructurales cuando el checkpoint incluye modulo de plantillas.
- Soporte de evaluacion con *initial guess* usando coordenadas existentes del complejo en la primera pasada de recycling.
- Ensemble de cinco modelos (variante CASP14) para ranking de predicciones y relajacion con Amber.
- No soporta tool calling, agentes, vision ni capacidades multilingues: es un modelo biologico especializado.

## Casos de uso

- Prediccion de estructura de complejos proteina-proteina: el modelo usa MSAs emparejados y caracteristicas entre cadenas para modelar la interfaz, adecuado para estudios de interacciones en biologia estructural.
- Diseno y evaluacion de binders terapeuticos: mediante la variante *initial-guess*, se puede evaluar un complejo target-binder usando sus coordenadas existentes como punto de partida en la primera pasada.
- Anotacion estructural a gran escala: con 93 M de parametros y 0,4 GB de checkpoint, es viable procesar lotes de secuencias en pipelines automatizados.
- Validacion de modelos experimentales: comparar estructuras predichas con datos de cristalografia o crio-EM para detectar regiones de baja confianza (pLDDT bajo).
- Investigacion en plegamiento proteico: usar el ensemble CASP14 y la relajacion Amber para generar estructuras de referencia y analizar convergencia.
- Integracion en flujos bioinformaticos: la API de `ofoldx` permite encadenar lectura de estructuras (`read_structure`), prediccion y ranking por pLDDT medio.
- Docencia y reproduccion de resultados: al ser una implementacion abierta (AGPL-3.0), permite reproducir predicciones de AlphaFold-Multimer en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 93,31 M de parametros y checkpoint de 0,4 GB, la huella de pesos es reducida, pero el consumo real depende del tamano del complejo y del MSA.
- GPU recomendadas: no especificadas; por tamano de modelo, GPUs consumer (RTX 4090, RTX 3090) podrian ser suficientes, aunque no hay confirmacion en la model card.
- Cabe en GPU consumer: probablemente si por tamano de pesos, pero no confirmado para complejos grandes.
- Opciones de despliegue: libreria `ofoldx` (pip install ofoldx); la pipeline admite `platform="CPU"` para relajacion con Amber/OpenMM/PDBFixer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/MSA | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/alphafold2-multimer-model-4 (este) | 93,31 M | MSA 256, pares 128 | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/alphafold2 | 93,315 M | MSA 256, pares 128 | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/alphafold2-ptm | 93,323 M | MSA 256, pares 128 | AGPL-3.0 | Hugging Face (ofoldx) |
| AlphaFold 2 oficial (google-deepmind) | ~93 M por modelo | MSA variable | Licencia propia de DeepMind | GitHub oficial |

## Limitaciones y advertencias

- Implementacion **no oficial**: la model card fue redactada por el equipo OFoldX, no por DeepMind; pueden existir divergencias respecto al comportamiento del modelo original.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden restringir el uso comercial y la integracion en productos propietarios; revisar antes de desplegar en produccion.
- Dependencia de la libreria `ofoldx` y de su version concreta; la API puede cambiar.
- El uso de plantillas requiere un checkpoint con modulo de plantillas; no todos los checkpoints lo incluyen.
- La relajacion con Amber requiere OpenMM y PDBFixer, y solo admite monomeros proteicos lineales estandar.
- Riesgo de predicciones de baja confianza en regiones desordenadas o complejos con interfaces poco representadas en los datos de entrenamiento; verificar siempre con pLDDT/PAE.
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling ni agentes.
- No hay datos publicados de benchmarks en esta ficha; no se deben asumir metricas de precision sin verificacion empirica.
- Sesgos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer-model-4
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (binder design): https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial DeepMind: https://github.com/google-deepmind/alphafold
- Variante monomer: https://huggingface.co/oteam/alphafold2
- Variante monomer pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
