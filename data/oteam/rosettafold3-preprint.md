# oteam/rosettafold3-preprint

## Resumen

RoseTTAFold3-preprint es un modelo de prediccion de estructura biomolecular todo-atomo para proteinas, acidos nucleicos, moleculas pequenas y sus complejos. Se trata de una implementacion no oficial de RoseTTAFold3, publicada por el equipo OFoldX a partir del checkpoint original de preprint (01/24) descrito en el articulo "Accelerating Biomolecular Modeling with AtomWorks and RF3" (Corley, Mathis, Krishna et al., bioRxiv 2025). El repositorio pertenece a oteam y se distribuye bajo licencia AGPL-3.0.

El modelo emplea una arquitectura Pairformer con trunk de reciclado condicionado por MSA, acondicionamiento por distogramas ruidosos de ground-truth y difusion de atencion atomica al estilo de AlphaFold 3. Con 366,5 millones de parametros, predice coordenadas atomicas junto con metricas de confianza (pLDDT, PAE, PDE, pTM e ipTM).

Es relevante ahora porque reproduce en abierto el enfoque de AlphaFold 3 para modelado de complejos biomoleculares, ofreciendo una alternativa ejecutable via la libreria `ofoldx` para investigadores que necesitan predecir interacciones proteina-ligando, acido nucleico y complejos multimoleculares sin depender del servidor de AlphaFold. La variante `preprint` corresponde al checkpoint original, frente a la variante `latest` actualizada el 24/01.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con trunk de reciclado condicionado por MSA y difusion de atencion atomica (estilo AF3) |
| Parametros totales | 366.591.879 (366,55 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el model card no detalla cuantizaciones) |
| Idiomas soportados | no aplica (modelo biologico no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos arquitectonicos adicionales del model card: 48 bloques Pairformer, 4 etapas MSA, 2 bloques de template, 24 bloques de denoiser, single size 384, pair size 128, 10 pasadas de trunk y 50 niveles de ruido. FLOPs estimados: 1,075 G; MACs: 0,535 G (estimacion single-forward sobre entrada sintetica pequena).

## Arquitectura y entrenamiento

RoseTTAFold3 combina embeddings de atomos y tokens con un trunk Pairformer reciclado y condicionado por MSA, acondicionamiento mediante distogramas ruidosos de ground-truth, difusion de atencion atomica estilo AF3 y cabezas de distogramas y confianza. Predice coordenadas atomicas, distancias de pares, pLDDT, PAE, PDE, pTM e ipTM sobre proteinas, acidos nucleicos, moleculas pequenas y sus complejos, con caracteristicas implicitas de quiralidad y acondicionamiento conformacional a nivel atomico.

El entrenamiento usa estructuras del PDB con corte 01/2024, mezcladas con destilacion de monomeros (46%), destilacion de complejos de acidos nucleicos (2%) y destilacion de desorden (2%), con aumentos de inversion de quiralidad y atomizacion. Se optimiza con Adam (beta1=0,9, beta2=0,95, epsilon=1e-8, learning rate 1,8e-3) usando perdidas de difusion (peso 4,0, ponderacion EDM, smooth LDDT), distograma (peso 0,03) y confianza (pLDDT, PAE, PDE, resuelto experimentalmente) en precision mixta bf16.

## Capacidades

- Prediccion de estructura todo-atomo de proteinas, acidos nucleicos (ADN y ARN), moleculas pequenas y complejos multimoleculares.
- Generacion de coordenadas atomicas mediante difusion, con multiples muestras en orden de sampling.
- Salida de metricas de confianza: pLDDT, PAE, PDE, pTM e ipTM.
- Acondicionamiento por MSA (parametro `msa=`) y embeddings conformacionales opcionales a nivel atomico (`atom_level_embedding=`).
- Prediccion de distogramas de pares de residuos/atomos.
- Caracteristicas implicitas de quiralidad y acondicionamiento conformacional.
- Uso mediante pipeline `fold` de la libreria `ofoldx` con semilla configurable (`seed`).
- No es un modelo linguistico: no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de estructura de proteinas monocadena: usar el pipeline `fold` sobre un archivo CIF con la secuencia de entrada para obtener el modelo atomico y sus valores pLDDT/PAE, util en diseno de proteinas y validacion estructural.
- Modelado de complejos proteina-ligando: introducir proteinas y moleculas pequenas conjuntamente para estimar la pose de union y las metricas ipTM/PDE de calidad de la interfaz.
- Prediccion de complejos proteina-ADN/ARN: el modelo cubre explicitamente acidos nucleicos, permitiendo modelar factores de transcripcion o ribonucleoproteinas y evaluar interacciones.
- Caracterizacion de regiones desordenadas: el entrenamiento incluye destilacion de desorden (2%), util para interpretar fragmentos flexibles con baja confianza pLDDT.
- Filtrado y priorizacion en pipelines de diseno computacional: generar varias muestras con semillas distintas y seleccionar las de mayor confianza (pTM, ipTM, pLDDT) antes de validacion experimental.
- Integracion en flujos de investigacion bioinformatica reproducibles: al ejecutarse localmente via `ofoldx`, permite procesar lotes de estructuras sin depender de servicios externos ni enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card unicamente reporta estimaciones de FLOPs (1,075 G) y MACs (0,535 G) sobre una entrada sintetica pequena, sin metricas comparativas (CAMEO, CASP, RMSD, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 366,5 M de parametros en safetensors (tamano de repo 1,5 GB) la inferencia en fp32 rondaria los 1,5 GB de pesos mas memoria de activaciones, pero el model card no detalla picos de memoria.
- GPU recomendadas: no disponible en el model card; por tamano de parametros, GPU de consumo con 16-24 GB (por ejemplo RTX 4090) deberia ser suficiente, pero no esta confirmado por el autor.
- Compatibilidad con GPU de consumo: probable por el numero de parametros, sin datos oficiales de VRAM pico.
- Opciones de despliegue: la libreria `ofoldx` (instalable con `pip install ofoldx`) es el unico metodo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de prediccion estructural).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RoseTTAFold3-preprint (este) | 366,55 M | no disponible | AGPL-3.0 | Hugging Face via `oteam` |
| RoseTTAFold3 latest (`oteam/rosettafold3`) | no disponible en la informacion | no disponible | AGPL-3.0 | Hugging Face via `oteam` |
| AlphaFold 3 | no disponible en la informacion | no disponible | no disponible en la informacion | citado en el model card como referencia (Abramson et al., Nature 2024) |
| RoseTTAFold3 oficial (RosettaCommons/foundry) | no disponible en la informacion | no disponible | no disponible en la informacion | repositorio GitHub oficial |

## Limitaciones y advertencias

- Implementacion NO oficial: el equipo de RoseTTAFold3 no escribio esta model card; fue redactada por el equipo OFoldX, lo que puede implicar diferencias respecto al modelo oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en productos cerrados puede requerir revision legal.
- Riesgo de alucinacion estructural: como todo predictor de estructura, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones desordenadas o interfaces de baja confianza; deben consultarse pLDDT, PAE, PDE, pTM e ipTM.
- Datos de entrenamiento con corte 01/2024: estructuras o interacciones posteriores no estan cubiertas.
- No disponible informacion sobre sesgos, idiomas (no aplica) ni cuantizaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy limitado; menor soporte comunitario.
- Dependencia de la libreria `ofoldx`: no se documentan alternatives de ejecucion (vLLM, TGI, etc.).
- El checkpoint `preprint` puede no coincidir con el rendimiento del modelo oficial descrito en el articulo; se recomienda comparar con la variante `latest` antes de usarlo en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/oteam/rosettafold3-preprint
- Variante latest: https://huggingface.co/oteam/rosettafold3
- Codigo OFoldX (modelo RF3): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rosettafold3
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Incidencias / contacto OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Libreria y documentacion ofoldx: https://ofoldx.valtech.ai/
- Articulo (bioRxiv): https://doi.org/10.1101/2025.08.14.670328
- Repositorio oficial RoseTTAFold3: https://github.com/RosettaCommons/foundry
- Articulo de AlphaFold 3 (referencia): https://doi.org/10.1038/s41586-024-07487-w
