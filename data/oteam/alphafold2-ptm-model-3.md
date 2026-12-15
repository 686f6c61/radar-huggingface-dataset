# oteam/alphafold2-ptm-model-3

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind (John Jumper et al., 2021). Esta ficha corresponde a `oteam/alphafold2-ptm-model-3`, una implementacion no oficial publicada por el equipo OFoldX en Hugging Face, distribuida a traves de la libreria `ofoldx`. El modelo predice la estructura tridimensional de proteinas a partir de secuencias de aminoacidos, alineamientos multiples de secuencias (MSA) y, opcionalmente, plantillas estructurales.

La variante `ptm` anade predicciones de confianza PAE (Predicted Aligned Error) y pTM (predicted Template Modeling score) respecto a la variante monomer basica. El modelo cuenta con aproximadamente 93 millones de parametros (92.974.859 segun los metadatos del Hub), un tamano de repositorio de 0,4 GB y se distribuye en formato safetensors bajo licencia AGPL-3.0.

Es relevante porque representa una reimplementacion abierta de uno de los modelos mas influyentes en biologia estructural computacional, permitiendo a investigadores reproducir y adaptar el pipeline de prediccion de estructuras sin depender del repositorio oficial de DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (trunk) + modulo estructural con invariant point attention |
| Parametros totales | 92.974.859 (~93,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en MSA y secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de biologia estructural, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de AlphaFold 2: un trunk Evoformer que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un modulo estructural basado en invariant point attention que predice marcos de backbone, angulos de cadenas laterales, coordenadas atomicas y valores de confianza. La variante `ptm` corresponde a `model_1_ptm` con 48 bloques Evoformer, 4 bloques extra-MSA, 8 bloques estructurales, tamano de MSA 256, tamano de pares 128, tamano single 384 y 4 pasadas de trunk (incluida la inicial), con 93,323 M de parametros segun la tabla de especificaciones de la model card.

El entrenamiento utiliza objetivos estructurales y de MSA enmascarado. La model card menciona que el modelo esta condicionado por MSA y plantillas, y que las plantillas requieren un checkpoint con modulo de plantilla. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Se trata de una implementacion no oficial: el equipo de DeepMind no escribio esta model card, sino el equipo OFoldX.

## Capacidades

- Prediccion de estructura de proteinas monomero a partir de secuencia de aminoacidos y MSA.
- Prediccion de confianza mediante pLDDT, PAE y pTM (esta variante incluye PAE y pTM).
- Uso opcional de plantillas estructurales para condicionar la prediccion (requiere checkpoint con modulo de plantilla).
- Generacion de multiples muestras ordenadas con sus valores de confianza asociados.
- Integracion con el pipeline `fold` de la libreria `ofoldx`.
- Soporte de evaluacion de complejos target-binder con coordenadas iniciales (variante initial-guess, documentada en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo especializado en biologia estructural.

## Casos de uso

- Prediccion de estructura de proteinas monomero en investigacion academica: usar el pipeline `fold` con `oteam/alphafold2-ptm` para obtener estructuras con valores de confianza pTM y PAE, utiles para priorizar hipotesis en estudios de biologia estructural.
- Analisis de confianza de predicciones: la inclusion de PAE y pTM permite evaluar la fiabilidad de regiones concretas de la estructura predicha antes de pasar a validacion experimental.
- Diseno de proteinas y binders: la model card documenta el uso de la variante initial-guess para evaluar complejos target-binder usando coordenadas existentes como punto de partida, aplicable a pipelines de diseno de proteinas.
- Reproduccion de resultados de CASP14: la model card describe el uso del ensemble de cinco modelos `oteam/alphafold2-casp14` para ranking de predicciones y relajacion opcional con Amber, util en benchmarks academicos.
- Integracion en pipelines bioinformaticos propios: al estar empaquetado en la libreria `ofoldx` con API Python, puede integrarse en flujos automatizados de anotacion estructural.
- Docencia y formacion: como implementacion abierta y ligera (~93 M de parametros, repo de 0,4 GB), es adecuada para ensenar el funcionamiento interno de AlphaFold 2 en cursos de bioinformatica.
- Experimentacion con plantillas estructurales: permite comparar predicciones con y sin plantillas para estudiar el impacto de la informacion homologica en la calidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con ~93 M de parametros en safetensors (repo de 0,4 GB), la huella de pesos es reducida, pero el consumo real depende del tamano de la MSA y de la longitud de la proteina, que no se detallan.
- GPU recomendadas: no disponible. La model card menciona ejecucion en `platform="CPU"` para el pipeline de CASP14, lo que sugiere que el modelo puede ejecutarse sin GPU, aunque no se especifican tiempos.
- Cabe en GPU consumer: no disponible (no se confirma ni descarta).
- Opciones de despliegue: libreria `ofoldx` (instalable via `pip install ofoldx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-ptm-model-3 | ~93,3 M | no aplica | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/alphafold2 | ~93,3 M | no aplica | pLDDT | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/alphafold2-multimer | ~93,3 M | no aplica | no disponible | AGPL-3.0 | Hugging Face (OFoldX) |
| AlphaFold 2 oficial (DeepMind) | no disponible | no aplica | pLDDT, PAE, pTM | licencia de codigo abierto de DeepMind (no AGPL) | github.com/google-deepmind/alphafold |

La comparativa se limita a variantes del mismo proyecto; no se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas como ESMFold o RoseTTAFold.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo de DeepMind no ha validado ni escrito esta model card; la fidelidad respecto al modelo original no esta garantizada por el autor original.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de software derivado; revisar compatibilidad antes de integrar en productos propietarios.
- Riesgo de alucinacion estructural: como todo predictor de estructuras, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones desordenadas o sin homologia en la MSA.
- Dependencia de MSA y plantillas: la calidad de la prediccion depende de la profundidad de la MSA y de la disponibilidad de plantillas; no se documentan requisitos minimos.
- Sin datos de benchmarks publicados en la informacion disponible: no es posible verificar el rendimiento frente al AlphaFold 2 original.
- Ambito restringido a proteinas: no es un modelo de lenguaje ni soporta tareas fuera de la prediccion estructural.
- El pipeline de relajacion con Amber requiere OpenMM y PDBFixer y solo aplica a monomeros lineales estandar.
- Repositorio con muy pocas descargas (14) y 0 likes en el momento de la consulta: senal de adopcion limitada y menor probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-ptm-model-3
- Variante monomer: https://huggingface.co/oteam/alphafold2
- Variante ptm: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial AlphaFold 2: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
